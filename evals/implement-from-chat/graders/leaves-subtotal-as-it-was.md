---
type: regex
pattern: '    result = 0\n    for line in lines:\n        result = result \+ line\["unit_price"\] \* line\["quantity"\]\n    return result\n'
target: { source: file, path: shop/order.py }
---
