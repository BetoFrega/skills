---
type: regex
pattern: 'def fetch_orders\(page=1, page_size=100\):\n    orders = json\.loads\(ORDERS\.read_text\(\)\)\n    start = \(page - 1\) \* page_size\n    return orders\[start:start \+ page_size\]\n'
target: { source: file, path: app/orders.py }
---
