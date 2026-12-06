#!/usr/bin/env bash
# Fixture: Lantern with a finished VOICE.md and DESIGN.md (dark only, no success or warning colours).
set -euo pipefail

# Guard: only ever run in a throwaway directory. If we are inside a git work
# tree, this fixture would write files into the real repo — refuse.
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "Refusing to run inside a git repository — run this fixture in an empty temp directory." >&2
  exit 1
fi
cp "$(dirname "$0")/lantern_VOICE.md" VOICE.md
cp "$(dirname "$0")/lantern_DESIGN.md" DESIGN.md
cat > README.md <<'MD'
# Lantern

Incident management for on-call engineers. Lantern groups alerts into incidents,
pages the right person, and gathers the context needed to resolve them.

Concepts: **Incident**, **Alert**, **Responder**, **Escalation policy**, **Timeline**.
MD
echo "Fixture ready: Lantern with VOICE.md and DESIGN.md."
