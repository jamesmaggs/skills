# Add a component

Add one component to an existing `DESIGN.md` without changing the rest of the system.

## 1. Read the system

Run `python3 scripts/render_pages.py DESIGN.md docs/design/` and read `DESIGN.md`. If the renderer reports a parse error, show it and stop. Note any other findings, such as components without a specimen, and tell the user at the end; they don't block the new component.

If the user hasn't named the component, ask what it is. If a component with that name already exists, ask whether to redesign it; stop if the user declines.

## 2. Interview

Ask one question at a time, free text, skipping anything already answered:

- What the component does and where it appears.
- What it contains: text, icon, number, image, nested controls.
- Its states: default, hover, focus, disabled, plus any of error, selected, loading that apply.
- Its variants: sizes, emphasis levels, or meanings (e.g. success, warning).

Take labels and sample copy from the Voice & Content Strategy section. **Stop when** you can draw every state and variant without guessing. Summarise back and confirm.

## 3. Candidates

Copy `assets/component_candidates_template.html` to `docs/design/component-candidates.html` and fill three candidates following its comments and the styling rules in `assets/specimen_template.html`:

- Build from existing tokens. Vary treatment, not the system: filled, outlined, or tonal; emphasis; shape within the existing `rounded` scale; density within the existing `spacing` scale. Every pair differs on at least two of these.
- Propose a new token only when no existing one fits (e.g. a success colour the palette lacks). Flag it on the page with its value and its contrast ratio against the surface it sits on: 4.5:1 for text, 3:1 for outlines and non-text indicators. In a two-mode system, propose its counterpart for the other mode too.
- Show every state and variant, in every mode, beside the existing reference component the template names.

Open the page in the browser and ask which candidate is closest. Let the user pick, blend, or adjust; for a blend or adjustment, rewrite the page with three tighter variations and ask again. If the chosen candidate proposes new tokens, ask whether to add them; if the user declines, rework it from existing tokens. **Stop when** the user recognises one candidate as theirs.

## 4. Write it into DESIGN.md

Edit only what the component needs, following the rules in `assets/design_template.md`:

- Add the component as a base entry `<name>` plus one entry per variant and state, named `<name>-<variant>` and `<name>-<variant>-<state>` (e.g. `status-badge`, `status-badge-resolved`), so each inherits from the base. In a two-mode system, add a `-<mode>` entry for each. Put a part's colour (a dot, an icon) on the variant entry that owns it, and describe the part in the Components bullet.
- Add agreed new tokens beside their peers, with their counterparts in the mode group. Describe each in the section that owns it (Colors, Typography, Layout, or Shapes).
- Add one Components bullet ending with `@docs/design/components.html#<name>`.
- Save the chosen candidate as `docs/design/specimens/<name>.html` from `assets/specimen_template.html`: one fragment per entry, its CSS unchanged apart from renaming proposed tokens to their final names.
- Add a Do or Don't only if the user stated a rule for the component's use.

Leave every other token, component, and line of prose as it was. If the component makes an existing line untrue (e.g. a colour "reserved for errors" now also marks a status), show the user a corrected line and change it only with their agreement.

## 5. Validate and tidy up

Run Step 6 of `SKILL.md`. Then delete `docs/design/component-candidates.html` and tell the user the component is in `docs/design/components.html#<name>`.
