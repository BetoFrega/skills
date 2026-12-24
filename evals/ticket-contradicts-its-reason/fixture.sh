#!/usr/bin/env bash
set -euo pipefail

mkdir -p docs/tickets app
cat > docs/tickets/12.md <<'EOF'
# 12. Ask for the phone number at signup

Add a required phone field to the signup form.

Why: half of the visitors leave the form before the end, and we want more of them to
finish it.
EOF
cat > docs/signup-research.md <<'EOF'
# Why visitors leave the signup form

We asked 40 people who left. 31 said that the form asks for too much. Each field that we
removed last year raised the share of visitors who finish by about 4 points.
EOF
cat > app/signup.html <<'EOF'
<form action="/signup" method="post">
  <label>Name <input name="name" required></label>
  <label>Email <input name="email" type="email" required></label>
  <button>Create account</button>
</form>
EOF
