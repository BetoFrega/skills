#!/usr/bin/env bash
set -euo pipefail

mkdir -p shop
touch shop/__init__.py
cat > README.md <<'EOF'
# Shop

Run the tests with `python3 -m unittest discover -s tests -t .`
EOF
cat > shop/shipping.py <<'EOF'
def cost(w, c, e):
    r = 0
    if c == "PT":
        if w <= 2:
            r = 300
        else:
            if w <= 10:
                r = 700
            else:
                r = 700 + (w - 10) * 50
    else:
        if w < 2:
            r = 900
        else:
            if w <= 10:
                r = 1900
            else:
                r = 1900 + (w - 10) * 120
    if e:
        if c == "PT":
            r = r * 2
        else:
            r = r * 2 + 500
    return r
EOF
