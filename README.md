# Disneyland E-Ticket Pricing Model

**Author:** Charlie Muir

**Download the workbook:** [Disneyland_Eticket_Pricing_Model.xlsx](Disneyland_Eticket_Pricing_Model.xlsx). Open the file page and use the download button in the top right, then open it in Excel and start on the Executive Summary tab.

<details>
<summary>Preview the Executive Summary tab (click to expand)</summary>

![Executive Summary tab of the workbook](images/executive-summary-preview.png)

</details>

**What if Disneyland brought back the A-E ride ticket system today?**

From 1955 to 1982, Disneyland guests bought an admission ticket and then paid separately for rides using A, B, C, D and E tickets. E tickets covered the biggest attractions, which is where the phrase "E-ticket ride" comes from. This project models what a modern version of that system would cost guests and what it could earn for Disney, keeping today's admission prices in place.

## How the model works

### The idea

Under today's system, one admission price covers the park. Under this model, admission stays at today's price and gets you through the gate, and rides cost tickets. Every attraction belongs to a tier from A (mild) to E (the headline rides), and each ride takes one ticket of its tier. Guests can buy tickets one at a time or in bundles that cost less per ticket. Prices come from the original 1955 to 1959 A-E ticket prices, adjusted for inflation to 2026.

### Sort the 43 attractions into tiers

Disneyland's original A to E ratings cannot be reused today. Many current attractions did not exist in the A-E era, and how popular the older ones are has changed. So the model builds the tiers again from current data.

Each Disneyland Park attraction is assigned a tier from its average wait time (Thrill Data, August 16 to September 15, 2026): A is up to 5 minutes, B up to 8, C up to 12, D up to 23, and E is anything longer. Six attractions with no trackable wait time (such as Main Street Vehicles and the Sleeping Beauty Castle Walkthrough) go straight into tier A. The result is 11 A, 8 B, 8 C, 9 D and 7 E attractions.

`classify_attractions.py` reads each attraction's average wait time from the SQLite database and writes its tier back to the database, so a tier reflects how busy a ride is now, not how it was rated decades ago. The Historic vs Modern Tiers tab in the workbook compares the two.

### Price each ticket

Each historic ticket price is multiplied by the August 2026 CPI-U (334.98) divided by the annual-average CPI-U for the year that price was set. Prices are for one ticket, in Low-Season (the baseline) and High-Season (the peak, at the multiplier shown).

| Tier | Original price | Low-Season | High-Season multiplier | High-Season |
| --- | --- | --- | --- | --- |
| A | $0.10 (1955) | $1.25 | 1.2x | $1.50 |
| B | $0.15 (1955) | $1.87 | 1.4x | $2.62 |
| C | $0.25 (1955) | $3.12 | 1.6x | $4.99 |
| D | $0.50 (1956) | $6.16 | 1.8x | $11.09 |
| E | $0.85 (1959) | $9.78 | 2.0x | $19.56 |

### What a guest can buy

Admission is $104 in Low-Season, $180.20 on average and $224 in High-Season for adults (ages 10 and up). Children (ages 3 to 9) pay $98, $173.32 and $214. From there a guest has four ways to pay for rides, and the options can be combined:

1. **Admission plus individual tickets.** Buy admission, then buy single A through E tickets as needed at the prices above.
2. **10-Ride Bundle.** Admission plus 10 tickets (2 of each tier) at a discount.
3. **15-Ride Bundle.** Admission plus 15 tickets (3 of each tier) at a deeper discount.
4. **E-Ticket Premium.** Four E tickets at a discount, sold as an add-on only. It requires same-day admission, which can be a standalone admission ticket, a 10-Ride Bundle or a 15-Ride Bundle. A guest can buy admission and then add the E-Ticket Premium, or add it on top of either bundle.

Individual tickets can also be used to top up any bundle.

### The three bundles (adult prices)

The bundle discounts apply to the tickets only, not to admission. The 10-Ride and 15-Ride discounts (50.5% and 51.8%) come from the 1972 Disneyland ticket books. The 12% E-Ticket Premium discount is my own assumption, because no historic E-only bundle exists.

| | 10-Ride Bundle | 15-Ride Bundle | E-Ticket Premium |
| --- | --- | --- | --- |
| Tickets | 2A, 2B, 2C, 2D, 2E | 3A, 3B, 3C, 3D, 3E | 4E |
| Tickets bought one at a time (Low-Season) | $44.36 | $66.54 | $39.12 |
| Discount | 50.5% | 51.8% | 12% |
| Ticket price, Low-Season | $21.96 | $32.07 | $34.43 |
| Ticket price, Average-Season | $24.15 | $35.28 | $51.64 |
| Ticket price, High-Season | $26.35 | $38.49 | $68.85 |
| Includes admission | Yes | Yes | No, add-on only |
| Total with admission, Low-Season | $125.96 | $136.07 | $138.43 |
| Total with admission, Average-Season | $204.35 | $215.48 | $231.83 |
| Total with admission, High-Season | $250.35 | $262.49 | $292.85 |

