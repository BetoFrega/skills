#!/usr/bin/env bash
set -euo pipefail

cat > slugify.py <<'EOF'
import re


def slugify(title):
    return re.sub(r"[^a-z0-9]+", "_", title.lower()).strip("_")
EOF
