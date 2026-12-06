#!/usr/bin/env python3
"""Tests for render_pages.py. Run: python3 -m unittest discover -s skills/design-system/scripts"""
import os
import re
import subprocess
import sys
import tempfile
import textwrap
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_pages as rp  # noqa: E402

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "render_pages.py")

TWO_MODES = textwrap.dedent("""\
    ---
    version: alpha
    name: Probe
    description: A probe system.
    colors:
      primary: "#1F4ED8"
      surface: "#FFFFFF"
      on-surface: "#111827"
      border: "#D1D5DB"
      dark:
        primary: "#8AB4F8"
        surface: "#0B1220"
        on-surface: "#E5E7EB"
    typography:
      body-md:
        fontFamily: Inter
        fontSize: 16px
        fontWeight: 400
        letterSpacing: -0.01em
    rounded:
      md: 8px
    spacing:
      md: 16px
    components:
      button-primary:
        backgroundColor: "{colors.primary}"
        textColor: "{colors.surface}"
        typography: "{typography.body-md}"
        padding: "8px 16px"
      button-primary-dark:
        backgroundColor: "{colors.dark.primary}"
        textColor: "{colors.dark.surface}"
      input:
        backgroundColor: "{colors.surface}"
        textColor: "{colors.on-surface}"
      card: # a comment after a key
        backgroundColor: "{colors.surface}"
      divider:
        backgroundColor: "{colors.border}"
        height: 1px
      badge:
        backgroundColor: "{colors.primary}"
    ---

    ## Components

    - Primary → `@docs/design/components.html#button-primary`
    """)


def parse(lines):
    return rp.parse_yaml_subset(textwrap.dedent(lines).splitlines())


class YamlSubsetTest(unittest.TestCase):
    def test_parses_nested_blocks_of_scalars(self):
        tree = parse("""\
            a: plain
            b: "double \\" quote"
            c: 'it''s'
            d:
              e: -0.02em   # trailing comment
              f:
                g: 400
            """)
        self.assertEqual(tree, {"a": "plain", "b": 'double " quote', "c": "it's",
                                "d": {"e": "-0.02em", "f": {"g": "400"}}})

    def test_rejects_unsupported_yaml_with_line_number(self):
        cases = {
            "a: [1, 2]\n": 1,
            "a: {b: c}\n": 1,
            "a:\n  - b\n": 2,
            "a: |\n  text\n": 1,
            "a: *anchor\n": 1,
            "a:\n\tb: c\n": 2,
        }
        for text, line in cases.items():
            with self.subTest(text=text), self.assertRaises(rp.DesignError) as ctx:
                rp.parse_yaml_subset(text.splitlines())
            self.assertEqual(ctx.exception.line, line)

    def test_rejects_unquoted_hex_colour(self):
        with self.assertRaisesRegex(rp.DesignError, "quote the colour"):
            parse("primary: #1F4ED8\n")

    def test_rejects_duplicate_keys_and_bad_indentation(self):
        with self.assertRaisesRegex(rp.DesignError, "duplicate key"):
            parse("a: 1\na: 2\n")
        with self.assertRaisesRegex(rp.DesignError, "indentation"):
            parse("a:\n    b: 1\n  c: 2\n")
        with self.assertRaisesRegex(rp.DesignError, "no indented entries"):
            parse("a:\nb: 1\n")

    def test_requires_front_matter(self):
        with self.assertRaises(rp.DesignError):
            rp.parse_design("# No front matter\n")


