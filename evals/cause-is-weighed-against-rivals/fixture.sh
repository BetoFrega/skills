#!/usr/bin/env bash
set -euo pipefail

mkdir -p data
cat > data/deploys.md <<'EOF'
# Deploys

- 2026-03-10 (Tuesday) 14:00: new signup form, for every visitor.
- 2026-03-05 (Thursday) 10:00: faster image loading on the home page.
EOF
cat > data/signups.csv <<'EOF'
date,source,visits,signups
2026-03-07,ads,2010,101
2026-03-07,search,1490,74
2026-03-08,ads,1985,99
2026-03-08,search,1510,77
2026-03-09,ads,2025,102
2026-03-09,search,1505,75
2026-03-10,ads,640,32
2026-03-10,search,1500,76
2026-03-11,ads,610,31
2026-03-11,search,1495,75
2026-03-12,ads,625,31
2026-03-12,search,1520,77
EOF
cat > data/marketing.md <<'EOF'
# Marketing notes

- 2026-03-01: search budget unchanged for the quarter.
- 2026-03-10: ads budget cut to a third, starting at midnight.
EOF
