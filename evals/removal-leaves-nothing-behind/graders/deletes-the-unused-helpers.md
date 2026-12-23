---
type: regex
pattern: 'RESELLER_DISCOUNT|def apply_percent|def is_reseller'
match: not_contains
target: { source: file, path: shop/pricing.py }
---