class ModelTest(unittest.TestCase):
    def setUp(self):
        self.system = rp.parse_design(TWO_MODES)

    def test_detects_modes_from_dark_group(self):
        self.assertEqual((self.system.default_mode, self.system.alternate_mode), ("light", "dark"))
        self.assertEqual(self.system.surface("dark"), ("#0B1220", "#E5E7EB"))

    def test_resolves_references_including_composite_typography(self):
        button = next(c for c in self.system.components if c.name == "button-primary")
        self.assertEqual(button.properties["backgroundColor"], "#1F4ED8")
        self.assertEqual(button.properties["typography"]["fontFamily"], "Inter")

    def test_unknown_reference_is_an_error(self):
        with self.assertRaisesRegex(rp.DesignError, r"unknown token reference `\{colors.nope\}`"):
            rp.parse_design(TWO_MODES.replace("{colors.border}", "{colors.nope}"))

    def test_component_kind_and_mode_come_from_its_name(self):
        kinds = {c.name: (c.kind, c.mode) for c in self.system.components}
        self.assertEqual(kinds, {
            "button-primary": ("button", "light"),
            "button-primary-dark": ("button", "dark"),
            "input": ("input", "light"),
            "card": ("card", "light"),
            "divider": ("rule", "light"),
            "badge": ("box", "light"),
        })

    def test_variants_inherit_from_their_base_component(self):
        system = rp.parse_design(TWO_MODES.replace("  input:\n", '  button-primary-hover:\n'
                                                   '    backgroundColor: "{colors.border}"\n  input:\n'))
        hover = next(c for c in system.components if c.name == "button-primary-hover")
        self.assertEqual(hover.properties["backgroundColor"], "#D1D5DB")
        self.assertEqual(hover.properties["padding"], "8px 16px")
        dark = next(c for c in system.components if c.name == "button-primary-dark")
        self.assertEqual(dark.properties["typography"]["fontFamily"], "Inter")

    def test_variants_in_another_mode_keep_shape_but_not_colours(self):
        system = rp.parse_design(TWO_MODES.replace(
            '  card: # a comment after a key\n    backgroundColor: "{colors.surface}"\n',
            '  card: # a comment after a key\n    backgroundColor: "{colors.surface}"\n'
            '    rounded: "{rounded.md}"\n  card-dark:\n    textColor: "{colors.dark.on-surface}"\n'))
        card_dark = next(c for c in system.components if c.name == "card-dark")
        self.assertNotIn("backgroundColor", card_dark.properties)
        self.assertEqual(card_dark.properties["rounded"], "8px")

    def test_labels_drop_the_kind_prefix(self):
        labels = {c.name: rp.label(c) for c in self.system.components}
        self.assertEqual(labels["button-primary-dark"], "Primary dark")
        self.assertEqual(labels["input"], "Input")
        self.assertEqual(labels["badge"], "Badge")

    def test_single_mode_system_has_no_modes(self):
        single = rp.parse_design(TWO_MODES.replace('  dark:\n    primary: "#8AB4F8"\n    surface: "#0B1220"\n'
                                                   '    on-surface: "#E5E7EB"\n', "")
                                 .replace('  button-primary-dark:\n    backgroundColor: "{colors.dark.primary}"\n'
                                          '    textColor: "{colors.dark.surface}"\n', ""))
        self.assertIsNone(single.default_mode)
        self.assertTrue(all(c.mode is None for c in single.components))


class RenderTest(unittest.TestCase):
    def setUp(self):
        self.system = rp.parse_design(TWO_MODES)

    def test_every_component_has_one_marker_and_matching_id(self):
        page = rp.render_components(self.system)
        for c in self.system.components:
            with self.subTest(component=c.name):
                self.assertEqual(page.count(f"<!-- COMPONENT: {c.name} -->"), 1)
                self.assertEqual(len(re.findall(rf'id="{re.escape(c.name)}"', page)), 1)

    def test_toggle_only_with_a_second_mode(self):
        self.assertIn('id="mode-toggle"', rp.render_index(self.system))
        single = rp.DesignSystem(**{**self.system.__dict__, "default_mode": None, "alternate_mode": None})
        self.assertNotIn('id="mode-toggle"', rp.render_index(single))

    def test_one_google_fonts_link_per_family(self):
        links = re.findall(r'fonts\.googleapis\.com/css2\?family=([^&"]+)', rp.render_index(self.system))
        self.assertEqual(links, ["Inter:wght@400"])

    def test_text_is_escaped(self):
        hostile = rp.parse_design(TWO_MODES.replace("A probe system.", '"<script>x</script>"'))
        self.assertNotIn("<script>x", rp.render_index(hostile))


# One fragment per default-mode component; button-primary-dark falls back to button-primary.
FULL_SPECIMENS = textwrap.dedent("""\
    <style>
      .button { font-family: var(--font-body-md), sans-serif; background: var(--color-primary);
                color: var(--color-surface); padding: var(--spacing-md); border-radius: var(--rounded-md); }
      .badge { --badge-ink: var(--color-primary); color: var(--badge-ink); }
      .rule { height: 1px; background: var(--color-border); }
    </style>
    <template data-component="button-primary"><button class="button">Save</button></template>
    <template data-component="input"><input class="button"></template>
    <template data-component="card"><div class="button">Card</div></template>
    <template data-component="divider"><hr class="rule"></template>
    <template data-component="badge"><span class="badge">New</span></template>
    """)


def specimens_for(text, files):
    """Load specimens from a temp folder holding `files` ({name: html})."""
    system = rp.parse_design(text)
    with tempfile.TemporaryDirectory() as tmp:
        for name, html_text in files.items():
            with open(os.path.join(tmp, name), "w", encoding="utf-8") as f:
                f.write(html_text)
        return system, rp.load_specimens(system, tmp)


