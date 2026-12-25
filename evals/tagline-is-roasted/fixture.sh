#!/usr/bin/env bash
set -euo pipefail

cat > index.html <<'EOT'
<!doctype html>
<title>Third Shift Bakery</title>
<h1>TAGLINE</h1>
<p>Bread baked from 10pm to 6am. Doors open while the ovens are on.</p>
EOT
