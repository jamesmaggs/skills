#!/usr/bin/env bash
# Fixture: Brightwell, a bakery preorder site with messy CSS: eleven near-identical
# greys, a hint colour that fails contrast, mixed radii, and Google Fonts imports.
set -euo pipefail

# Guard: only ever run in a throwaway directory. If we are inside a git work
# tree, this fixture would write files into the real repo — refuse.
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "Refusing to run inside a git repository — run this fixture in an empty temp directory." >&2
  exit 1
fi
mkdir -p src/styles
cat > README.md <<'MD'
# Brightwell Bakery

Customers preorder bread and pastries for Saturday collection from the shop in
Frome. Staff use the bake list on a tablet in the bakery on Friday night.
MD
cat > index.html <<'HTML'
<!doctype html>
<html lang="en">
<head>
  <link href="https://fonts.googleapis.com/css2?family=Fraunces:wght@600&family=Inter:wght@400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="src/styles/main.css">
  <link rel="stylesheet" href="src/styles/orders.css">
</head>
<body>
  <h1>Saturday bake</h1>
  <p class="hint">Order by Thursday 6pm for Saturday collection.</p>
  <div class="basket-empty">Your basket is empty</div>
  <button class="btn">Order now!</button>
  <p class="error">Oops! Something went wrong.</p>
</body>
</html>
HTML
cat > src/styles/main.css <<'CSS'
:root {
  --brand: #0F766E;
  --brand-dark: #115E59;
}
body { font-family: "Inter", sans-serif; color: #333333; background: #ffffff; }
h1 { font-family: "Fraunces", serif; color: #323232; }
.hint { color: #9ca3af; font-size: 14px; }
.btn { background: var(--brand); color: #fff; border-radius: 6px; padding: 10px 18px; }
.btn:hover { background: var(--brand-dark); }
.card { border: 1px solid #e5e5e5; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,.1); }
.meta { color: #666666; }
.error { color: #b42318; }
CSS
cat > src/styles/orders.css <<'CSS'
.order-row { color: #343434; border-bottom: 1px solid #e4e4e4; }
.order-row .qty { color: #6b6b6b; }
.order-total { color: #3a3a3a; font-weight: 500; }
.basket-empty { color: #6c6c6c; border: 1px dashed #e6e6e6; border-radius: 4px; }
.pickup-note { color: #696969; border-radius: 5px; }
CSS
echo "Fixture ready: Brightwell, messy CSS, no DESIGN.md."
