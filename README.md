# Disneyland E-Ticket Pricing Model

**Author:** Charlie Muir | **Workbook:** [Disneyland_Eticket_Pricing_Model.xlsx](Disneyland_Eticket_Pricing_Model.xlsx)

**What if Disneyland brought back the A-E ride ticket system today?**

From 1955 to 1982, Disneyland guests bought an admission ticket and then paid separately for rides using A, B, C, D and E tickets. E tickets covered the biggest attractions, which is where the phrase "E-ticket ride" comes from. This project models what a modern version of that system would cost guests and what it could earn for Disney, with today's admission prices left in place.

## Bottom line

Disneyland Park day guests, Base scenario, Average-Season prices:

- **Revenue:** the new system earns about $1.78B a year against $1.55B today, a gain of 14.3% (about $222M). The Conservative and Aggressive scenarios give +12.6% and +16.3%.
- **Room for error:** attendance could fall 12.5% before revenue drops below today's level (11.2% to 14.0% across scenarios).
- **Cost to guests:** a family of four pays $801 to $901 for a day, against $707 for today's admission alone.
- **If guests respond to price:** the new system still matches today's revenue down to a price elasticity of about -0.88. Cutting admission raises revenue only if guests are more price-sensitive than about -0.78.
- **Recommendation:** run a limited pilot and keep today's admission price.

*Today's revenue is a modeled estimate, not a Disney-reported figure. The gain assumes attendance holds, and the elasticity figures are hypothetical.*

## How it works

Admission stays at today's price and gets a guest through the gate. Rides cost tickets: each attraction belongs to a tier from A (mild) to E (the headline rides) and takes one ticket of its tier. Prices start from the original 1955 to 1959 A-E ticket prices, adjusted for inflation to 2026.

**Tiers.** The original A to E ratings cannot be reused, because many attractions did not exist in the A-E era and popularity has changed, so the model rebuilds the tiers from current data. Each Disneyland Park attraction gets a tier from its average wait time (Thrill Data, August 16 to September 15, 2026): A is up to 5 minutes, B up to 8, C up to 12, D up to 23, and E is anything longer. Six attractions with no trackable wait time go into tier A. The result is 11 A, 8 B, 8 C, 9 D and 7 E attractions. A Python script writes the tiers to a SQLite database, and the Historic vs Modern Tiers tab compares them with the old ratings.

**Ticket prices.** Each historic price is multiplied by the August 2026 CPI-U (334.98) divided by the CPI-U for the year the price was set. Low-Season is the baseline, and High-Season applies the multiplier shown.

| Tier | Original price | Low-Season | High-Season multiplier | High-Season |
| --- | --- | --- | --- | --- |
| A | $0.10 (1955) | $1.25 | 1.2x | $1.50 |
| B | $0.15 (1955) | $1.87 | 1.4x | $2.62 |
| C | $0.25 (1955) | $3.12 | 1.6x | $4.99 |
| D | $0.50 (1956) | $6.16 | 1.8x | $11.09 |
| E | $0.85 (1959) | $9.78 | 2.0x | $19.56 |

**Ways to buy.** Adult (ages 10 and up) admission is $104 in Low-Season, $180.20 on average and $224 in High-Season. Children (ages 3 to 9) pay $98, $173.32 and $214. Guests then buy individual tickets, a **10-Ride Bundle** (admission plus 2 tickets of each tier), a **15-Ride Bundle** (admission plus 3 of each tier) or an **E-Ticket Premium** (four E tickets, an add-on that needs same-day admission). The options can be combined.

**Bundles.** Discounts apply to tickets only, not admission. The 10-Ride and 15-Ride discounts (50.5% and 51.8%) come from the 1972 Disneyland ticket books. The 12% E-Ticket Premium discount is my assumption, because no historic E-only bundle exists.

| | 10-Ride Bundle | 15-Ride Bundle | E-Ticket Premium |
| --- | --- | --- | --- |
| Discount | 50.5% | 51.8% | 12% |
| Ticket price, Low-Season | $21.96 | $32.07 | $34.43 |
| Total with admission, Low-Season | $125.96 | $136.07 | $138.43 |
| Total with admission, Average-Season | $204.35 | $215.48 | $231.83 |
| Total with admission, High-Season | $250.35 | $262.49 | $292.85 |

