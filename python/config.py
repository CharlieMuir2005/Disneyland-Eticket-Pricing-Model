"""Shared inputs for the Disneyland pricing scripts.

Change a value here and every script uses it.
"""
import os

# Folder that holds this file (the python folder), so the scripts work from any directory.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# The repo's main folder, which holds the README and the workbook.
REPO_DIR = os.path.dirname(BASE_DIR)
DB_FILE = os.path.join(BASE_DIR, 'disneyland.db')

# CPI-U used to move 1955 to 1959 ticket prices into 2026 dollars.
# Annual averages (BLS) for the original years, August 2026 from FRED series CPIAUCNS.
# See the Source Log tab in the workbook.
CPI_AUG_2026 = 334.98
CPI_BY_YEAR = {
    1955: 26.8,
    1956: 27.2,
    1959: 29.1,
}

# Wait-time cutoffs in minutes (average wait, Thrill Data, Aug 16 to Sep 15, 2026).
# An attraction gets the first tier whose cutoff it does not exceed; anything longer is E.
TIER_CUTOFFS = [('A', 5), ('B', 8), ('C', 12), ('D', 23)]
TOP_TIER = 'E'
TIERS = ['A', 'B', 'C', 'D', 'E']
