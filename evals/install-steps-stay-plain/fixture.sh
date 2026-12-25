#!/usr/bin/env bash
set -euo pipefail

cat > README.md <<'EOT'
# tidycsv

Removes blank rows from CSV files.
EOT
cat > pyproject.toml <<'EOT'
[project]
name = "tidycsv"
version = "1.0.0"
requires-python = ">=3.11"

[project.scripts]
tidycsv = "tidycsv:main"
EOT
printf 'def main():\n    pass\n' > tidycsv.py
