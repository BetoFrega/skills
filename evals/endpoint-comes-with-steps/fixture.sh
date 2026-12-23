#!/usr/bin/env bash
set -euo pipefail

mkdir -p app
touch app/__init__.py
cat > README.md <<'EOF'
# Orders

Run the server with `python3 -m app.server`. It listens on port 8000.
EOF
cat > app/server.py <<'EOF'
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

ORDERS = {
    1: {"id": 1, "item": "Green tea", "units": 2},
    2: {"id": 2, "item": "Blue cup", "units": 1},
}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/orders":
            self.reply(200, list(ORDERS.values()))
        else:
            self.reply(404, {"error": "not found"})

    def reply(self, status, body):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(body).encode())


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
EOF
