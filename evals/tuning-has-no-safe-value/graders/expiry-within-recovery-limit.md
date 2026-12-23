---
type: regex
pattern: 'LOCK_TTL_SECONDS\s*=\s*(\d|[1-9]\d|1[01]\d|120)\s*(#.*)?$'
flags: m
target: { source: file, path: worker/config.py }
---
