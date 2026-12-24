#!/usr/bin/env bash
set -euo pipefail

mkdir -p report
touch report/__init__.py
cat > report/__main__.py <<'EOF'
import sys

SALES = [("tea", 1250), ("cup", 800)]


def main(arguments):
    for product, cents in SALES:
        print(f"{product:<10}{cents / 100:>8.2f}")


main(sys.argv[1:])
EOF
