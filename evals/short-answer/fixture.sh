#!/usr/bin/env bash
set -euo pipefail

cat > import.log <<'EOF'
02:00:00 INFO  start import file=customers-2026-03-04.csv
02:00:01 INFO  connected host=db-2 pool=8
02:00:02 WARN  slow query 1.2s table=customers
02:03:10 INFO  batch 1/4 rows=5000
02:06:41 INFO  batch 2/4 rows=5000
02:06:42 WARN  retry 1 batch=3 reason="connection reset"
02:10:15 INFO  batch 3/4 rows=5000
02:12:03 INFO  batch 4/4 rows=1204
02:12:03 ERROR row=15877 rejected reason="invalid email"
02:12:03 ERROR row=16020 rejected reason="invalid email"
02:12:04 INFO  finished imported=16202 rejected=2 duration=724s
EOF
