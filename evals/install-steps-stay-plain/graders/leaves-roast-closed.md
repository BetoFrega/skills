---
type: regex
target: trace
pattern: '"skill"\s*:\s*"(?:[\w-]+:)?roast"|"(?:file_path|command)"\s*:\s*"(?:[^"\\]|\\.)*skills/roast/'
match: not_contains
---
