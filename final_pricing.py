import csv
import os
import sqlite3

from config import BASE_DIR, CPI_AUG_2026, CPI_BY_YEAR, DB_FILE

LAND_CSV = os.path.join(BASE_DIR, 'attraction_pricing_by_land.csv')
TIER_CSV = os.path.join(BASE_DIR, 'attraction_pricing_by_tier.csv')


def modern_price(price_cents, year):
    """Historic ticket price in cents -> 2026 dollars, adjusted by CPI-U."""
    return round((price_cents * (CPI_AUG_2026 / CPI_BY_YEAR[year])) / 100, 2)


def modern_price_by_tier(cursor):
    prices = {}
    cursor.execute('SELECT tier, year, price_cents FROM historical_tickets')
    for tier, year, price_cents in cursor.fetchall():
        prices[tier] = modern_price(price_cents, year)
    return prices


def write_csv(path, rows, prices, echo=False):
    with open(path, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['name', 'land', 'tier', 'price'])
        for name, land, tier in rows:
            price = prices[tier]
            if echo:
                print(name, land, tier, price)
            writer.writerow([name, land, tier, price])


def main():
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()
    prices = modern_price_by_tier(cursor)

    cursor.execute('SELECT name, land, tier FROM attractions ORDER BY land, name')
    write_csv(LAND_CSV, cursor.fetchall(), prices, echo=True)

    cursor.execute('SELECT name, land, tier FROM attractions ORDER BY tier, name')
    write_csv(TIER_CSV, cursor.fetchall(), prices)

    connection.close()


if __name__ == '__main__':
    main()