The E-Ticket Premium total adds same-day admission to its four tickets. Bundles also stack by simple addition: in Low-Season a 10-Ride Bundle plus an E-Ticket Premium costs $160.38 before rounding each price.

![Bundle pricing by season for adults](images/bundle-chart.png)

*Adult bundle prices with admission included, by season.*

**Bundle or single tickets?** A bundle is a flat price for a fixed set of tickets. A guest who wants one C and one E ride pays $12.90 in single tickets in Low-Season against $21.96 for the 10-Ride Bundle's tickets, so singles win. A guest who wants two rides in every tier pays $44.36 in singles, so the bundle wins.

**Seasons and rules.** Admission uses real Disneyland app prices from October 1 to December 31, 2026 (92 days), and Average-Season is their day-weighted average. Bundle tickets run from 1.0x to 1.2x (the Lightning Lane Multi Pass swing, $34 to $40), the E-Ticket Premium from 1.0x to 2.0x (Single Pass, $20 to $40), and individual tickets from 1.2x for tier A to 2.0x for tier E. Tickets are valid only on the day of purchase, each ride takes one ticket of its own tier, and the Premium cannot be used as admission. Children's A to D tickets cost the same as adults', and their E ticket costs 88.2% of the adult price (the 1972 ratio). They get the same bundle discounts, which is an assumption.

**From prices to revenue.** The revenue model covers day guests only: 8,668,500 a year (17,337,000 Disneyland Park visits in 2024, with half counted as annual passholders). 12.5% of guests are assumed to be children. Each scenario splits guests across the ways to pay, and guests who buy single tickets are priced with a Base basket of one C and one E ticket.

| Guest type | Conservative | Base | Aggressive |
| --- | --- | --- | --- |
| 10-Ride Bundle | 15% | 25% | 30% |
| 15-Ride Bundle | 10% | 15% | 25% |
| E-Ticket Premium (with admission) | 5% | 10% | 15% |
| Admission plus individual tickets | 70% | 50% | 30% |

No source exists for how guests would actually split, so these shares are assumptions. The model compares revenue per guest with today's admission revenue ($1.55B at Average-Season prices) and finds how far attendance could fall before the new system stops paying for itself. Every calculation in the workbook is a live Excel formula.

## Assumptions

Every input is traced to the workbook's Source Log tab with its link, the date accessed and the number it supports. Historic ticket prices, the 1972 bundle discounts, CPI-U, wait times, 2024 attendance, admission prices and Lightning Lane prices are sourced. Everything else, such as modern prices, tiers, bundle totals, revenue and the break-evens, is calculated from them. The assumptions that matter most:

- **The 12% E-Ticket Premium discount is unsourced.** Once 10% of tickets go unused, its effective discount falls to 2.2%.
- **The guest mix, the 12.5% child share, the 10% unused-ticket share, the child bundle discounts and the single-ticket basket have no source.** The workbook tests them in sensitivity tables.
- **The 50% passholder share is a 2021 analyst estimate** whose exact scope is unconfirmed. Passholders are excluded, and the percentage results do not depend on it.
- **The elasticity is hypothetical,** tested from 0 to -2.0.

Limitations:

- Admission is held at today's price, so the revenue gain is an upper bound unless attendance responds.
- The break-even counts ticket revenue only. Guests lost would also skip food, merchandise and Lightning Lane, so the decline Disney could actually tolerate is smaller.
- Today's revenue is a modeled estimate (Q4 2026 admission prices across 92 days and 2024 attendance), not a Disney-reported figure.
- Scope is Disneyland Park only. Children under 3, annual passes and any effect on Lightning Lane sales are not modeled.

## Main results

All figures are for Disneyland Park day guests at Average-Season prices.

| | Conservative | Base | Aggressive |
| --- | --- | --- | --- |
| New system annual revenue | $1.75B | $1.78B | $1.81B |
| Change vs today's $1.55B | +12.6% | +14.3% | +16.3% |
| Break-even attendance decline | 11.2% | 12.5% | 14.0% |

![Estimated annual revenue, today versus the new system](images/revenue-chart.png)

*Estimated annual day-guest ticket revenue. Today's figure is a modeled estimate, not a Disney-reported number.*

With attendance flat, Disney could also cut admission prices by about 14.3% and still match today's revenue. The 14.3% gain is an upper bound, because the model keeps today's admission, adds ticket revenue on top and assumes attendance does not fall.

