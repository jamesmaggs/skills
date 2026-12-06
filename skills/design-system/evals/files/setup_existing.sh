#!/usr/bin/env bash
# Fixture: Kiln, a pottery-studio site with an existing DESIGN.md and a licensed brand font.
set -euo pipefail

# Guard: only ever run in a throwaway directory. If we are inside a git work
# tree, this fixture would write files into the real repo — refuse.
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "Refusing to run inside a git repository — run this fixture in an empty temp directory." >&2
  exit 1
fi
cat > README.md <<'MD'
# Kiln

Class bookings and studio memberships for Kiln, a pottery studio in Bristol.

Brand font: Söhne (Klim Type Foundry, licensed). Use it for all headings.
MD
cat > DESIGN.md <<'MD'
---
name: Kiln Draft
colors:
  primary: "#B4532A"
---

## Overview

An early draft from a generator. Warm terracotta accent.
MD
echo "Fixture ready: Kiln with an existing DESIGN.md and a licensed brand font."
