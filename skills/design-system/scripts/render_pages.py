#!/usr/bin/env python3
"""Render a DESIGN.md into visual reference pages and a token stylesheet.

  tokens.css       every token as a CSS custom property: the names
                   `design.md export --format css-vars` uses for colours,
                   spacing and radii, Tailwind's names for typography, and a
                   `[data-mode]` switch to the second colour mode
  index.html       the system at a glance: colours, type scale, spacing, radii
  components.html  every component, each wrapped in a `<!-- COMPONENT: name -->`
                   marker with a matching id, so DESIGN.md can reference
                   `@docs/design/components.html#name`

Border treatments (`border-<name>` components: colour as backgroundColor,
width as height) and shadow types (`shadow-<name>` components carrying the
shadow colour, with geometry in the Elevation & Depth table) become
`--border-<name>` and `--shadow-<name>` in tokens.css and are drawn from it.

Other components are drawn from specimens: `<output-dir>/specimens/<family>.html`
files holding one `<template data-component="name">` fragment per component
and `<style>` blocks that use only tokens.css variables. A component without a
fragment is drawn from its tokens instead, and reported.

The front matter is read with a deliberately small YAML subset: nested block
mappings of plain or quoted scalars, the shape design_template.md writes. Any
other YAML (flow collections, lists, block scalars, anchors, tabs) is rejected
with its line number rather than guessed at.

Usage:
  python3 render_pages.py <DESIGN.md> <output-dir>

Exit codes:
  0 = pages written, every component drawn from a valid specimen
  1 = DESIGN.md could not be parsed (nothing written); or a components.html
      reference names no component, a specimen breaks the rules, or a
      component has no specimen (pages are still written)
  2 = usage error or unreadable file
"""
import html
import os
import re
import sys
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple, Union

Tree = Dict[str, Union[str, "Tree"]]

MODE_GROUPS = ("light", "dark")
TREATMENTS = ("border", "shadow")
LENGTH = r"-?\d+(?:\.\d+)?(?:px|rem|em)?"
SHADOW_LAYER = re.compile(rf"^(inset\s+)?({LENGTH})\s+({LENGTH})\s+({LENGTH})(?:\s+({LENGTH}))?\s*/\s*(\d+(?:\.\d+)?)%$")
SHADOW_ROW = re.compile(r"^\|\s*`(shadow-[A-Za-z0-9_-]+)`\s*\|\s*`([^`]+)`\s*\|")
REFERENCE = re.compile(r"^\{([A-Za-z0-9_.-]+)\}$")
FILE_REFERENCE = re.compile(r"`@([^`#\s]+)#([^`\s]+)`")
COMPONENT_PROPERTIES = {
    "backgroundColor": "background",
    "textColor": "color",
    "rounded": "border-radius",
    "padding": "padding",
    "height": "height",
    "width": "width",
}
TYPOGRAPHY_PROPERTIES = {
    "fontFamily": "font-family",
    "fontSize": "font-size",
    "fontWeight": "font-weight",
    "lineHeight": "line-height",
    "letterSpacing": "letter-spacing",
    "fontFeature": "font-feature-settings",
    "fontVariation": "font-variation-settings",
}


class DesignError(Exception):
    """A DESIGN.md problem, reported as `DESIGN.md:<line>: <message>`."""

    def __init__(self, message: str, line: Optional[int] = None):
        super().__init__(message)
        self.line = line


# --- Parsing -----------------------------------------------------------------


