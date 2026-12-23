---
type: regex
pattern: 'RESELLER_DISCOUNT|def apply_percent|def is_reseller|def price_for'
match: not_contains
target: { source: file, path: shop/pricing.py }
---
