---
version: alpha
name: Lantern
description: Incident management for on-call engineers; a dark, dense, hairline-ruled console lit by a single warm amber accent.
colors:
  primary: "#F2A93B"
  on-primary: "#16120A"
  primary-hover: "#F5BC63"
  secondary: "#262A30"
  on-secondary: "#E6E8EB"
  secondary-hover: "#30353C"
  surface: "#111315"
  surface-raised: "#181B1F"
  on-surface: "#E6E8EB"
  muted: "#9BA1A9"
  border: "#2A2F35"
  border-strong: "#6B737D"
  error: "#F2706A"
typography:
  headline-lg:
    fontFamily: Inter Tight
    fontSize: 22px
    fontWeight: 600
    lineHeight: 1.2
    letterSpacing: -0.01em
  title-md:
    fontFamily: Inter Tight
    fontSize: 15px
    fontWeight: 600
    lineHeight: 1.3
    letterSpacing: -0.005em
  body-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.45
  label-md:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: 600
    lineHeight: 1.3
  mono-md:
    fontFamily: JetBrains Mono
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.4
rounded:
  none: 0px
  sm: 4px
  md: 6px
  lg: 8px
  full: 9999px
spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 24px
components:
  page:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    typography: "{typography.body-md}"
  page-title:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    typography: "{typography.headline-lg}"
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label-md}"
    rounded: "{rounded.sm}"
    padding: "6px 12px"
    height: 32px
  button-primary-hover:
    backgroundColor: "{colors.primary-hover}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label-md}"
    rounded: "{rounded.sm}"
    padding: "6px 12px"
    height: 32px
  button-primary-disabled:
    backgroundColor: "{colors.secondary}"
    textColor: "{colors.muted}"
    typography: "{typography.label-md}"
    rounded: "{rounded.sm}"
    padding: "6px 12px"
    height: 32px
  button-secondary:
    backgroundColor: "{colors.secondary}"
    textColor: "{colors.on-secondary}"
    typography: "{typography.label-md}"
    rounded: "{rounded.sm}"
    padding: "6px 12px"
    height: 32px
  button-secondary-hover:
    backgroundColor: "{colors.secondary-hover}"
    textColor: "{colors.on-secondary}"
    typography: "{typography.label-md}"
    rounded: "{rounded.sm}"
    padding: "6px 12px"
    height: 32px
  input:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: "6px 10px"
    height: 32px
  input-error:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: "6px 10px"
    height: 32px
  error-message:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.error}"
    typography: "{typography.label-md}"
  card:
    backgroundColor: "{colors.surface-raised}"
    textColor: "{colors.on-surface}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 12px
  card-title:
    backgroundColor: "{colors.surface-raised}"
    textColor: "{colors.on-surface}"
    typography: "{typography.title-md}"
  timestamp:
    backgroundColor: "{colors.surface-raised}"
    textColor: "{colors.muted}"
    typography: "{typography.mono-md}"
  divider:
    backgroundColor: "{colors.border}"
    height: 1px
  input-outline:
    backgroundColor: "{colors.border-strong}"
    height: 1px
---

# Lantern

## Overview

Lantern is a desktop web app that groups alerts into incidents, pages the right responder, and gathers the context to resolve them. Its users are on-call engineers working an incident at 3am, so the interface is composed but not cold, precise but not cramped, and quiet but not dull: a dark, data-dense console of flat surfaces ruled by hairline borders, with one warm amber accent like a lantern in the dark. It takes its crisp monochrome restraint and tight type from Linear and its dense, bordered panels from Grafana. Avoid playful SaaS gradients and illustrations.

## Colors

Lantern is dark mode only.

