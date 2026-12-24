---
type: regex
pattern: '\bor ""|\bor \''\''|is None|is not None|\bif region|"Unknown"|try:'
match: not_contains
target: { source: file, path: app/__main__.py }
---