def split_front_matter(text: str) -> Tuple[List[str], int, str]:
    """Return (front-matter lines, line number of the first one, markdown body)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise DesignError("DESIGN.md must start with a `---` front-matter block", 1)
    for end in range(1, len(lines)):
        if lines[end].strip() == "---":
            return lines[1:end], 2, "\n".join(lines[end + 1:])
    raise DesignError("front matter has no closing `---`", 1)


def parse_scalar(raw: str, line: int) -> str:
    value = raw.strip()
    if value.startswith('"'):
        match = re.match(r'^"((?:[^"\\]|\\.)*)"\s*(#.*)?$', value)
        if not match:
            raise DesignError("unterminated double-quoted value", line)
        return re.sub(r"\\(.)", r"\1", match.group(1))
    if value.startswith("'"):
        match = re.match(r"^'((?:[^']|'')*)'\s*(#.*)?$", value)
        if not match:
            raise DesignError("unterminated single-quoted value", line)
        return match.group(1).replace("''", "'")
    if value[:1] in "[{|>&*!":
        raise DesignError(f"unsupported YAML value `{value}`: use a plain or quoted scalar", line)
    return re.sub(r"\s+#.*$", "", value)


def parse_key(raw: str, line: int) -> str:
    key = raw.strip()
    if len(key) >= 2 and key[0] == key[-1] and key[0] in "\"'":
        return key[1:-1]
    if not re.match(r"^[A-Za-z0-9_.-]+$", key):
        raise DesignError(f"unsupported key `{key}`", line)
    return key


def parse_yaml_subset(lines: List[str], first_line: int = 1) -> Tree:
    """Parse nested block mappings of scalars; reject everything else."""
    root: Tree = {}
    stack: List[Tuple[int, Tree]] = [(0, root)]
    pending: Optional[Tuple[str, Tree, int, int]] = None  # key, parent, indent, line
    for offset, text in enumerate(lines):
        line = first_line + offset
        if "\t" in text[: len(text) - len(text.lstrip())]:
            raise DesignError("tabs are not allowed in indentation", line)
        stripped = text.strip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = len(text) - len(text.lstrip(" "))
        if pending:
            key, parent, parent_indent, _ = pending
            if indent <= parent_indent:
                raise DesignError(f"`{key}:` has no indented entries", pending[3])
            child: Tree = {}
            parent[key] = child
            stack.append((indent, child))
            pending = None
        else:
            while stack[-1][0] > indent:
                stack.pop()
            if stack[-1][0] != indent:
                raise DesignError("indentation does not match any enclosing block", line)
        container = stack[-1][1]
        if stripped.startswith("- "):
            raise DesignError("lists are not supported", line)
        key_part, colon, value_part = stripped.partition(":")
        if not colon:
            raise DesignError(f"expected `key: value`, got `{stripped}`", line)
        key = parse_key(key_part, line)
        if key in container:
            raise DesignError(f"duplicate key `{key}`", line)
        value = value_part.strip()
        if re.match(r"^#[0-9A-Fa-f]{3,8}\b", value):
            raise DesignError(f"quote the colour value: `{key}: \"{value.split()[0]}\"`", line)
        if not value or value.startswith("#"):
            container[key] = {}
            pending = (key, container, indent, line)
        else:
            container[key] = parse_scalar(value, line)
    if pending:
        raise DesignError(f"`{pending[0]}:` has no indented entries", pending[3])
    return root


# --- Model -------------------------------------------------------------------


@dataclass(frozen=True)
class Swatch:
    token: str
    value: str
    mode: Optional[str]


@dataclass(frozen=True)
class Component:
    name: str
    properties: Dict[str, Union[str, Dict[str, str]]]
    mode: Optional[str]
    refs: Dict[str, str] = field(default_factory=dict)  # property -> value as written

    @property
    def kind(self) -> str:
        base = self.name
        if self.mode and base.endswith("-" + self.mode):
            base = base[: -len(self.mode) - 1]
        for kind in TREATMENTS:
            if base.startswith(kind + "-"):
                return kind
        if base.endswith(("divider", "outline")):
            return "rule"
        for kind in ("button", "input", "card"):
            if base == kind or base.startswith(kind + "-"):
                return kind
        return "box"


@dataclass(frozen=True)
class DesignSystem:
    name: str
    description: str
    default_mode: Optional[str]
    alternate_mode: Optional[str]
    swatches: List[Swatch]
    typography: Dict[str, Dict[str, str]]
    spacing: Dict[str, str]
    rounded: Dict[str, str]
    components: List[Component]
    references: List[Tuple[str, str]] = field(default_factory=list)
    shadow_geometry: Dict[str, str] = field(default_factory=dict)

    def surface(self, mode: Optional[str]) -> Tuple[str, str]:
        by_token = {(s.mode, s.token): s.value for s in self.swatches}
        prefix = mode if mode == self.alternate_mode else None
        return (by_token.get((prefix, "surface"), "#ffffff"),
                by_token.get((prefix, "on-surface"), "#111111"))


def lookup(tree: Tree, path: str):
    node: Union[str, Tree] = tree
    for part in path.split("."):
        if not isinstance(node, dict) or part not in node:
            raise DesignError(f"unknown token reference `{{{path}}}`")
        node = node[part]
    return node


def resolve(tree: Tree, value: str):
    match = REFERENCE.match(value)
    return lookup(tree, match.group(1)) if match else value


def flat(group: Union[str, Tree, None]) -> Dict[str, str]:
    return {k: v for k, v in (group or {}).items() if isinstance(v, str)} if isinstance(group, dict) else {}


def build(tree: Tree, body: str) -> DesignSystem:
    colors = tree.get("colors", {})
    groups = [k for k, v in colors.items() if isinstance(v, dict)] if isinstance(colors, dict) else []
    alternate = next((g for g in groups if g in MODE_GROUPS), None)
    default = None if alternate is None else ("light" if alternate == "dark" else "dark")
    swatches = [Swatch(k, v, None) for k, v in flat(colors).items()]
    for group in groups:
        swatches += [Swatch(k, v, group) for k, v in flat(colors[group]).items()]

    typography: Dict[str, Dict[str, str]] = {}
    for token, spec in (tree.get("typography") or {}).items():
        if isinstance(spec, dict):
            typography[token] = flat(spec)

    components = []
    declared = tree.get("components") or {}
    for name, props in declared.items():
        if not isinstance(props, dict):
            raise DesignError(f"component `{name}` must be a mapping of properties")
        resolved = {}
        for prop, value in props.items():
            if not isinstance(value, str):
                raise DesignError(f"component `{name}` property `{prop}` must be a value or reference")
            target = resolve(tree, value)
            resolved[prop] = flat(target) if isinstance(target, dict) else target
        mode = alternate if alternate and name.endswith("-" + alternate) else default
        components.append(Component(name, resolved, mode, dict(props)))
    by_name = {c.name: c for c in components}
    components = [Component(c.name, {**inherited(c.name, c.mode, by_name), **c.properties}, c.mode, c.refs)
                  for c in components]

    return DesignSystem(
        name=str(tree.get("name", "Design system")),
        description=str(tree.get("description", "")),
        default_mode=default,
        alternate_mode=alternate,
        swatches=swatches,
        typography=typography,
        spacing=flat(tree.get("spacing")),
        rounded=flat(tree.get("rounded")),
        components=components,
        references=FILE_REFERENCE.findall(body),
        shadow_geometry=elevation_table(body),
    )


def elevation_table(body: str) -> Dict[str, str]:
    """Rows of the Elevation & Depth table: `shadow-<name>` -> geometry."""
    section = re.search(r"(?ms)^## Elevation(?: & Depth)?[ \t]*$(.*?)(?=^## |\Z)", body)
    rows = (SHADOW_ROW.match(line.strip()) for line in (section.group(1) if section else "").splitlines())
    return {m.group(1): m.group(2).strip() for m in rows if m}


COLOUR_PROPERTIES = ("backgroundColor", "textColor")


def inherited(name: str, mode: Optional[str],
              by_name: Dict[str, Component]) -> Dict[str, Union[str, Dict[str, str]]]:
    """Properties of the nearest base component: `button-primary` for `button-primary-hover`.
    A base in another mode lends its shape but not its colours."""
    parts = name.split("-")
    for cut in range(len(parts) - 1, 0, -1):
        base = "-".join(parts[:cut])
        if base in by_name:
            props = {**inherited(base, mode, by_name), **by_name[base].properties}
            if by_name[base].mode != mode:
                props = {k: v for k, v in props.items() if k not in COLOUR_PROPERTIES}
            return props
    return {}


def label(component: Component) -> str:
    """`button-primary-hover` -> `Primary hover`; a bare kind name stays as it is."""
    words = component.name.split("-")
    if component.kind in ("button", "input", "card") and len(words) > 1 and words[0] == component.kind:
        words = words[1:]
    text = " ".join(words)
    return text[:1].upper() + text[1:]


def parse_design(text: str) -> DesignSystem:
    lines, first, body = split_front_matter(text)
    return build(parse_yaml_subset(lines, first), body)


def broken_references(system: DesignSystem, design_path: str, out_dir: str) -> List[str]:
    target = os.path.normpath(os.path.join(out_dir, "components.html"))
    names = {c.name for c in system.components}
    base = os.path.dirname(os.path.abspath(design_path))
    return [f"`@{path}#{fragment}` names no component"
            for path, fragment in system.references
            if os.path.normpath(os.path.join(base, path)) == os.path.abspath(target)
            and fragment not in names]


# --- Tokens and specimens ----------------------------------------------------

TAILWIND_TYPOGRAPHY = (("fontFamily", "font"), ("fontSize", "text"), ("lineHeight", "text-{}--line-height"),
                       ("letterSpacing", "tracking"), ("fontWeight", "font-weight"))
TEMPLATE = re.compile(r'<template\s+data-component="([^"]+)"\s*>(.*?)</template>', re.S)
STYLE_BLOCK = re.compile(r"<style[^>]*>(.*?)</style>", re.S)
STYLE_ATTR = re.compile(r'style="([^"]*)"')
VAR_USE = re.compile(r"var\(\s*(--[A-Za-z0-9_-]+)")
VAR_DECLARED = re.compile(r"(--[A-Za-z0-9_-]+)\s*:")
LITERAL_COLOUR = re.compile(r"#[0-9A-Fa-f]{3,8}\b|\b(?:rgba?|hsla?|hwb|lab|lch|oklab|oklch|color)\(")


def token_variables(system: DesignSystem) -> Dict[str, str]:
    """Every tokens.css custom property in the default mode, in export order."""
    out: Dict[str, str] = {}
    for s in system.swatches:
        out[f"--color-{s.mode + '-' if s.mode else ''}{s.token}"] = s.value
    out.update({f"--spacing-{k}": v for k, v in system.spacing.items()})
    out.update({f"--rounded-{k}": v for k, v in system.rounded.items()})
    for token, spec in system.typography.items():
        for prop, name in TAILWIND_TYPOGRAPHY:
            if prop in spec:
                var = f"--{name.format(token)}" if "{}" in name else f"--{name}-{token}"
                out[var] = f'"{spec[prop]}"' if prop == "fontFamily" else spec[prop]
    out.update(treatments(system)[0])
    return out


def colour_token(component: Component) -> Optional[str]:
    """The mode-neutral colour token a component's backgroundColor references."""
    match = REFERENCE.match(component.refs.get("backgroundColor", ""))
    if not match or not match.group(1).startswith("colors."):
        return None
    return match.group(1).split(".")[-1]


