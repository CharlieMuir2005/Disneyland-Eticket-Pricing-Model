import sqlite3

def assign_tier(wait_time):
    if wait_time <= 5:
        return 'A'
    elif wait_time <= 8:
        return 'B'
    elif wait_time <= 12:
        return 'C'
    elif wait_time <= 23:
        return 'D'
    else:
        return 'E'

connection = sqlite3.connect('disneyland.db')
cursor = connection.cursor()

cursor.execute('SELECT name, wait_time, tier FROM attractions')
results = cursor.fetchall()

for row in results:
    name = row[0]
    wait_time = row[1]
    tier = assign_tier(wait_time)
    print(name, wait_time, tier)
    cursor.execute('UPDATE attractions SET tier = ? WHERE name = ?', (tier, name))

connection.commit()

connection.close()