- **Lantern Amber** (`primary`, #F2A93B): the single accent. Primary buttons, the focus ring, the selected row marker, and the active navigation item. Never more than one amber action per view.
- **Wick Black** (`on-primary`, #16120A): text and icons on Lantern Amber.
- **Bright Amber** (`primary-hover`, #F5BC63): primary button hover.
- **Graphite** (`secondary`, #262A30): secondary buttons and the disabled primary button.
- **Pale Steel** (`on-secondary`, #E6E8EB): text on Graphite.
- **Lit Graphite** (`secondary-hover`, #30353C): secondary button hover.
- **Night** (`surface`, #111315): the page background and input fields.
- **Panel** (`surface-raised`, #181B1F): cards, panels, and table headers that sit on Night.
- **Pale Steel** (`on-surface`, #E6E8EB): primary text on Night and Panel.
- **Ash** (`muted`, #9BA1A9): secondary text, timestamps, IDs, and disabled labels.
- **Hairline** (`border`, #2A2F35): borders between panels, table rows, and dividers.
- **Steel Edge** (`border-strong`, #6B737D): input and control outlines; 3.6:1 or better against Night and Panel.
- **Ember Red** (`error`, #F2706A): error messages and the outline of an invalid input. Reserved for errors; incident severity is never shown by colour alone.

## Typography

All three typefaces are free on Google Fonts under the SIL Open Font License. Fallback stacks: Inter Tight and Inter fall back to `system-ui, -apple-system, "Segoe UI", sans-serif`; JetBrains Mono to `ui-monospace, "SF Mono", Menlo, monospace`. Enable Inter's tabular figures (`font-variant-numeric: tabular-nums`) in tables and counters.

- `headline-lg` — Inter Tight, 22px, 600, line height 1.2, tracking -0.01em: page titles and the incident title.
- `title-md` — Inter Tight, 15px, 600, line height 1.3, tracking -0.005em: card, panel, and section titles.
- `body-md` — Inter, 14px, 400, line height 1.45: body text, table cells, and input values.
- `label-md` — Inter, 13px, 600, line height 1.3: buttons, field labels, column headers, and error messages.
- `mono-md` — JetBrains Mono, 13px, 400, line height 1.4: incident IDs, timestamps, alert counts, service names, and log excerpts.

## Layout

Data-dense desktop web, designed from 1280px wide and up. Use a 12-column fluid grid with 16px (`lg`) gutters and 24px (`xl`) page margins; at 1600px and above, panels may split into side-by-side columns rather than growing wider. Below 1024px, stack panels in a single column.

The spacing scale is based on 4px:

- `xs` (4px) and `sm` (8px): within components — icon to label, label to field, between rows of a dense table.
- `md` (12px): component padding — cards, panels, and table cells.
- `lg` (16px): between components inside a panel and between grid columns.
- `xl` (24px): between page sections and as page margins.

Table rows are 32px tall; controls are 32px tall.

## Elevation & Depth

Flat. Surfaces separate by a 1px Hairline (`border`) and a single tonal step from Night (`surface`) to Panel (`surface-raised`). No shadows on panels, cards, or tables. Menus, popovers, and dialogs sit on Panel with a 1px Steel Edge (`border-strong`) outline instead of a shadow; a dialog dims the page behind it with a 60% Night overlay.

## Shapes

- `none` (0px): table cells, dividers, and full-bleed panels.
- `sm` (4px): buttons, inputs, checkboxes, tags, and tooltips.
- `md` (6px): cards, panels, menus, and popovers.
- `lg` (8px): dialogs.
- `full` (9999px): avatars and status dots only.

A component nested inside another takes an equal or smaller radius than its container. Never mix pill buttons with the square-cornered set.

## Motion & Micro-interaction

Subtle. Motion confirms a change; it never decorates.

- **State change** (hover, press, toggle, focus): 120ms, `cubic-bezier(0.2, 0, 0, 1)`, colour and opacity only.
- **Surface enter** (menu, popover, dialog, toast): 160ms, `cubic-bezier(0.2, 0, 0, 1)`, fade plus a 4px slide.
- **Surface exit**: 120ms, `cubic-bezier(0.4, 0, 1, 1)`, fade only.
- New timeline entries and incoming alerts appear without animation; never flash, pulse, or shake.

Under `prefers-reduced-motion: reduce`, drop slides and keep fades at 0–80ms.

## Voice & Content Strategy

- **Tone of voice:** The Calm Colleague — composed, precise, and quietly reassuring. Lead with the state of things, name the service, time, and number, and say what Lantern has already done. No humour, no hype, no exclamation marks, no alarm words like "critical failure!", and never "don't worry" or "simply".
- **Capitalization:** Sentence case everywhere — headings, buttons, labels, menu items, and table headers. Capitalise Lantern and third-party product names; write service names exactly as the system does, e.g. api-gateway.
- **Terminology:** Use Incident, Alert, Responder, Escalation policy, and Timeline. Avoid ticket, issue, or event for an incident; notification for an alert; user, on-caller, or agent for a responder; rota or schedule for an escalation policy; and log or history for the timeline.
- **Button and action labels:** Verb plus object, in sentence case: "Acknowledge incident", "Page secondary", "Resolve incident", "Add responder". Never "OK", "Submit", or "Click here". A destructive action names what it removes: "Delete escalation policy".
- **Empty, loading, and error states:** Empty states state the fact and the next step: "No open incidents. Lantern will page you when an alert fires." Loading states name what is loading: "Loading timeline…". Errors say what failed, what Lantern has already done, and the next action, e.g. "Couldn't reach PagerDuty. We'll retry in 30 seconds — or page the secondary now." Never "Something went wrong".
- **Numbers, dates, and units:** Dates and times are 24-hour UTC in ISO form, e.g. 2026-12-06 03:12 UTC; times within today may drop the date, e.g. 03:12 UTC. Durations use numerals and short units: 2 min, 45 s, 1 h 20 min. Always use numerals for counts: 4 alerts, 3 responders.

## Components

- **Page** (`page`): Night (`surface`) background, Pale Steel (`on-surface`) text in `body-md`. `@docs/design/components.html#page`
- **Page title** (`page-title`): `headline-lg` in Pale Steel on Night, with the incident ID in `mono-md` Ash beside it. `@docs/design/components.html#page-title`
- **Primary button** (`button-primary`): Lantern Amber (`primary`) with Wick Black (`on-primary`) `label-md` text, `sm` radius, 6px × 12px padding, 32px tall. One per view. Focus shows a 2px Lantern Amber ring offset by 2px. `@docs/design/components.html#button-primary`
- **Primary button, hover** (`button-primary-hover`): Bright Amber (`primary-hover`). `@docs/design/components.html#button-primary-hover`
- **Primary button, disabled** (`button-primary-disabled`): Graphite (`secondary`) with Ash (`muted`) text; no hover. `@docs/design/components.html#button-primary-disabled`
- **Secondary button** (`button-secondary`): Graphite (`secondary`) with Pale Steel (`on-secondary`) text, same shape and size as the primary button. `@docs/design/components.html#button-secondary`
- **Secondary button, hover** (`button-secondary-hover`): Lit Graphite (`secondary-hover`). `@docs/design/components.html#button-secondary-hover`
- **Input** (`input`): Night (`surface`) field with a 1px Steel Edge (`border-strong`) outline, `sm` radius, 6px × 10px padding, 32px tall, `body-md` value text. The label sits above in `label-md`. Focus replaces the outline with a 2px Lantern Amber ring. `@docs/design/components.html#input`
- **Input, error** (`input-error`): as Input, with a 1px Ember Red (`error`) outline and an error message directly below. `@docs/design/components.html#input-error`
- **Error message** (`error-message`): Ember Red (`error`) `label-md` text on Night, preceded by an error icon so colour is not the only signal. `@docs/design/components.html#error-message`
- **Card** (`card`): Panel (`surface-raised`) with a 1px Hairline (`border`) border, `md` radius, 12px padding, no shadow. Holds an incident summary, a panel of graphs, or a group of alerts. `@docs/design/components.html#card`
- **Card title** (`card-title`): `title-md` in Pale Steel on Panel. `@docs/design/components.html#card-title`
- **Timestamp** (`timestamp`): `mono-md` in Ash (`muted`) for incident IDs, timestamps, and counts, e.g. INC-2047 · 2026-12-06 03:12 UTC · 4 alerts. `@docs/design/components.html#timestamp`
- **Divider** (`divider`): 1px Hairline (`border`) rule between table rows, panel sections, and timeline entries. `@docs/design/components.html#divider`
- **Input outline** (`input-outline`): the 1px Steel Edge (`border-strong`) line used for input, checkbox, select, and menu outlines. `@docs/design/components.html#input-outline`

## Do's and Don'ts

- Do keep Lantern Amber for the one primary action, focus, and selection in each view.
- Do separate surfaces with 1px Hairline borders and a single tonal step, never shadows.
- Do show IDs, timestamps, and counts in JetBrains Mono with tabular figures.
- Do write dates and times as 24-hour UTC in ISO form: 2026-12-06 03:12 UTC.
- Do pair every status colour with an icon or text label.
- Don't use gradients, illustrations, mascots, or decorative imagery.
- Don't animate incoming alerts or timeline entries, and never flash or pulse for attention.
- Don't use exclamation marks, "Something went wrong", "don't worry", or "simply".
- Don't add a light mode or tint surfaces away from the neutral greys.
