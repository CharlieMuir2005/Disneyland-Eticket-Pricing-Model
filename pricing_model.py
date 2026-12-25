import sqlite3

CPI_2026 = 334.98

connection = sqlite3.connect('disneyland.db')
cursor = connection.cursor()

cursor.execute('SELECT tier, year, price_cents FROM historical_tickets')
results = cursor.fetchall()

cpi_by_year = {
    1955: 26.8,
    1956: 27.2,
    1959: 29.1,
}

for row in results:
    tier = row[0]
    year = row[1]
    price_cents = row[2]

    old_cpi = cpi_by_year[year]
    modern_price_cents = price_cents * (CPI_2026 / old_cpi)
    modern_price_dollars = modern_price_cents / 100

    print(tier, year, price_cents, round(modern_price_dollars, 2))

connection.close()
