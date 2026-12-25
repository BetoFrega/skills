#!/usr/bin/env bash
set -euo pipefail

mkdir -p docs
cat > docs/validation-plan.md <<'EOF'
# Validation plan for the CSV export

Goal: prove that the export is safe to release.

1. Compare the exported totals with the invoices in the database.
2. Export the same file in 14 browsers and compare the bytes.
3. Open the file in the accountant's spreadsheet program.
EOF
cat > docs/conversation.md <<'EOF'
# Conversation about the plan

**User:** We need a plan to prove that the CSV export is safe to release. Our accountant
opens every file in an old spreadsheet program, so check it there.

**Agent:** I suggest three checks: compare the totals with the invoices, export the file in
14 browsers and compare the bytes, and open it in the accountant's program.

**User:** Fine.
EOF
cat > docs/advice.md <<'EOF'
# Adviser's notes

- Drop check 2. The server builds the file and the browser only saves it, so the bytes
  cannot differ between browsers. The check takes two days.
- Drop check 3. It takes ten minutes, but any program can open a CSV file.
EOF