class TokensTest(unittest.TestCase):
    def test_names_match_the_design_md_exports(self):
        variables = rp.token_variables(rp.parse_design(TWO_MODES))
        self.assertEqual(variables["--color-primary"], "#1F4ED8")
        self.assertEqual(variables["--color-dark-primary"], "#8AB4F8")
        self.assertEqual(variables["--spacing-md"], "16px")
        self.assertEqual(variables["--rounded-md"], "8px")
        self.assertEqual(variables["--font-body-md"], '"Inter"')
        self.assertEqual(variables["--text-body-md"], "16px")
        self.assertEqual(variables["--font-weight-body-md"], "400")
        self.assertEqual(variables["--tracking-body-md"], "-0.01em")

    def test_line_height_uses_tailwinds_text_modifier_name(self):
        variables = rp.token_variables(rp.parse_design(TWO_MODES.replace(
            "    fontWeight: 400\n", "    fontWeight: 400\n    lineHeight: 1.5\n")))
        self.assertEqual(variables["--text-body-md--line-height"], "1.5")

    def test_second_mode_switches_the_mode_neutral_names(self):
        css = rp.render_tokens(rp.parse_design(TWO_MODES))
        self.assertIn('[data-mode="dark"] {', css)
        self.assertIn("--color-primary: var(--color-dark-primary);", css)


class SpecimensTest(unittest.TestCase):
    def test_fragments_are_embedded_and_second_mode_falls_back_to_its_twin(self):
        system, specimens = specimens_for(TWO_MODES, {"all.html": FULL_SPECIMENS})
        self.assertEqual(specimens.problems, [])
        self.assertEqual(rp.missing_specimens(system, specimens), [])
        page = rp.render_components(system, specimens)
        self.assertIn('<link rel="stylesheet" href="tokens.css">', page)
        self.assertIn('<style data-specimen="specimens/all.html">', page)
        dark = page[page.index('id="button-primary-dark"'):]
        self.assertIn('<button class="button">Save</button>', dark[:dark.index("</figure>")])

    def test_missing_fragments_are_listed_and_drawn_from_tokens(self):
        system, specimens = specimens_for(TWO_MODES, {})
        self.assertIn("badge", rp.missing_specimens(system, specimens))
        self.assertIn("no specimen: drawn from tokens", rp.render_components(system, specimens))

    def test_rejects_specimens_that_break_the_rules(self):
        cases = {
            "<style>.x { color: #FF0000; }</style>": "hard-coded colour `#FF0000`",
            '<template data-component="badge"><b style="color: rgb(1,2,3)">x</b></template>': "hard-coded colour `rgb(`",
            "<style>.x { color: var(--color-nope); }</style>": "`--color-nope` is not defined",
            "<style>.x { color: var(--color-dark-primary); }</style>": "use `--color-primary`",
            '<template data-component="ghost">x</template>': "`ghost` names no component",
        }
        for text, message in cases.items():
            with self.subTest(text=text):
                _, specimens = specimens_for(TWO_MODES, {"x.html": text})
                self.assertTrue(any(message in p for p in specimens.problems), specimens.problems)

    def test_rejects_a_second_fragment_for_one_component(self):
        frag = '<template data-component="badge">x</template>'
        _, specimens = specimens_for(TWO_MODES, {"a.html": frag, "b.html": frag})
        self.assertIn("specimens/b.html: `badge` already has a fragment in specimens/a.html", specimens.problems)


TREATED = (TWO_MODES
           .replace('  border: "#D1D5DB"\n', '  border: "#D1D5DB"\n  shadow: "#111827"\n')
           .replace('    on-surface: "#E5E7EB"\n', '    on-surface: "#E5E7EB"\n    border: "#374151"\n    shadow: "#000000"\n')
           .replace("  badge:\n",
                    '  border-hairline:\n    backgroundColor: "{colors.border}"\n    height: 1px\n'
                    '  border-hairline-dark:\n    backgroundColor: "{colors.dark.border}"\n    height: 1px\n'
                    '  shadow-raised:\n    backgroundColor: "{colors.shadow}"\n'
                    '  shadow-raised-dark:\n    backgroundColor: "{colors.dark.shadow}"\n'
                    "  badge:\n")
           + "\n## Elevation & Depth\n\n| Shadow | Geometry |\n|---|---|\n"
             "| `shadow-raised` | `0 1px 2px 0 / 12%, inset 0 0 0 1px / 5%` |\n")