![Bundle pricing by season for adults](images/bundle-chart.png)

*Adult bundle prices with admission included, by season. Bundle tickets move from 1.0x to 1.2x and the E-Ticket Premium from 1.0x to 2.0x between Low-Season and High-Season.*

Stacking works by simple addition. In Low-Season, a 10-Ride Bundle ($125.96) plus an E-Ticket Premium ($34.43) costs $160.38 before rounding each price (the two rounded prices shown add to $160.39) and gives a guest 14 tickets, with 6 of them E tickets.

### Seasonal pricing

Admission and tickets are priced separately, because admission swings much more between seasons than tickets do.

- **Admission** uses real Disneyland app prices from October 1 to December 31, 2026 (a 92-day sample). Average-Season is the day-weighted average of that sample.
- **Bundle tickets** move from 1.0x in Low-Season to 1.2x in High-Season. That range comes from the swing in Lightning Lane Multi Pass pricing ($34 to $40).
- **E-Ticket Premium** moves from 1.0x to 2.0x, matching the swing in Lightning Lane Single Pass pricing ($20 to $40).
- **Individual tickets** move from 1.2x for tier A up to 2.0x for tier E, spaced evenly between those two anchors.
- **Average-Season** ticket prices sit halfway between Low-Season and High-Season.

### When a bundle beats buying tickets one at a time

A bundle's ticket price is a flat amount for a fixed set of tickets. The 10-Ride Bundle costs $21.96 for its tickets in Low-Season. A guest who would spend less than that on single tickets should skip the bundle, and a guest who would spend more should buy it.

- A guest who wants one C and one E ride pays $12.90 in single tickets in Low-Season, so singles win.
- A guest who wants two rides in every tier would pay $44.36 in singles against $21.96 in the bundle, so the bundle wins.
- A guest who mainly wants top attractions can buy four E tickets for $39.12 or the E-Ticket Premium for $34.43.

The model tests this for three single-ticket baskets (Light: 1 E; Base: 1 C and 1 E; Heavy: 1 A, 1 B, 1 C and 1 D). All three cost less than the 10-Ride Bundle's ticket price in every season, so guests who want only those rides have no reason to buy the bundle.

Topping up has one known loophole. In Low-Season, a 10-Ride Bundle plus five single A tickets costs $132.21, slightly under the $136.07 15-Ride Bundle, but the guest ends up with a cheaper mix of tickets. Matching the 15-Ride Bundle's actual mix by topping up costs $148.14.

### Rules

- Tickets are valid only on the day of purchase and expire at park close with no refund. Without this rule, guests could buy tickets on low-demand days and use them on peak days.
- Each ride takes one ticket of its own tier, so a tier E ride needs an E ticket.
- The E-Ticket Premium cannot be used as admission.
- Annual passholders are excluded from the revenue model. They could still buy the E-Ticket Premium as an add-on.

### Child pricing

Children (ages 3 to 9) pay a lower admission price. Tickets for tiers A to D cost the same as adult tickets, and a child E ticket costs 88.2% of the adult price, following the 1972 ratio ($0.75 child E coupon against $0.85 adult). Children get the same bundle discount rates as adults. That is an assumption, because there is no sourced child discount.

### From prices to revenue

The revenue model covers day guests only (8,668,500 a year: 17,337,000 Disneyland Park visits in 2024, with half counted as passholders based on a 2021 analyst estimate). Each scenario splits day guests across the four ways to pay, and the share of guests who are children is assumed to be 12.5%.

| Guest type | Conservative | Base | Aggressive |
| --- | --- | --- | --- |
| 10-Ride Bundle | 15% | 25% | 30% |
| 15-Ride Bundle | 10% | 15% | 25% |
| E-Ticket Premium (with admission) | 5% | 10% | 15% |
| Admission plus individual tickets | 70% | 50% | 30% |

No source exists for how guests would actually split, so these shares are assumptions and the workbook tests them. Guests who buy individual tickets are priced with the Base basket. The model compares revenue per guest under the new system with today's admission revenue ($1.55B at Average-Season prices) and works out how far attendance could fall before the new system stops paying for itself. Every calculation in the workbook is a live Excel formula, and every input is traced to the Source Log tab.

### Demand response (hypothetical)

