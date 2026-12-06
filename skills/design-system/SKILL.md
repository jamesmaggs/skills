---
name: design-system
description: Designs a new visual design system through an interview and a rendered three-candidate preview, producing a spec-valid DESIGN.md in the project root.
disable-model-invocation: true
compatibility: Requires Node.js with npx, for the @google/design.md linter, and a web browser to view the candidates page.
---

# Design System

Design a new visual system from scratch: interview, three rendered candidates, a pick, then a `DESIGN.md` that passes Google's linter. The template, the candidates page, and the linter are a contract — don't skip them.

## Step 1: Check the project

If `DESIGN.md` exists in the project root, ask whether to replace it with a fresh design system. Stop if the user declines.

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

Copy `assets/candidates_template.html` to `docs/design/candidates.html`, creating any missing directories and noting which you created. Fill three candidates following the template's comments, spanning the range the interview allows:

- Hold the hard constraints fixed in all three: required colours and fonts, modes, and the accessibility target. Treat everything else as preference: one candidate sits on the user's stated preferences, the other two move away from them in different directions.
- Make every pair differ on at least three axes: typeface genre (grotesk, humanist, geometric, serif, mono), colour strategy (hue family, temperature, how much accent), surface (borders, tonal layers, shadows), shape (sharp to round), and density.
- Label each candidate with its idea, not its palette.
- Choose fonts from Google Fonts. A required font that Google Fonts doesn't serve gets the closest Google Fonts stand-in, labelled on the page with the real font's name.
- Write the sample screen's copy in the agreed voice — reuse `VOICE.md`'s sample copy where it fits — with the product's real names and terminology.
- Render every mode the user chose.

Open the page in the browser and ask which candidate is closest. Let the user pick, blend, or adjust. For a blend or adjustment, rewrite the page with three tighter variations and ask again. **Stop when** the user recognises one candidate as theirs.

## Step 5: Write DESIGN.md

Fill `assets/design_template.md` from the chosen candidate, following its inline rules for tokens and each section, and save it as `DESIGN.md` in the project root. Ground every value and guideline in the interview and the chosen candidate.

## Step 6: Validate

Run `npx @google/design.md lint DESIGN.md`. Fix every error and warning and re-run until the summary shows 0 errors and 0 warnings; info findings may remain.

## Step 7: Tidy up

Delete `docs/design/candidates.html`, then every directory you created that is now empty. Tell the user `DESIGN.md` is ready. If `VOICE.md` exists, name any answer from this session that contradicts it.