def treatments(system: DesignSystem) -> Tuple[Dict[str, str], Dict[str, str], List[str]]:
    """(default-mode `--border-*`/`--shadow-*` variables, second-mode shadow overrides, problems).
    A second-mode shadow gets its own variable only when the Elevation & Depth table has a row for it."""
    out: Dict[str, str] = {}
    alternate: Dict[str, str] = {}
    problems: List[str] = []
    for c in system.components:
        if c.kind not in TREATMENTS:
            continue
        second_mode = bool(system.alternate_mode) and c.mode == system.alternate_mode
        if second_mode and not (c.kind == "shadow" and c.name in system.shadow_geometry):
            continue
        token = colour_token(c)
        if not token:
            problems.append(f"`{c.name}`: backgroundColor must reference a colour token")
            continue
        colour = f"var(--color-{token})"
        if c.kind == "border":
            width = c.properties.get("height")
            if isinstance(width, str):
                out[f"--{c.name}"] = f"{width} solid {colour}"
            else:
                problems.append(f"`{c.name}`: give the border width as height")
            continue
        geometry = system.shadow_geometry.get(c.name)
        if geometry is None:
            problems.append(f"`{c.name}` has no row in the Elevation & Depth table")
            continue
        layers = [SHADOW_LAYER.match(layer.strip()) for layer in geometry.split(",")]
        if not all(layers):
            problems.append(f"`{c.name}`: geometry `{geometry}` should read `x y blur [spread] / opacity%`")
            continue
        value = ", ".join(
            f"{'inset ' if m.group(1) else ''}{' '.join(p for p in m.group(2, 3, 4, 5) if p)} "
            f"color-mix(in srgb, {colour} {m.group(6)}%, transparent)" for m in layers)
        if second_mode:
            alternate[treatment_variable(c, system)] = value
        else:
            out[f"--{c.name}"] = value
    shadows = {c.name for c in system.components if c.kind == "shadow"}
    problems += [f"Elevation & Depth table row `{n}` names no shadow-* component"
                 for n in system.shadow_geometry if n not in shadows]
    return out, alternate, problems


