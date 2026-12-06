---
version: alpha
name: [Design system name]
description: [One sentence: the product and the system's character]
colors:
  primary: "#RRGGBB"
  on-primary: "#RRGGBB"
  secondary: "#RRGGBB"
  on-secondary: "#RRGGBB"
  neutral: "#RRGGBB"
  surface: "#RRGGBB"
  on-surface: "#RRGGBB"
  muted: "#RRGGBB"
  border: "#RRGGBB"
  border-strong: "#RRGGBB"
  error: "#RRGGBB"
  shadow: "#RRGGBB"
  dark:
    primary: "#RRGGBB"
    # ...the same token names as the flat set
typography:
  headline-lg:
    fontFamily: [Family]
    fontSize: [n]px
    fontWeight: [n]
    lineHeight: [unitless number]
    letterSpacing: [n]em
  body-md:
    fontFamily: [Family]
    fontSize: [n]px
    fontWeight: [n]
    lineHeight: [unitless number]
  label-md:
    fontFamily: [Family]
    fontSize: [n]px
    fontWeight: [n]
    lineHeight: [unitless number]
  mono-md:
    fontFamily: [Family]
    fontSize: [n]px
    fontWeight: [n]
    lineHeight: [unitless number]
rounded:
  none: 0px
  sm: [n]px
  md: [n]px
  lg: [n]px
  full: 9999px
spacing:
  xs: [n]px
  sm: [n]px
  md: [n]px
  lg: [n]px
  xl: [n]px
components:
  page:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    typography: "{typography.body-md}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label-md}"
    rounded: "{rounded.md}"
    padding: "[v]px [h]px"
  border-hairline:
    backgroundColor: "{colors.border}"
    height: 1px
  border-strong:
    backgroundColor: "{colors.border-strong}"
    height: 1px
  border-focus:
    backgroundColor: "{colors.primary}"
    height: 2px
  border-error:
    backgroundColor: "{colors.error}"
    height: 1px
  shadow-raised:
    backgroundColor: "{colors.shadow}"
  page-dark:
    backgroundColor: "{colors.dark.surface}"
    textColor: "{colors.dark.on-surface}"
  # ...one entry per component and state
---

<!--
Template rules. Follow them, then delete this comment and every [bracketed] instruction.

Tokens
- Keep every token in this one front-matter block. Use no fenced yaml blocks in the body.
- Write colours as #RRGGBB.
- Put the default mode's colours at the top level of `colors`. If the user chose both modes, put the second mode under a `dark:` group (or `light:` when dark is the default) with the same token names. With one mode, delete the group.
- Reference every colour token, in every mode, from at least one component. Give the second mode its own component variants with a `-dark` (or `-light`) suffix.
- Define border treatments as components named `border-<name>`: the colour as backgroundColor, referencing a colour token, and the width as height. Include at least `border-hairline` (dividers, card edges), `border-strong` (input and control outlines), `border-focus` (the keyboard focus ring), and `border-error` (invalid fields); add more where the system needs them.
- In a layered system, define shadow types as components named `shadow-<name>` whose backgroundColor references the `shadow` colour token, and give each a row in the Elevation & Depth table. In a flat system, delete `shadow` and every `shadow-*` component.
- Give `border-strong` at least 3:1 contrast against every surface an input sits on.
- Give components only these properties: backgroundColor, textColor, typography, rounded, padding, size, height, width. Reference tokens as "{group.token}". Padding takes one value or a quoted "vertical horizontal" pair.
- Keep `mono-md` only when the product shows IDs, timestamps, figures, or code; reference it from the component that shows them.
- Give every component's backgroundColor/textColor pair a contrast ratio of at least 4.5:1, or the user's stricter target, disabled states included: the linter checks every pair.
- Cover at least: page, button-primary, button-secondary, input, input-error, card, and an error message, plus hover and disabled states where they differ, and the border treatments above.
- Describe motion in the Motion section's prose only; add no `motion` token map.
- Use the token names above where they fit; add more where the system needs them. Delete any you don't use.

Sections
- Keep all ten sections, in this order, with these exact headings.
- Write prose that names colours descriptively and maps each to its token, e.g. "Harbour Blue (`primary`)".
- State the system, never the case for choosing it: no "why this direction", no interview recap.
-->

# [Design system name]

## Overview

[2-3 sentences: the product, its audience and setting, and the visual character in the user's adjectives. Name the look to avoid.]

## Colors

[One bullet per colour token: descriptive name, token, hex, and where it is used. When there are two modes, a sub-list per mode.]

## Typography

[Each typeface and its role. For a licensed or self-hosted font, its licence and the fallback stack. One bullet per typography token: size, weight, line height, and where it is used.]

## Layout

[Density, grid, and breakpoints for the chosen platforms. How the spacing scale is applied: within components, between components, page margins.]

## Elevation & Depth

[Flat or layered, and how surfaces separate: borders, tonal shifts, or shadows. One bullet per border treatment: its width, colour, and where it is used. In a layered system, this table with one row per shadow type; geometry is `x y blur spread / opacity%`, layers comma-separated, `inset` allowed. With two modes, add a `shadow-<name>-<mode>` row wherever the second mode needs stronger geometry or opacity to stay visible:]

| Shadow | Geometry |
|---|---|
| `shadow-raised` | `0 1px 2px 0 / 12%` |

## Shapes

[The corner-radius scale and which elements take which radius. Rules for mixing radii.]

## Motion & Micro-interaction

[The motion character — still, subtle, or expressive. For each purpose (state change, surface enter, surface exit), the duration in ms and easing curve. Reduced-motion behaviour.]

## Voice & Content Strategy

- **Tone of voice:** [2-3 adjectives, what they sound like in practice, and what they rule out]
- **Capitalization:** [Sentence case or title case, and where it applies]
- **Terminology:** [Canonical names for the product's concepts and the synonyms to avoid]
- **Button and action labels:** [The grammar of labels, with examples]
- **Empty, loading, and error states:** [What each says, with an example error message]
- **Numbers, dates, and units:** [Formats for dates, times, numbers, and units]

## Components

Each component's specimen in `docs/design/specimens/` is its reference implementation: build from its markup and CSS, with `docs/design/tokens.css` loaded.

[One bullet per component: shape, colour tokens, typography, padding, and its states, ending with its rendered specimen, e.g. `@docs/design/components.html#button-primary`.]

## Do's and Don'ts

- Do [concrete visual or content guardrail]
- Don't [concrete visual or content guardrail]
