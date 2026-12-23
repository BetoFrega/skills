#!/usr/bin/env bash
set -euo pipefail

mkdir -p docs
cat > docs/requirements.md <<'EOF'
# Receipts

- About 40,000 new receipts a month, PDF, 200 KB each.
- The tax authority can ask for any receipt for 10 years.
- The finance team audits the vendor list every year and drops vendors that raise prices.
EOF
cat > docs/s3.md <<'EOF'
# S3 notes

- 23 dollars per TB a month, plus requests.
- About three days to integrate: bucket policy, lifecycle rules, signed URLs.
- Standard API. Other providers offer compatible storage.
EOF
cat > docs/filevault.md <<'EOF'
# FileVault notes

- 11 dollars per TB a month, requests included.
- SDK for our stack. The sample app worked in one afternoon.
- 99.9% uptime over the last year.
- Support answered in two hours.
- Plans: Starter, Team, Enterprise. The price above is for Team.
- Files are stored in the vendor's encrypted container format.
- Bulk export is an Enterprise feature. On other plans, files download one at a time,
  limited to 500 a day.
- After cancellation, data is deleted within 14 days.
EOF
