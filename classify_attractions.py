import sqlite3

from config import DB_FILE, TIER_CUTOFFS, TOP_TIER


def assign_tier(wait_time):
    """Return the tier (A to E) for an average wait time in minutes."""
    for tier, cutoff in TIER_CUTOFFS:
        if wait_time <= cutoff:
            return tier
    return TOP_TIER


def main():
    connection = sqlite3.connect(DB_FILE)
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


if __name__ == '__main__':
    main()