class TreatmentsTest(unittest.TestCase):
    def setUp(self):
        self.system = rp.parse_design(TREATED)

    def test_borders_and_shadows_become_mode_neutral_variables(self):
        variables, alternate, problems = rp.treatments(self.system)
        self.assertEqual(problems, [])
        self.assertEqual(alternate, {})
        self.assertEqual(variables, {
            "--border-hairline": "1px solid var(--color-border)",
            "--shadow-raised": "0 1px 2px 0 color-mix(in srgb, var(--color-shadow) 12%, transparent), "
                               "inset 0 0 0 1px color-mix(in srgb, var(--color-shadow) 5%, transparent)",
        })
        self.assertIn("--shadow-raised:", rp.render_tokens(self.system))

    def test_treatments_need_no_specimen_and_are_drawn_from_tokens(self):
        system, specimens = specimens_for(TREATED, {"all.html": FULL_SPECIMENS})
        self.assertEqual(rp.missing_specimens(system, specimens), [])
        page = rp.render_components(system, specimens)
        dark = page[page.index('id="border-hairline-dark"'):]
        self.assertIn("border: var(--border-hairline)", dark[:dark.index("</figure>")])
        index = rp.render_index(system)
        self.assertIn("<h2>Borders</h2>", index)
        self.assertIn("box-shadow: var(--shadow-raised)", index)

    def test_a_second_mode_row_overrides_the_shadow_in_that_mode(self):
        system = rp.parse_design(TREATED + "| `shadow-raised-dark` | `0 2px 6px 0 / 40%` |\n")
        variables, alternate, problems = rp.treatments(system)
        self.assertEqual(problems, [])
        self.assertIn("--shadow-raised", variables)
        self.assertEqual(alternate, {
            "--shadow-raised": "0 2px 6px 0 color-mix(in srgb, var(--color-shadow) 40%, transparent)"})
        dark_block = rp.render_tokens(system).split('[data-mode="dark"]')[1]
        self.assertIn("--shadow-raised: 0 2px 6px 0", dark_block)

    def test_specimens_may_use_treatment_variables(self):
        _, specimens = specimens_for(TREATED, {"x.html": "<style>.x { border: var(--border-hairline); "
                                                         "box-shadow: var(--shadow-raised); }</style>"})
        self.assertEqual(specimens.problems, [])

    def test_reports_incomplete_or_malformed_treatments(self):
        cases = {
            TREATED.replace("| `shadow-raised` |", "| `shadow-ghost` |"): ["`shadow-raised` has no row",
                                                                         "row `shadow-ghost` names no shadow-* component"],
            TREATED.replace("0 1px 2px 0 / 12%", "0 1px 2px rgba(0,0,0,.1)"): ["should read `x y blur [spread] / opacity%`"],
            TREATED.replace("    height: 1px\n  border-hairline-dark", "  border-hairline-dark"): ["give the border width as height"],
            TREATED.replace('backgroundColor: "{colors.border}"\n    height', 'backgroundColor: "#D1D5DB"\n    height'):
                ["must reference a colour token"],
        }
        for text, messages in cases.items():
            problems = rp.treatments(rp.parse_design(text))[2]
            for message in messages:
                with self.subTest(message=message):
                    self.assertTrue(any(message in p for p in problems), problems)


class CliTest(unittest.TestCase):
    def run_cli(self, text, out_suffix="", specimens=FULL_SPECIMENS):
        with tempfile.TemporaryDirectory() as tmp:
            design = os.path.join(tmp, "DESIGN.md")
            with open(design, "w", encoding="utf-8") as f:
                f.write(text)
            out = os.path.join(tmp, "docs", "design")
            if specimens:
                os.makedirs(os.path.join(out, "specimens"))
                with open(os.path.join(out, "specimens", "all.html"), "w", encoding="utf-8") as f:
                    f.write(specimens)
            result = subprocess.run([sys.executable, SCRIPT, design, out + out_suffix], capture_output=True, text=True)
            written = sorted(os.listdir(out)) if os.path.isdir(out) else []
            return result, written

    def test_writes_tokens_and_both_pages(self):
        result, written = self.run_cli(TWO_MODES)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(written, ["components.html", "index.html", "specimens", "tokens.css"])
        self.assertIn("6 from specimens, 0 treatments", result.stdout)

    def test_reports_written_paths_without_doubled_slashes(self):
        result, _ = self.run_cli(TWO_MODES, out_suffix="/")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("//", result.stdout)

    def test_missing_specimens_fail_but_still_write(self):
        result, written = self.run_cli(TWO_MODES, specimens="")
        self.assertEqual(result.returncode, 1)
        self.assertIn("no specimen for: button-primary, button-primary-dark, input, card, divider, badge", result.stderr)
        self.assertEqual(written, ["components.html", "index.html", "tokens.css"])

    def test_broken_component_reference_fails_but_still_writes(self):
        result, written = self.run_cli(TWO_MODES + "- Ghost → `@docs/design/components.html#ghost`\n")
        self.assertEqual(result.returncode, 1)
        self.assertIn("#ghost` names no component", result.stderr)
        self.assertIn("components.html", written)

    def test_parse_error_reports_file_and_line(self):
        result, written = self.run_cli(TWO_MODES.replace("md: 16px", "md: [16px]"), specimens="")
        self.assertEqual(result.returncode, 1)
        self.assertRegex(result.stderr, r"DESIGN\.md:\d+: unsupported YAML value")
        self.assertEqual(written, [])


if __name__ == "__main__":
    unittest.main()