A family of four (2 adults, 2 children) would pay $801 (10-Ride Bundle), $844 (15-Ride Bundle) or $901 (E-Ticket Premium) for a day, against $707 for today's admission. That is 13.3% to 27.5% more.

![Family of four daily cost, new system versus today](images/family-chart.png)

*Green bars are the new system, including admission. Gold bars are today's admission alone.*

### Recommendation

Run a limited pilot of the 10-Ride Bundle, 15-Ride Bundle and E-Ticket Premium at Disneyland Park before any full launch. The model cannot predict how guests would actually react, and a pilot tests exactly that.

- **Lead with the 15-Ride Bundle.** It costs $2.35 per ticket against $2.42 for the 10-Ride Bundle in Average-Season, so it works as an upsell.
- **Test the E-Ticket Premium discount.** Compare a deeper discount against 12% and measure how many guests stack the Premium on a 10-Ride Bundle.
- **Position the E-Ticket Premium against Lightning Lane.** It works out to $12.91 to $16.14 per ride actually taken, against $20 to $40 for a Lightning Lane Single Pass.
- **Track what the model cannot supply:** attendance against the 12.5% break-even, unused tickets and the mix of bundle purchases. Then replace the assumed inputs, including the elasticity, with Disney's own data and rerun the model.

## Subresults: if guests respond to price

Everything above holds attendance fixed. The model adds one adjustable input, the **price elasticity of attendance**: the percent change in attendance for each 1% change in what the average guest pays. In the Base scenario the new system costs the average guest $204.94 against $179.34 today, which is 14.27% more. An illustrative elasticity of -0.5 cuts attendance by 7.14% and still leaves revenue 6.12% above today's. The elasticity is my assumption, not Disney data, and the workbook tests 0 to -2.0.

A second input, an **admission price cut** of 0% to 30%, tests the obvious way to soften a 14% increase. Two grids on the Revenue Model tab ask whether a cut ever pays.

**Grid 1: attendance held at a level I choose.** Each cut is tested against attendance changes that I type in, from +10% to -20%. The best cut is always 0%, because with attendance fixed a cut only lowers revenue per guest. With no cut, attendance can fall 12.5% before revenue drops below today's. At a 10% cut it can fall only 4.1%, and at a 15% cut or more attendance has to rise.

![Revenue change versus today by admission price cut and attendance change](images/attendance-heatmap.png)

*Annual revenue against today's system. Green is more revenue than today, red is less. Each column is a typed-in attendance change.*

**Grid 2: attendance responds to price. This is the result that matters.** Attendance now follows the elasticity, so a cut can win guests back. It is the only view that tests whether lowering admission can pay for itself.

![Revenue change versus today by admission price cut and price elasticity](images/elasticity-heatmap.png)

*Annual revenue against today's system for admission price cuts of 0% to 30% and elasticities of 0 to -2.0. The elasticities are hypothetical.*

- **The new system matches today's revenue at an elasticity of about -0.88.** Guests less price-sensitive than that make it earn more, and more sensitive guests make it earn less.
- **An admission price cut raises revenue only if elasticity is below about -0.78.** The best cut is 0% from 0 to -0.75, 15% at -1.0, and 30% (the edge of the range) at -1.5 and -2.0. Below -1.0 Disney would already earn more by cutting today's admission, which is unlikely if it prices for revenue, although capacity limits and profit goals can change that.
- **A 15% cut leaves revenue within 1 point of today's at every elasticity.** It brings the average guest's cost back to $178.04 against $179.34 today, so guests have no price change to react to.

For elasticities milder than -0.78 a cut only loses revenue, and at -1.0 the best cut (15%) only gets revenue back to about even with today's. That is why the base plan keeps today's admission. Separately, the revenue change barely moves with the child share (14.35% to 14.23% across 0% to 20%) and does not change with the passholder share.

## Repo

- `Disneyland_Eticket_Pricing_Model.xlsx`: the full model (Executive Summary, Source Log, Bundles + Pricing, Family Affordability, Revenue Model, Historic vs Modern Tiers, Assumptions, Checks).
- `images/`: the charts and heatmaps shown above.
- `python/`: the Python and SQL side (tier classification, pricing, a database that rebuilds from scratch, and a script that checks everything agrees). See [python/README.md](python/README.md).

*This is an independent student project and is not affiliated with or endorsed by The Walt Disney Company.*