Everything above holds attendance fixed. A higher or lower total cost would change how many guests come, so the model adds one adjustable input, the price elasticity of attendance. It says how many percent attendance moves for each 1% change in what the average guest pays. The rule is linear: attendance change = elasticity x % change in cost per guest. In the Base scenario the new system costs the average guest $204.94 against $179.34 for today's admission, which is 14.27% more, so an illustrative elasticity of -0.5 cuts attendance by 7.14% and leaves revenue 6.12% above today's.

The elasticity is my assumption, not Disney data, and the workbook tests values from 0 to -2.0. An admission price cut of 0% to 30% is a second adjustable input, because the obvious way to soften a 14% increase is to lower the price of getting in. The workbook answers "does a cut ever pay?" with two grids, each shown below.

**Grid 1: attendance held at a level I choose.** The first grid tests each admission price cut against attendance changes that I type in by hand, from +10% to -20%, with no elasticity involved. In every column the best cut is 0%, because with attendance fixed a cut only lowers revenue per guest. The right-hand column shows how much room a cut leaves. With no cut, attendance can fall 12.5% and revenue still matches today's. At a 10% cut it can fall only 4.1%, and at a 15% cut or more attendance has to rise.

![Revenue change versus today by admission price cut and attendance change](images/attendance-heatmap.png)

*Annual revenue against today's system (Base scenario, Average-Season prices). Green is more revenue than today, red is less. Each column is a typed-in attendance change, not a modeled one.*

**Grid 2: attendance responds to price. This is the result that matters.** The second grid replaces the typed-in attendance change with the elasticity rule, so a cut can win guests back. It is the only view that tests whether lowering admission can pay for itself.

![Revenue change versus today by admission price cut and price elasticity](images/elasticity-heatmap.png)

*Annual revenue against today's system for admission price cuts of 0% to 30% and elasticities of 0 to -2.0 (Base scenario, Average-Season prices). Green is more revenue than today, red is less. The values are the grid on the Revenue Model tab, and the elasticities are hypothetical.*

Three results hold whatever value is chosen:

- **The new system matches today's revenue at an elasticity of about -0.88.** If guests are less price-sensitive than that, it earns more. If they are more sensitive, it earns less.
- **An admission price cut raises revenue only if elasticity is below about -0.78.** In the grid, the best cut is 0% at every elasticity from 0 to -0.75, 15% at -1.0, and 30% (the edge of the range) at -1.5 and -2.0. An elasticity below -1.0 would mean Disney already earns more by cutting today's admission, which is unlikely if it prices for revenue, although capacity limits and profit goals can change that.
- **A 15% cut leaves revenue within 1 point of today's at every elasticity.** It brings the average guest's cost back to $178.04, almost exactly today's $179.34, so there is no change in price for guests to react to.

The pilot recommendation below follows from this grid. A cut costs revenue unless guests are very price-sensitive, so the base plan keeps today's admission.

## Headline results

All figures are for Disneyland Park day guests at Average-Season prices.

| | Conservative | Base | Aggressive |
| --- | --- | --- | --- |
| New system annual revenue | $1.75B | $1.78B | $1.81B |
| Change vs today's $1.55B | +12.6% | +14.3% | +16.3% |
| Break-even attendance decline | 11.2% | 12.5% | 14.0% |

![Estimated annual revenue, today versus the new system](images/revenue-chart.png)

*Estimated annual day-guest ticket revenue at Average-Season prices. Today's figure is a modeled estimate, not a Disney-reported number.*

