#!/usr/bin/env bash
# Fixture: Ledgerly, a project with a complete, contrast-safe design-token file
# that settles colours, type, spacing, and radii.
set -euo pipefail

# Guard: only ever run in a throwaway directory. If we are inside a git work
# tree, this fixture would write files into the real repo — refuse.
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "Refusing to run inside a git repository — run this fixture in an empty temp directory." >&2
  exit 1
fi
mkdir -p tokens
cat > README.md <<'MD'
# Ledgerly

Bookkeeping for sole traders: log income and expenses, then export a tax summary.
Desktop web app.
MD
cat > tokens/design-tokens.json <<'JSON'
{
  "color": {
    "primary": "#4338CA", "on-primary": "#FFFFFF",
    "secondary": "#0E7490", "on-secondary": "#FFFFFF",
    "neutral": "#F3F4F6", "surface": "#FFFFFF", "on-surface": "#111827",
    "muted": "#4B5563", "border": "#D1D5DB", "border-strong": "#6B7280",
    "error": "#B91C1C"
  },
  "font": { "family": "IBM Plex Sans", "mono": "IBM Plex Mono" },
  "size": { "body": "15px", "label": "14px", "headline": "28px" },
  "space": { "xs": "4px", "sm": "8px", "md": "16px", "lg": "24px", "xl": "32px" },
  "radius": { "sm": "2px", "md": "4px", "lg": "8px" }
}
JSON
echo "Fixture ready: Ledgerly, complete token file."