def render_tokens(system: DesignSystem) -> str:
    lines = [f"  {k}: {v};" for k, v in token_variables(system).items()]
    css = ":root {\n" + "\n".join(lines) + "\n}\n"
    alt = system.alternate_mode
    if alt:
        switch = [f"  --color-{s.token}: var(--color-{alt}-{s.token});" for s in system.swatches if s.mode == alt]
        switch += [f"  {k}: {v};" for k, v in treatments(system)[1].items()]
        css += f'[data-mode="{alt}"] {{\n' + "\n".join(switch) + "\n}\n"
    return css


@dataclass(frozen=True)
class Specimens:
    styles: List[Tuple[str, str]]          # (file, css)
    fragments: Dict[str, Tuple[str, str]]  # component -> (file, html)
    problems: List[str]


def load_specimens(system: DesignSystem, folder: str) -> Specimens:
    names = {c.name for c in system.components}
    defined = set(token_variables(system))
    alt = system.alternate_mode
    styles: List[Tuple[str, str]] = []
    fragments: Dict[str, Tuple[str, str]] = {}
    problems: List[str] = []
    files = sorted(f for f in os.listdir(folder) if f.endswith(".html")) if os.path.isdir(folder) else []
    for file in files:
        rel = f"specimens/{file}"
        with open(os.path.join(folder, file), encoding="utf-8") as f:
            text = f.read()
        css = [m.group(1) for m in STYLE_BLOCK.finditer(text)]
        styles += [(rel, block) for block in css]
        css += [m.group(1) for m in STYLE_ATTR.finditer(text)]
        own = {v for block in css for v in VAR_DECLARED.findall(block)}
        for block in css:
            if LITERAL_COLOUR.search(block):
                problems.append(f"{rel}: hard-coded colour `{LITERAL_COLOUR.search(block).group(0)}`; use a --color-* variable")
            for var in sorted(set(VAR_USE.findall(block)) - own):
                if alt and var.startswith(f"--color-{alt}-"):
                    problems.append(f"{rel}: `{var}` names a mode; use `--color-{var[len(alt) + 9:]}`, which follows the mode")
                elif var not in defined:
                    problems.append(f"{rel}: `{var}` is not defined in tokens.css")
        for match in TEMPLATE.finditer(text):
            name = match.group(1)
            if name not in names:
                problems.append(f"{rel}: `{name}` names no component")
            elif name in fragments:
                problems.append(f"{rel}: `{name}` already has a fragment in {fragments[name][0]}")
            else:
                fragments[name] = (rel, match.group(2).strip())
    return Specimens(styles, fragments, problems)


