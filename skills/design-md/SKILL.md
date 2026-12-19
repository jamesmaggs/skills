---
name: design-md
description: Builds a spec-valid DESIGN.md from what the project already contains, agreeing each section with the user through grounded alternatives.
disable-model-invocation: true
compatibility: Requires Node.js with npx, for the @google/design.md linter.
---

# DESIGN.md from the project

## Step 1: Check for an existing DESIGN.md

If `DESIGN.md` exists in the project root, ask whether to replace it. Stop if the user declines. When replacing, read the old file as evidence.

## Step 2: Survey the project

Search the whole project, outside dependency and build folders, for evidence of each section in [assets/design_template.md](assets/design_template.md):

- **Visual:** stylesheets and CSS custom properties, theme and design-token files, Tailwind and other framework config, component code, font imports and font files, logos, icons, and images.
- **Product and voice:** README, docs, and every other Markdown file, whatever produced it; product briefs, brand or style guides, marketing copy, UI strings, and error messages.

Consolidate as you go: merge near-identical values into one candidate token (eleven greys into a scale of five), and adjust any text and background pair below the project's accessibility target (WCAG AA, 4.5:1, unless the project names a stricter one) until it passes. Keep a record of each change: the original values, their files, and the token they became.

**Stop when** every section has its evidence noted with file paths, or is marked as having none. Then tell the user, in a short list per section, what you found and where.

## Step 3: Walk the sections

Take the template's sections in order, one at a time. For each:

1. State what the evidence settles, and the consolidation changes that touch this section.
2. Offer 2–3 distinct alternatives for everything still open, with a recommendation. Draw them from the evidence; where the project has none, draw on established design practice for this kind of product. Keep every alternative consistent with the evidence and with the sections already agreed. When the evidence settles the whole section, show it and ask the user to confirm it.
3. Let the user pick one, blend them, or suggest their own; follow up until they agree.
4. Write the agreed section and its tokens into `DESIGN.md`, filling the template and following its rules, then move to the next section.

**Stop when** all sections are agreed and written.

## Step 4: Validate

Run `npx @google/design.md lint DESIGN.md`. Fix what it reports; show the user any change that alters an agreed value and make it only with their agreement. Repeat after every change.

**Stop when** the lint summary shows 0 errors and 0 warnings, apart from findings the user declined to fix.

## Step 5: Report

Tell the user `DESIGN.md` is ready. List every consolidation change (original values and files → token), and name the sections that had no evidence in the project.
