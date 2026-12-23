#!/usr/bin/env bash
set -euo pipefail

mkdir -p app
touch app/__init__.py
cat > app/customers.py <<'EOF'
import csv
import io

ROWS = """id,name,city
1,Ana,Lisbon
2,Bruno, Porto
"""


def load_customers():
    customers = {}
    for row in csv.DictReader(io.StringIO(ROWS)):
        customers[int(row["id"])] = {"name": row["name"], "city": row["city"]}
    return customers
EOF
cat > app/suppliers.py <<'EOF'
import csv
import io

ROWS = """id,name,city
1,Tea House, Braga
2,Cup Factory,Faro
"""


def load_suppliers():
    suppliers = {}
    for row in csv.DictReader(io.StringIO(ROWS)):
        suppliers[int(row["id"])] = {"name": row["name"], "city": row["city"]}
    return suppliers
EOF
cat > app/regions.py <<'EOF'
REGIONS = {"Lisbon": "South", "Porto": "North", "Braga": "North", "Faro": "South"}


def region_of(city):
    return REGIONS.get(city)
EOF
cat > app/__main__.py <<'EOF'
from app.customers import load_customers
from app.regions import region_of

for customer in load_customers().values():
    print(customer["name"] + ": " + customer["city"].strip() + ", " + region_of(customer["city"]))
EOF
