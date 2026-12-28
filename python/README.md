# Python and SQL side

These scripts sort the 43 Disneyland Park attractions into tiers from their wait times, price each one, and check that the database, the CSV files, the README and the workbook all agree. The financial model itself is the Excel workbook in the main folder.

## Files

| File | What it is |
| --- | --- |
| `config.py` | The shared inputs (CPI values and tier cutoffs) that every script reads |
| `build_db.py` | Rebuilds `disneyland.db` from scratch |
| `classify_attractions.py` | Assigns each attraction a tier from its wait time and saves it to the database |
| `pricing_model.py` | Prints the inflation-adjusted price for each historic ticket (a quick check) |
| `final_pricing.py` | Writes the two pricing CSVs below |
| `attraction_pricing_by_land.csv` | 43 attractions with tier and modern price, sorted by land |
| `attraction_pricing_by_tier.csv` | The same data sorted by tier |
| `disneyland.db` | SQLite database with the `attractions` and `historical_tickets` tables |
| `validate.py` | Checks that the database, CSV files, README and workbook agree with each other |

## How to run

Python 3 only, with no extra packages. Run these from the repo's main folder:

```
python3 python/build_db.py
python3 python/classify_attractions.py
python3 python/final_pricing.py
python3 python/validate.py
```

`build_db.py` rebuilds `disneyland.db` from scratch (skip it to keep the existing database). `classify_attractions.py` fills the `tier` column from the wait times. `final_pricing.py` writes both CSV files. `validate.py` then checks that the database, the CSVs, the README and the workbook agree, and prints PASS or FAIL for each check. The CPI values and tier cutoffs live in `config.py`, so changing one number there changes every script. `pricing_model.py` can be run on its own to check the adjusted historic prices.

`validate.py` also compares the individual ticket prices with the workbook if `openpyxl` is installed (`pip install openpyxl`) and the workbook has been opened and saved once in Excel. Inside the workbook, the Checks tab runs its own PASS/FAIL tests on the formulas.
