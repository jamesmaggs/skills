#!/usr/bin/env bash
# Fixture: Plotline, a community allotment booking app with no VOICE.md and no DESIGN.md.
set -euo pipefail

# Guard: only ever run in a throwaway directory. If we are inside a git work
# tree, this fixture would write files into the real repo — refuse.
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "Refusing to run inside a git repository — run this fixture in an empty temp directory." >&2
  exit 1
fi
cat > README.md <<'MD'
# Plotline

Book shared tools, water slots, and work-party sessions at your community allotment.
Plot holders use it on their phones, often outdoors.

Concepts: **Plot**, **Booking**, **Tool**, **Work party**, **Site**.
MD
echo "Fixture ready: Plotline, no VOICE.md, no DESIGN.md."