- In the Base scenario, attendance could fall about 12.5% before revenue drops below today's level.
- With attendance flat, Disney could cut admission prices by about 14.3% and still match today's revenue.
- A family of four (2 adults, 2 children) would pay $801 (10-Ride Bundle), $844 (15-Ride Bundle) or $901 (E-Ticket Premium) for a day, against $707 for today's admission.
- The 14.3% gain is an upper bound. The model keeps today's admission and adds ticket revenue on top, so the gain is built in, and it assumes attendance does not fall.
- If guests respond to the higher cost, the new system matches today's revenue at an elasticity of about -0.88. At an illustrative -0.5, attendance falls 7.1% and revenue is still 6.1% above today's. The elasticity is hypothetical. Both heatmaps are in [Demand response](#demand-response-hypothetical).

![Family of four daily cost, new system versus today](images/family-chart.png)

*Daily cost for a family of two adults and two children at Average-Season prices. The green bars are the new system, including admission. The gold bars are today's admission alone.*

## Recommendation

Run a limited pilot of the 10-Ride Bundle, 15-Ride Bundle and E-Ticket Premium at Disneyland Park before any full launch. The model cannot predict how guests would actually react, and a pilot tests exactly that.

- **Lead with the 15-Ride Bundle.** It costs $2.35 per ticket against $2.42 for the 10-Ride Bundle in Average-Season, so it works as an upsell.
- **Test the E-Ticket Premium discount in the pilot.** The 12% discount is my own assumption, and once 10% of tickets go unused the effective discount falls to 2.2%. Because it can be bought alone or added to a 10-Ride Bundle, the pilot should compare a deeper discount against 12% and measure how many guests stack the two.
- **Position the E-Ticket Premium against Lightning Lane.** It works out to $12.91 to $16.14 per ride actually taken, against $20 to $40 for a Lightning Lane Single Pass.
- **Track what the model cannot supply:** attendance against the 12.5% break-even (the same test as the -0.88 elasticity), the share of tickets guests leave unused, the mix of bundle purchases, and how often guests stack an E-Ticket Premium on a 10-Ride Bundle. Then replace the assumed inputs, including the elasticity, with Disney's own data and rerun the model.

## What is in this repo

| File | What it is |
| --- | --- |
| `Disneyland_Eticket_Pricing_Model.xlsx` | The full model: Executive Summary, Source Log, Bundles + Pricing, Family Affordability, Revenue Model, Historic vs Modern Tiers, Assumptions, Checks |
| `images/` | The pictures in this README: three charts exported from the workbook, two heatmaps drawn from the Revenue Model grids, and a preview of the Executive Summary tab |
| `python/` | The Python and SQL side of the project: the scripts, the database and the two CSV files listed below |

Inside `python/`:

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

## How to run the scripts

Python 3 only, with no extra packages. Run these from the repo's main folder:

```
python3 python/build_db.py
python3 python/classify_attractions.py
python3 python/final_pricing.py
python3 python/validate.py
```

`build_db.py` rebuilds `disneyland.db` from scratch (skip it to keep the existing database). `classify_attractions.py` fills the `tier` column from the wait times. `final_pricing.py` writes both CSV files. `validate.py` then checks that the database, the CSVs, the README and the workbook agree, and prints PASS or FAIL for each check. The CPI values and tier cutoffs live in `config.py`, so changing one number there changes every script. `python/pricing_model.py` can be run on its own to check the adjusted historic prices.

`validate.py` also compares the individual ticket prices with the workbook if `openpyxl` is installed (`pip install openpyxl`) and the workbook has been opened and saved once in Excel. Inside the workbook, the Checks tab runs its own PASS/FAIL tests on the formulas.

## Sources

Sources are logged in the workbook's Source Log tab with the link, date accessed, how each source is used and the specific number it supports. Main inputs:

- Historic A-E ticket prices and 1972 bundle discounts: historical Disneyland ticket records (see Source Log).
- CPI-U: BLS historical annual averages (1955 to 2017) and the FRED series CPIAUCNS for August 2026.
- Attraction wait times: Thrill Data, August 16 to September 15, 2026.
- Attendance: 17,337,000 for Disneyland Park in 2024.
- Lightning Lane prices and history: trade and fan sources listed in the Source Log.

## Sourced, calculated and assumed

| Type | What it covers |
| --- | --- |
| Sourced | Historic A-E ticket prices and the 1972 bundle discounts, CPI-U, attraction wait times, the 2024 attendance figure, Disneyland admission prices, Lightning Lane prices, the 50% passholder share (a 2021 analyst estimate) |
| Calculated | Modern ticket prices, attraction tiers, bundle and total prices, revenue per guest, annual revenue, break-even attendance and admission price cut, the break-even elasticity |
| Assumed | The 12% E-Ticket Premium discount, the guest mix in each scenario, the 12.5% child share, the 10% unused-ticket share, the child bundle discount rates, the individual-ticket baskets, using the Lightning Lane price swings as seasonal multipliers, and the price elasticity (hypothetical) |

## Limitations

- Admission is held at today's price, so the revenue gain is an upper bound unless attendance responds.
- The break-even counts ticket revenue only and ignores food, merchandise and other spending.
- The 12.5% child share, the 10% unused-ticket share, the 12% E-Ticket Premium discount and the elasticity are my assumptions, not sourced figures. The workbook tests them in sensitivity tables.
- The 50% passholder share is a 2021 analyst estimate whose scope could not be confirmed.
- The baseline is a modeled estimate (Q4 2026 prices across 92 days and 2024 attendance), not a Disney-reported figure.
- Demand response is tested with one hypothetical elasticity applied to all guests, not estimated from Disney data. Any effect on Lightning Lane sales is not modeled.
- Children under 3 and annual passes are not modeled.
- Disneyland Park only. Disney California Adventure and Disney World are out of scope.

This is an independent student project and is not affiliated with or endorsed by The Walt Disney Company.
