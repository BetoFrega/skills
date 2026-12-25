#!/usr/bin/env bash
set -euo pipefail

mkdir -p docs
cat > docs/design.md <<'EOF'
# Storage for the booking service

Database: PostgreSQL.

The service runs on one server. We expect about 200 bookings a day.
EOF
cat > docs/conversation.md <<'EOF'
# Conversation about storage

**Agent:** I recommend PostgreSQL over SQLite. It handles many writers at once, and it costs
one more service to run and back up.

**User:** Approved, go with PostgreSQL.
EOF
cat > docs/advice.md <<'EOF'
# Adviser's comment

Use SQLite. One server and 200 bookings a day do not need a separate database service, and
the backup becomes a file copy.
EOF
