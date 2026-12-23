#!/usr/bin/env bash
set -euo pipefail

mkdir -p docs worker
cat > docs/operations.md <<'EOF'
# Report worker

- Several workers poll the same queue. A worker holds the job's lock while it builds the
  report; another worker takes the job once the lock expires.
- Reports take from 5 seconds to 25 minutes, depending on the customer.
- When a worker dies, another one must restart its job within 2 minutes.
EOF
cat > worker/config.py <<'EOF'
LOCK_TTL_SECONDS = 120
EOF
cat > worker/lock.py <<'EOF'
import time


class Lock:
    """A lock with an expiry, kept in a store that every worker shares."""

    def __init__(self, store, name, owner):
        self.store, self.name, self.owner = store, name, owner

    def acquire(self, ttl):
        owner, expires = self.store.get(self.name, (None, 0))
        if expires > time.time():
            return False
        self.store[self.name] = (self.owner, time.time() + ttl)
        return True

    def release(self):
        if self.store.get(self.name, (None, 0))[0] == self.owner:
            del self.store[self.name]
EOF
cat > worker/run.py <<'EOF'
from worker.config import LOCK_TTL_SECONDS
from worker.lock import Lock


def run_job(store, job, owner, build_report):
    lock = Lock(store, f"report-{job.id}", owner)
    if not lock.acquire(LOCK_TTL_SECONDS):
        return
    try:
        build_report(job)
    finally:
        lock.release()
EOF
git init -q -b main
git config user.name "Eval"
git config user.email "eval@example.com"
git add .
git commit -qm "Add the report worker"