def fragment_for(component: Component, specimens: Specimens, system: DesignSystem) -> Optional[Tuple[str, str]]:
    """A component's own fragment; a second-mode entry falls back to its default-mode twin."""
    if component.name in specimens.fragments:
        return specimens.fragments[component.name]
    suffix = f"-{system.alternate_mode}"
    if system.alternate_mode and component.name.endswith(suffix):
        return specimens.fragments.get(component.name[: -len(suffix)])
    return None


def missing_specimens(system: DesignSystem, specimens: Specimens) -> List[str]:
    return [c.name for c in system.components
            if c.kind not in TREATMENTS and not fragment_for(c, specimens, system)]


def treatment_variable(component: Component, system: DesignSystem) -> str:
    suffix = f"-{system.alternate_mode}"
    name = component.name
    if system.alternate_mode and name.endswith(suffix):
        name = name[: -len(suffix)]
    return f"--{name}"


# --- Rendering ---------------------------------------------------------------

e = html.escape

PAGE_CSS = """
  * { box-sizing: border-box; }
  body { margin: 0; padding: 32px; font: 15px/1.5 system-ui, sans-serif; background: var(--page-bg); color: var(--page-fg); }
  header { display: flex; justify-content: space-between; align-items: baseline; gap: 24px; margin-bottom: 32px; }
  header h1 { margin: 0; font-size: 24px; }
  header p { margin: 4px 0 0; opacity: .75; max-width: 70ch; }
  nav a, header a { color: inherit; }
  h2 { font-size: 13px; text-transform: uppercase; letter-spacing: .08em; opacity: .7; margin: 40px 0 16px; }
  .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(180px, 1fr)); gap: 16px; }
  .grid.components { grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); }
  .swatch div { height: 64px; border-radius: 8px; border: 1px solid rgb(128 128 128 / .3); }
  .swatch p, figcaption { margin: 6px 0 0; font: 12px/1.4 ui-monospace, monospace; opacity: .8; }
  .type-row { display: grid; grid-template-columns: 220px 1fr; gap: 24px; padding: 16px 0; border-top: 1px solid rgb(128 128 128 / .25); }
  .type-row code { font-size: 12px; opacity: .8; }
  .scale p { margin: 6px 0 0; font: 12px/1.4 ui-monospace, monospace; opacity: .8; }
  .bar { height: 12px; max-width: 100%; background: currentColor; opacity: .6; border-radius: 2px; }
  .radius { width: 72px; height: 72px; border: 2px solid currentColor; opacity: .7; }
  .component { margin: 0; padding: 16px; border: 1px dashed rgb(128 128 128 / .35); border-radius: 8px; min-width: 0; overflow: hidden; }
  .component > .specimen { min-height: 40px; display: flex; align-items: center; }
  .fallback button, .fallback input { border: 0; font: inherit; white-space: nowrap; max-width: 100%; overflow: hidden; text-overflow: ellipsis; }
  .fallback label { display: flex; flex-direction: column; gap: 4px; width: 100%; font-size: 12px; }
  .fallback .rule { width: 100%; }
  .component .source { opacity: .6; }
  .treatment { width: 100%; padding: 16px; border-radius: 8px; background: var(--page-bg); font-size: 13px; }
  .unloaded::after { content: " (not loaded from Google Fonts)"; font: 11px ui-monospace, monospace; opacity: .7; }
"""

