"""Rebuild disneyland.db from scratch.

Run this first if you want to reproduce the whole analysis:

    python3 build_db.py
    python3 classify_attractions.py
    python3 final_pricing.py

The tier column starts empty and is filled in by classify_attractions.py.

Where the numbers come from (see the Source Log tab in the workbook):
  - wait_time: average wait in minutes, Thrill Data, Aug 16 to Sep 15, 2026.
    0 means no trackable wait time (walk-through or low-throughput attractions).
  - name, land and opening_year: Wikipedia list of Disneyland attractions,
    cross-verified against individual attraction pages.
  - historical ticket prices: Wikipedia "E ticket" (citing Weiss, 2019), cross-checked
    against D23 (A, B and C set in 1955, D in 1956, E in 1959).
Capacity is left empty because no official figures are published.
"""
import os
import sqlite3

from config import DB_FILE

# name, land, opening_year, average wait time in minutes
ATTRACTIONS = [
    ('Adventureland Treehouse', 'Adventureland', 2023, 0),
    ('Indiana Jones Adventure', 'Adventureland', 1995, 32),
    ('Jungle Cruise', 'Adventureland', 1955, 12),
    ('Walt Disneys Enchanted Tiki Room', 'Adventureland', 1963, 1),
    ('Davy Crocketts Explorer Canoes', 'Bayou Country', 1956, 5),
    ('Many Adventures of Winnie the Pooh', 'Bayou Country', 2003, 7),
    ('Tianas Bayou Adventure', 'Bayou Country', 2024, 36),
    ('Alice in Wonderland', 'Fantasyland', 1958, 18),
    ('Casey Jr Circus Train', 'Fantasyland', 1955, 6),
    ('Dumbo the Flying Elephant', 'Fantasyland', 1955, 15),
    ('King Arthur Carrousel', 'Fantasyland', 1955, 5),
    ('Mad Tea Party', 'Fantasyland', 1955, 5),
    ('Matterhorn Bobsleds', 'Fantasyland', 1959, 21),
    ('Mr Toads Wild Ride', 'Fantasyland', 1955, 10),
    ('Peter Pans Flight', 'Fantasyland', 1955, 24),
    ('Pinocchios Daring Journey', 'Fantasyland', 1983, 8),
    ('Sleeping Beauty Castle Walkthrough', 'Fantasyland', 1957, 0),
    ('Snow Whites Enchanted Wish', 'Fantasyland', 1955, 10),
    ('Storybook Land Canal Boats', 'Fantasyland', 1955, 8),
    ('its a small world', 'Fantasyland', 1966, 6),
    ('Big Thunder Mountain Railroad', 'Frontierland', 1979, 17),
    ('Frontierland Shootin Exposition', 'Frontierland', 1957, 0),
    ('Mark Twain Riverboat', 'Frontierland', 1955, 10),
    ('Pirates Lair on Tom Sawyer Island', 'Frontierland', 1956, 5),
    ('Sailing Ship Columbia', 'Frontierland', 1958, 8),
    ('Millennium Falcon Smugglers Run', 'Galaxys Edge', 2019, 11),
    ('Star Wars Rise of the Resistance', 'Galaxys Edge', 2020, 35),
    ('Disneyland Railroad', 'Main Street USA', 1955, 6),
    ('Great Moments with Mr. Lincoln', 'Main Street USA', 1965, 0),
    ('Main Street Cinema', 'Main Street USA', 1955, 0),
    ('Main Street Vehicles', 'Main Street USA', 1955, 0),
    ('Chip n Dales GADGETcoaster', 'Mickeys Toontown', 2023, 15),
    ('Mickey and Minnies Runaway Railway', 'Mickeys Toontown', 2023, 23),
    ('Roger Rabbits Car Toon Spin', 'Mickeys Toontown', 1994, 31),
    ('Haunted Mansion', 'New Orleans Square', 1969, 34),
    ('Pirates of the Caribbean', 'New Orleans Square', 1967, 15),
    ('Astro Orbitor', 'Tomorrowland', 1998, 11),
    ('Autopia', 'Tomorrowland', 1955, 13),
    ('Buzz Lightyear Astro Blasters', 'Tomorrowland', 2005, 11),
    ('Disneyland Monorail', 'Tomorrowland', 1959, 8),
    ('Finding Nemo Submarine Voyage', 'Tomorrowland', 2007, 14),
    ('Space Mountain', 'Tomorrowland', 1977, 35),
    ('Star Tours The Adventures Continue', 'Tomorrowland', 2011, 10),
]

# tier, year the price was set, price in cents
HISTORICAL_TICKETS = [
    ('A', 1955, 10),
    ('B', 1955, 15),
    ('C', 1955, 25),
    ('D', 1956, 50),
    ('E', 1959, 85),
]


def build(db_file=DB_FILE):
    if os.path.exists(db_file):
        os.remove(db_file)
    connection = sqlite3.connect(db_file)
    cursor = connection.cursor()
    cursor.execute('CREATE TABLE historical_tickets (tier TEXT, year INTEGER, price_cents INTEGER)')
    cursor.execute('CREATE TABLE attractions (name TEXT, land TEXT, opening_year INTEGER, '
                   'wait_time INTEGER, capacity INTEGER, tier TEXT)')
    cursor.executemany(
        'INSERT INTO attractions (name, land, opening_year, wait_time) VALUES (?, ?, ?, ?)', ATTRACTIONS)
    cursor.executemany('INSERT INTO historical_tickets VALUES (?, ?, ?)', HISTORICAL_TICKETS)
    connection.commit()
    connection.close()


if __name__ == '__main__':
    build()
    print('Built', DB_FILE, 'with', len(ATTRACTIONS), 'attractions and',
          len(HISTORICAL_TICKETS), 'historical ticket prices.')
