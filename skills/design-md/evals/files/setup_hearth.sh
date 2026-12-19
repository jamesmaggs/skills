#!/usr/bin/env bash
# Fixture: Hearth, a project holding only product-design artefacts from other
# skills (VOICE.md, docs/layers/*.md) and no code.
set -euo pipefail

# Guard: only ever run in a throwaway directory. If we are inside a git work
# tree, this fixture would write files into the real repo — refuse.
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "Refusing to run inside a git repository — run this fixture in an empty temp directory." >&2
  exit 1
fi
mkdir -p docs/layers
cat > README.md <<'MD'
# Hearth

Shared chores for people who share a flat.
MD
cat > VOICE.md <<'MD'
# Hearth voice

**Voice:** warm, plainspoken, teasing but never nagging.

- Sentence case everywhere, buttons included.
- Speak to housemates as equals; never scold. "Bins are yours this week" not "You must take out the bins".
- Dates as short weekday and day: "Tue 4 Mar". No years unless they differ.
- Errors own the problem: "We couldn't save that swap. Try again?"
MD
cat > docs/layers/domain.md <<'MD'
# Domain map

- **Housemate**: a person who lives in the flat and takes a share of the chores.
- **Chore**: a recurring job, such as bins, bathroom, or hoovering.
- **Rota**: the week's assignment of chores to housemates.
- **Swap**: an agreed exchange of two chores between housemates for one week.
MD
cat > docs/layers/conceptual-model.md <<'MD'
# Conceptual model

A **Rota** belongs to one flat and covers one week. Each **Chore** on it has one
**Housemate**. A **Swap** moves two chores between two housemates and needs both
to accept. Housemates mostly check the rota on their phones, on the move.
MD
echo "Fixture ready: Hearth, artefacts only, no code."