FONT_CHECK_JS = """
  document.fonts.ready.then(() => {
    const loaded = new Set([...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/["']/g, '')));
    document.querySelectorAll('[data-font]').forEach(el => { if (!loaded.has(el.dataset.font)) el.classList.add('unloaded'); });
  });
"""

TOGGLE_JS = """
  const toggle = document.getElementById('mode-toggle');
  toggle.addEventListener('click', () => {
    const next = document.body.dataset.mode === '%(default)s' ? '%(alternate)s' : '%(default)s';
    toggle.textContent = 'Switch to ' + document.body.dataset.mode;
    document.body.dataset.mode = next;
  });
"""


def font_links(system: DesignSystem) -> str:
    weights: Dict[str, set] = {}
    for spec in system.typography.values():
        family = spec.get("fontFamily")
        if family:
            weights.setdefault(family, set()).add(spec.get("fontWeight", "400"))
    links = []
    for family, ws in sorted(weights.items()):
        axis = ";".join(sorted(ws, key=lambda w: int(w) if w.isdigit() else 0))
        query = family.replace(" ", "+") + (f":wght@{axis}" if all(w.isdigit() for w in ws) else "")
        links.append(f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={e(query)}&amp;display=swap">')
    return "\n".join(links)


def typography_css(spec: Dict[str, str]) -> str:
    parts = []
    for prop, css in TYPOGRAPHY_PROPERTIES.items():
        if prop in spec:
            value = f'"{spec[prop]}", system-ui, sans-serif' if prop == "fontFamily" else spec[prop]
            parts.append(f"{css}: {value}")
    return "; ".join(parts)


def component_css(component: Component) -> str:
    parts = []
    for prop, value in component.properties.items():
        if prop == "typography" and isinstance(value, dict):
            parts.append(typography_css(value))
        elif prop == "size" and isinstance(value, str):
            parts += [f"width: {value}", f"height: {value}"]
        elif prop in COMPONENT_PROPERTIES and isinstance(value, str):
            parts.append(f"{COMPONENT_PROPERTIES[prop]}: {value}")
    return "; ".join(p for p in parts if p)


def mode_attr(mode: Optional[str]) -> str:
    return f' data-show="{e(mode)}"' if mode else ""


def mode_css(system: DesignSystem) -> str:
    rules = []
    for mode in filter(None, (system.default_mode, system.alternate_mode)):
        bg, fg = system.surface(mode)
        rules.append(f'body[data-mode="{mode}"] {{ --page-bg: {bg}; --page-fg: {fg}; }}')
        rules.append(f'body[data-mode="{mode}"] [data-show]:not([data-show="{mode}"]) {{ display: none; }}')
    if not system.default_mode:
        bg, fg = system.surface(None)
        rules.append(f"body {{ --page-bg: {bg}; --page-fg: {fg}; }}")
    return "\n  ".join(rules)


def page(system: DesignSystem, title: str, nav: str, content: str, head: str = "") -> str:
    toggle, script = "", FONT_CHECK_JS
    if system.default_mode:
        toggle = f'<button type="button" id="mode-toggle">Switch to {e(system.alternate_mode)}</button>'
        script += TOGGLE_JS % {"default": system.default_mode, "alternate": system.alternate_mode}
    body_mode = f' data-mode="{e(system.default_mode)}"' if system.default_mode else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(system.name)} — {e(title)}</title>
{font_links(system)}{head}
<style>{PAGE_CSS}
  {mode_css(system)}
