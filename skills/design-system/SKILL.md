---
name: design-system
description: Designs a new visual design system through an interview and a rendered three-candidate preview, producing a spec-valid DESIGN.md in the project root, with HTML summary pages and reference component specimens in docs/design. Also refreshes those pages, or adds a component, for an existing DESIGN.md.
disable-model-invocation: true
compatibility: Requires Python 3.9+, Node.js with npx, for the @google/design.md linter, and a web browser to view the pages.
---

# Design System

Design a new visual system from scratch: interview, three rendered candidates, a pick, then a `DESIGN.md` that passes Google's linter, with summary pages rendered from it. The template, the candidates page, the renderer, and the linter are a contract — don't skip them.

## Step 1: Check the project

If `DESIGN.md` exists in the project root, ask whether to **replace** it with a fresh design system, **refresh** its summary pages, or **add a component** to it, unless the request already says which. For refresh, go straight to Step 6. To add a component, follow [references/add-component.md](references/add-component.md) instead of Steps 2–7. Stop if the user wants none of these.

Read `VOICE.md` from the project root if it exists.

## Step 2: Interview

Talk conversationally — free text, not multiple-choice. Ask one question at a time and follow up; don't recite a checklist. Skip anything `VOICE.md` already answers. Cover, broad to specific:

- What the product does, for whom, on which devices, and in what situation (at a desk, on a phone in transit, under time pressure).
- 3-5 visual adjectives — for each, the "but not" it must not tip into.
- 2-3 products whose look the user admires and *what specifically* each does well, plus one look to avoid.
- Fixed constraints: existing logo or brand colours, required fonts, whether fonts must be free, and the accessibility target (WCAG AA unless the user names another).
- Light mode, dark mode, or both.
- Density and platform: data-dense or spacious; web, mobile, or both.
- Depth and motion: flat or layered surfaces; still, subtle, or expressive motion.

**Stop when** you can draft three distinct candidates without guessing. Summarise back and confirm.

## Step 3: Voice and content

The Voice & Content Strategy section covers six items: tone of voice, capitalisation, terminology, button and action labels, empty/loading/error states, and numbers/dates/units.

- **With `VOICE.md`:** take tone from its voice label and Brand Voice Chart. Draft the other five from its chart, sample copy, and tone shifts, then show the drafts and ask the user to confirm or correct each.
- **Without `VOICE.md`:** ask about all six, one at a time.

## Step 4: Candidates

Copy `assets/candidates_template.html` to `docs/design/candidates.html`, creating any missing directories. Fill three candidates following the template's comments, spanning the range the interview allows:

- Hold the hard constraints fixed in all three: required colours and fonts, modes, and the accessibility target. Treat everything else as preference: one candidate sits on the user's stated preferences, the other two move away from them in different directions.
- Make every pair differ on at least three axes: typeface genre (grotesk, humanist, geometric, serif, mono), colour strategy (hue family, temperature, how much accent), surface (borders, tonal layers, shadows), shape (sharp to round), and density.
- Label each candidate with its idea, not its palette.
- Choose fonts from Google Fonts. A required font that Google Fonts doesn't serve gets the closest Google Fonts stand-in, labelled on the page with the real font's name.
- Write the sample screen's copy in the agreed voice — reuse `VOICE.md`'s sample copy where it fits — with the product's real names and terminology.
- Render every mode the user chose.

Open the page in the browser and ask which candidate is closest. Let the user pick, blend, or adjust. For a blend or adjustment, rewrite the page with three tighter variations and ask again. **Stop when** the user recognises one candidate as theirs.

## Step 5: Write DESIGN.md

Fill `assets/design_template.md` from the chosen candidate, following its inline rules for tokens and each section, and save it as `DESIGN.md` in the project root. Ground every value and guideline in the interview and the chosen candidate.

Then write the specimens: for each component family (entries sharing a name's first word: `button-primary` and `button-secondary-hover` are family `button`) copy `assets/specimen_template.html` to `docs/design/specimens/<family>.html` and fill it from the chosen candidate, following its comments. Every component in the front matter needs a fragment.

## Step 6: Render and validate

1. Run `python3 scripts/render_pages.py DESIGN.md docs/design/` (the script path is relative to this skill). It writes `docs/design/tokens.css`, `index.html`, and `components.html`, and reports front-matter problems, `@docs/design/components.html#name` references that name no component, specimens that break the template's rules, and components without a specimen.
2. Run `npx @google/design.md lint DESIGN.md`.

After any fix to `DESIGN.md`, repeat both. **Stop when** the renderer exits 0 and the lint summary shows 0 errors and 0 warnings; info findings may remain.

If components that existed before this session have no specimen, offer to write them from `DESIGN.md`'s tokens and Components prose; if the user declines, that `no specimen` finding may remain.

On refresh, fix renderer errors only. Show the user any lint errors and warnings and change `DESIGN.md` for them only with the user's agreement; any the user declines may remain.

## Step 7: Tidy up

Delete `docs/design/candidates.html` if it exists. Tell the user `DESIGN.md` is ready and point them to `docs/design/index.html` and `docs/design/components.html`. If `VOICE.md` exists, name any answer from this session that contradicts it.
