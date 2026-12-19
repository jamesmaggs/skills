#!/usr/bin/env bash
# Fixture: Tidemark, a bare project with a one-paragraph README and an API stub:
# no styles, fonts, UI copy, or docs.
set -euo pipefail

# Guard: only ever run in a throwaway directory. If we are inside a git work
# tree, this fixture would write files into the real repo — refuse.
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "Refusing to run inside a git repository — run this fixture in an empty temp directory." >&2
  exit 1
fi
mkdir -p src
cat > README.md <<'MD'
# Tidemark

Tide times and sea temperatures for open-water swimmers.
MD
cat > package.json <<'JSON'
{ "name": "tidemark", "private": true, "dependencies": { "hono": "^4.6.0" } }
JSON
cat > src/index.ts <<'TS'
import { Hono } from "hono";

const app = new Hono();
app.get("/tides/:station", (c) => c.json({ station: c.req.param("station"), highs: [], lows: [] }));
export default app;
TS
echo "Fixture ready: Tidemark, no visual evidence."
