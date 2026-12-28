import sqlite3

from config import DB_FILE, CPI_AUG_2026, CPI_BY_YEAR


def main():
    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    cursor.execute('SELECT tier, year, price_cents FROM historical_tickets')
    results = cursor.fetchall()

    for tier, year, price_cents in results:
        old_cpi = CPI_BY_YEAR[year]
        modern_price_cents = price_cents * (CPI_AUG_2026 / old_cpi)
        modern_price_dollars = modern_price_cents / 100
        print(tier, year, price_cents, round(modern_price_dollars, 2))

    connection.close()


if __name__ == '__main__':
    main()
