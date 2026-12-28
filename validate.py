"""Check that the database, CSV files, README and workbook agree with each other.

    python3 validate.py

Needs only the Python standard library. If openpyxl is installed and the workbook has been
opened and saved in Excel (so it holds calculated values), the individual ticket prices are
also compared with the workbook. Exit code is 0 when every check passes, 1 otherwise.
"""
import csv
import os
import re
import sqlite3
import sys

from classify_attractions import assign_tier
from config import BASE_DIR, DB_FILE, TIERS
from final_pricing import LAND_CSV, TIER_CSV, modern_price

README = os.path.join(BASE_DIR, 'README.md')
WORKBOOK = os.path.join(BASE_DIR, 'Disneyland_Attraction_Pricing_Model.xlsx')

results = []


def check(name, ok, detail=''):
    results.append(ok)
    print(('PASS  ' if ok else 'FAIL  ') + name + ((' (' + detail + ')') if detail and not ok else ''))


def read_csv(path):
    with open(path, newline='') as f:
        return list(csv.DictReader(f))


connection = sqlite3.connect(DB_FILE)
cursor = connection.cursor()
attractions = cursor.execute('SELECT name, land, wait_time, tier FROM attractions').fetchall()
tickets = cursor.execute('SELECT tier, year, price_cents FROM historical_tickets').fetchall()
connection.close()

# 1. database
check('Database has 43 attractions', len(attractions) == 43, str(len(attractions)))
check('Every tier in the database matches the wait-time rule',
      all(tier == assign_tier(wait) for _, _, wait, tier in attractions))
check('Database has one historical price for each tier A to E',
      sorted(t for t, _, _ in tickets) == TIERS)
prices = {tier: modern_price(cents, year) for tier, year, cents in tickets}
counts = {t: sum(1 for a in attractions if a[3] == t) for t in TIERS}

# 2. CSV files
by_land, by_tier = read_csv(LAND_CSV), read_csv(TIER_CSV)
check('Both CSV files list the same 43 attractions',
      len(by_land) == len(by_tier) == 43 and {r['name'] for r in by_land} == {r['name'] for r in by_tier}
      == {a[0] for a in attractions})
check('CSV tiers match the database',
      all(r['tier'] == next(a[3] for a in attractions if a[0] == r['name']) for r in by_land + by_tier))
check('CSV prices equal the CPI-adjusted historic price for the tier',
      all(abs(float(r['price']) - prices[r['tier']]) < 1e-9 for r in by_land + by_tier))

# 3. README
with open(README, encoding='utf-8') as f:
    readme = f.read()
m = re.search(r'(\d+) A, (\d+) B, (\d+) C, (\d+) D and (\d+) E attractions', readme)
check('README tier counts match the database',
      bool(m) and [int(x) for x in m.groups()] == [counts[t] for t in TIERS], str(counts))
rows = {}
for tier in TIERS:
    row = re.search(r'^\| %s \| \$[\d.]+ \(\d{4}\) \| \$([\d.]+) \|' % tier, readme, re.M)
    rows[tier] = float(row.group(1)) if row else None
check('README Low-Season ticket prices match the Python output',
      all(rows[t] is not None and abs(rows[t] - prices[t]) < 1e-9 for t in TIERS), str(rows))

# 4. workbook (optional)
try:
    import openpyxl
    sheet = openpyxl.load_workbook(WORKBOOK, data_only=True)['Bundles + Pricing']
    # find the price table by its header ("Tier") so the check survives layout changes
    header = next((r for r in range(1, sheet.max_row + 1)
                   if str(sheet.cell(r, 1).value or '').strip().lower() == 'tier'), None)
    book = [sheet.cell(header + i, 2).value for i in range(1, 6)] if header else [None] * 5
    if any(v is None for v in book):
        print('SKIP  Workbook prices (open the workbook in Excel and save once so it holds calculated values)')
    else:
        check('Workbook individual ticket prices match the Python output',
              all(abs(v - prices[t]) < 1e-9 for v, t in zip(book, TIERS)), str(book))
    checks = openpyxl.load_workbook(WORKBOOK, data_only=True)
    if 'Checks' in checks.sheetnames:
        overall = [c.value for row in checks['Checks'].iter_rows() for c in row
                   if isinstance(c.value, str) and (c.value == 'ALL PASS' or c.value.endswith(' FAIL'))]
        if overall:
            check('Workbook Checks tab reads ALL PASS', overall[-1] == 'ALL PASS', overall[-1])
        else:
            print('SKIP  Workbook Checks tab (no calculated values yet)')
except ImportError:
    print('SKIP  Workbook comparison (install openpyxl to enable: pip install openpyxl)')
except Exception as error:  # a missing workbook should not hide the other results
    print('SKIP  Workbook comparison (%s)' % error)

print()
print('%d of %d checks passed' % (sum(results), len(results)))
sys.exit(0 if all(results) else 1)
