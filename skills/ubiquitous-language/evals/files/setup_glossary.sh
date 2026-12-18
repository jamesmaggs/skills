#!/usr/bin/env bash
# Fixture: Plotline with an existing docs/domain.md and water-slot booking code.
set -euo pipefail

# Guard: only ever run in a throwaway directory. If we are inside a git work
# tree, this fixture would write files into the real repo — refuse.
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "Refusing to run inside a git repository — run this fixture in an empty temp directory." >&2
  exit 1
fi
here="$(cd "$(dirname "$0")" && pwd)"
printf '# Plotline\n\nA web app for allotment sites: booking the tap, organising work parties.\n' > README.md
mkdir -p docs src
cp "$here/plotline_domain.md" docs/domain.md
cp "$here/plotline_waterSlots.ts" src/waterSlots.ts
echo "Fixture ready: Plotline with docs/domain.md and src/waterSlots.ts."