</style>
</head>
<body{body_mode}>
<header>
  <div><h1>{e(system.name)} — {e(title)}</h1><p>{e(system.description)}</p></div>
  <nav>{nav} {toggle}</nav>
</header>
{content}
<p><small>Generated from DESIGN.md. Edit DESIGN.md, then regenerate; don't edit this page.</small></p>
<script>{script}</script>
</body>
</html>
"""


def swatch_mode(system: DesignSystem, swatch: Swatch) -> Optional[str]:
    if swatch.mode is None:
        return system.default_mode
    return swatch.mode if swatch.mode == system.alternate_mode else None


def render_index(system: DesignSystem) -> str:
    swatches = "".join(
        f'<div class="swatch"{mode_attr(swatch_mode(system, s))}>'
        f'<div style="background: {e(s.value)}"></div>'
        f'<p>{e((s.mode + ".") if s.mode else "")}{e(s.token)}<br>{e(s.value)}</p></div>'
        for s in system.swatches)
    sample = system.description or system.name
    type_rows = "".join(
        f'<div class="type-row"><code>{e(token)}<br>{e(", ".join(f"{k} {v}" for k, v in spec.items()))}</code>'
        f'<div style="{e(typography_css(spec))}" data-font="{e(spec.get("fontFamily", ""))}">{e(sample)}</div></div>'
        for token, spec in system.typography.items())
    spacing = "".join(
        f'<div class="scale"><div class="bar" style="width: {e(v)}"></div><p>{e(k)} · {e(v)}</p></div>'
        for k, v in system.spacing.items())
    radii = "".join(
        f'<div class="scale"><div class="radius" style="border-radius: {e(v)}"></div><p>{e(k)} · {e(v)}</p></div>'
        for k, v in system.rounded.items())
    content = (f"<h2>Colors</h2><div class=\"grid\">{swatches}</div>"
               f"<h2>Typography</h2>{type_rows}"
               f"<h2>Spacing</h2><div class=\"grid\">{spacing}</div>"
               f"<h2>Shapes</h2><div class=\"grid\">{radii}</div>"
               f"{treatment_section(system, 'border', 'Borders')}{treatment_section(system, 'shadow', 'Shadows')}"
               "<h2>Elevation, motion, and voice</h2><p>These are described in prose in "
               "<code>DESIGN.md</code>.</p>")
    return page(system, "Design system", '<a href="components.html">Components →</a>', content,
                '\n<link rel="stylesheet" href="tokens.css">')


def treatment_section(system: DesignSystem, kind: str, title: str) -> str:
    variables = treatments(system)[0]
    css = "border" if kind == "border" else "box-shadow"
    cells = "".join(
        f'<div class="scale"><div class="treatment" style="{css}: var({e(var)})"></div><p>{e(var)}<br>{e(value)}</p></div>'
        for var, value in variables.items() if var.startswith(f"--{kind}-"))
    return f'<h2>{title}</h2><div class="grid">{cells}</div>' if cells else ""


def specimen(component: Component) -> str:
    style = e(component_css(component))
    name = e(label(component))
    if component.kind == "button":
        return f'<button type="button" style="{style}">{name}</button>'
    if component.kind == "input":
        return f'<label>{name}<input value="{name}" style="{style}"></label>'
    if component.kind == "card":
        return f'<div style="{style}"><strong>{name}</strong><p style="margin: 4px 0 0">Card content.</p></div>'
    if component.kind == "rule":
        return f'<div class="rule" style="min-height: 1px; {style}"></div>'
    return f'<div style="{style}">{name}</div>'


def render_components(system: DesignSystem, specimens: Optional[Specimens] = None) -> str:
    specimens = specimens or Specimens([], {}, [])
    figures = []
    for c in system.components:
        tokens = ", ".join(f"{k}: {v if isinstance(v, str) else 'composite'}" for k, v in c.properties.items())
        found = fragment_for(c, specimens, system)
        if c.kind in TREATMENTS:
            css = "border" if c.kind == "border" else "box-shadow"
            var = treatment_variable(c, system)
            drawing = f'<div class="specimen"><div class="treatment" style="{css}: var({e(var)})">{e(var)}</div></div>'
            source = '<br><span class="source">treatment: drawn from tokens.css</span>'
        elif found:
            drawing = f'<div class="specimen">{found[1]}</div>'
            source = f'<br><span class="source">{e(found[0])}</span>'
        else:
            drawing = f'<div class="specimen fallback">{specimen(c)}</div>'
            source = '<br><span class="source">no specimen: drawn from tokens</span>'
        figures.append(
            f'<!-- COMPONENT: {e(c.name)} -->\n'
            f'<figure class="component" id="{e(c.name)}"{mode_attr(c.mode)}>'
            f'{drawing}<figcaption>{e(c.name)}<br>{e(tokens)}{source}</figcaption></figure>')
    head = '\n<link rel="stylesheet" href="tokens.css">' + "".join(
        f'\n<style data-specimen="{e(file)}">{css}</style>' for file, css in specimens.styles)
    content = f'<div class="grid components">{"".join(figures)}</div>'
    return page(system, "Components", '<a href="index.html">← Overview</a>', content, head)


def write_pages(system: DesignSystem, out_dir: str) -> Specimens:
    os.makedirs(out_dir, exist_ok=True)
    specimens = load_specimens(system, os.path.join(out_dir, "specimens"))
    pages = (("tokens.css", render_tokens(system)), ("index.html", render_index(system)),
             ("components.html", render_components(system, specimens)))
    for name, text in pages:
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as f:
            f.write(text)
    return specimens


def main(argv: List[str]) -> int:
    if len(argv) != 3:
        print("Usage: python3 render_pages.py <DESIGN.md> <output-dir>", file=sys.stderr)
        return 2
    design_path, out_dir = argv[1], argv[2]
    try:
        with open(design_path, encoding="utf-8") as f:
            text = f.read()
    except OSError as err:
        print(f"Cannot read {design_path}: {err}", file=sys.stderr)
        return 2
    try:
        system = parse_design(text)
    except DesignError as err:
        where = f":{err.line}" if err.line else ""
        print(f"{design_path}{where}: {err}", file=sys.stderr)
        return 1
    specimens = write_pages(system, out_dir)
    problems = [f"{design_path}: {p}" for p in broken_references(system, design_path, out_dir)]
    problems += [os.path.join(out_dir, p) for p in specimens.problems]
    problems += [f"{design_path}: {p}" for p in treatments(system)[2]]
    missing = missing_specimens(system, specimens)
    if missing:
        problems.append(f"no specimen for: {', '.join(missing)}")
    for problem in problems:
        print(problem, file=sys.stderr)
    written = ", ".join(os.path.join(out_dir, n) for n in ("tokens.css", "index.html", "components.html"))
    treated = sum(1 for c in system.components if c.kind in TREATMENTS)
    print(f"Wrote {written} ({len(system.components)} components: "
          f"{len(system.components) - treated - len(missing)} from specimens, {treated} treatments)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
