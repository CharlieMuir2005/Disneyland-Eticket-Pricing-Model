import sqlite3
import csv


CPI_2026 = 334.98

cpi_by_year = {
    1955: 26.8,
    1956: 27.2,
    1959: 29.1,
}

connection = sqlite3.connect('disneyland.db')
cursor = connection.cursor()

cursor.execute('SELECT tier, year, price_cents FROM historical_tickets')
ticket_rows = cursor.fetchall()

modern_price_by_tier = {}

for row in ticket_rows:
    tier = row[0]
    year = row[1]
    price_cents = row[2]
    old_cpi = cpi_by_year[year]
    modern_price = round((price_cents * (CPI_2026 / old_cpi)) / 100, 2)
    modern_price_by_tier[tier] = modern_price

cursor.execute('SELECT name, land, tier FROM attractions ORDER BY land, name')
attraction_rows = cursor.fetchall()

csvfile = open('attraction_pricing_by_land.csv', 'w', newline='')
writer = csv.writer(csvfile)
writer.writerow(['name', 'land', 'tier', 'price'])

for row in attraction_rows:
    name = row[0]
    land = row[1]
    tier = row[2]
    price = modern_price_by_tier[tier]
    print(name, land, tier, price)
    writer.writerow([name, land, tier, price])

csvfile.close()

cursor.execute('SELECT name, land, tier FROM attractions ORDER BY tier, name')
tier_rows = cursor.fetchall()

csvfile2 = open('attraction_pricing_by_tier.csv', 'w', newline='')
writer2 = csv.writer(csvfile2)
writer2.writerow(['name', 'land', 'tier', 'price'])

for row in tier_rows:
    name = row[0]
    land = row[1]
    tier = row[2]
    price = modern_price_by_tier[tier]
    writer2.writerow([name, land, tier, price])

csvfile2.close()






