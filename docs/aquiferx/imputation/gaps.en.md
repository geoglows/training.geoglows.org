# Gaps in Well Records

Few wells are read regularly for decades, and many go unread for years at a time. In Escalante Valley-Beryl-Enterprise, the example aquifer
in Part 4, 94 of the 213 wells on the maps have a gap of more than 5 years. When a map falls inside one of these gaps, the level it uses for
the well comes from readings taken years earlier and years later, and the real level may have been quite different.

**Impute Gaps** helps by looking at the rest of the aquifer. While one well wasn't being read, other wells usually were, and the water levels
in an aquifer tend to rise and fall together. The app uses the readings from those other wells to estimate the level at the unread well for
each month of the gap. In tests on real wells, these estimates were usually closer to the true level in gaps of 6 months or more (see
[How close the filled values come](#how-close-the-filled-values-come)). Once the gaps are filled, you can make the maps again from the filled
records, and they should be more accurate, especially for the years when many wells weren't read.

Impute Gaps works only on water levels. It can't fill gaps in water quality data.

## What gaps do to the maps

The maps in Part 4 take each well's water level from the PCHIP curve, the smooth curve through the well's readings (see
[The Time Series Chart](../timeseries/chart.md#the-curve-between-measurements)). Between two readings, the curve stays between their two
levels, so it doesn't add highs or lows that nobody measured. When a well is read often, that is what you want. In a long gap, the real water
level can go well above or below the two readings, and the curve doesn't show it.

This example well was read every year until 1978, and then not again until 1990:

![An example well: during a 12-year gap, the level the maps use misses a drought](../../static/images/aquiferx/gap-one-well.png)

During the gap, the water level fell in a drought and came back up. The curve goes smoothly from the 1978 reading to the 1990 reading, so the
maps from the mid-1980s show a level that is much too high at this well.

## What Impute Gaps does

For each well, the app finds the wells in the aquifer whose water levels have followed it most closely, called its **neighbors**. It then uses
the neighbors' readings to estimate the missing levels. The neighbors don't have to be close by. The method is
called **MC+LNN** (see [How MC+LNN Works](method.md)).

To see how well this works, we took a well at Escalante that was read several times a year, hid five years of its readings, and let the app
fill the gap:

![Five years of hidden readings at (C-36-16)31ccc- 1: the MC+LNN estimate runs close to them, and the PCHIP curve runs well below them](../../static/images/aquiferx/impute-hidden.png)

The PCHIP curve joins the last reading before the gap to the first one after it. They were taken in July and October, when the water level was
down for the season, so the curve stays low for all five years. It is typically 12 ft off the hidden readings. The MC+LNN estimate rises and
falls every year and declines slowly, as the hidden readings do, and it is typically less than 2 ft off.

Each well ends up with a water level for every month, filled in one of three ways:

- **Gaps shorter than 6 months** keep the PCHIP curve, which does well across a short gap.
- **Longer gaps** are filled by MC+LNN.
- **The years before the first reading and after the last** are also filled by MC+LNN, for up to 10 years, if the well has plenty of readings.
  If it has readings in fewer than 60 different months, MC+LNN fills one year at most, and the app uses the first or last reading for the rest
  of the 10 years.

## How close the filled values come

We ran the same kind of test on more than 4,400 wells in 51 aquifers, with gaps of different lengths. This table compares MC+LNN with the
PCHIP curve:

| Length of the gap | MC+LNN was closer in | Typical error, compared with PCHIP |
|---|:-:|:-:|
| Under 6 months | 46% of the tests | 8% larger |
| 6 to 12 months | 61% | 17% smaller |
| 1 to 2 years | 63% | 23% smaller |
| 2 to 3 years | 59% | 16% smaller |
| 3 to 5 years | 63% | 17% smaller |
| Over 5 years | 57% | 11% smaller |

MC+LNN did better in gaps of 6 months or more, so the app leaves the shorter ones to PCHIP.

We also tested the years before a well's first reading and after its last, by hiding up to 10 years of readings at the start or end of each
record. For those years, the maps in Part 4 hold the well's nearest reading. Without the hold, a map would be made without the well, and the
level at that spot would come from the wells around it. Holding the reading was more accurate in about 7 of 10 tests. Where MC+LNN could fill
those years, it came a little closer still, with a typical error 5 to 18% smaller than holding.

The results differ from one aquifer to another. Each run can make the same kind of test on your own wells (see
[Reading the Results](results.md#the-hidden-readings-check)).

## Limits of the method

The filled values are estimates, so keep these limits in mind:

- **Some wells have too few readings.** MC+LNN needs readings in at least 12 months, and neighbors that follow the well. Without them, a
  well keeps the PCHIP curve in all its gaps, and its first and last readings are held.
- **MC+LNN knows only what the neighbors show.** If a new pump lowers the water level at one well and not at its neighbors, the filled
  values won't show it.
- **A bad reading can spread.** One wrong reading at a neighbor can show up in the wells it helps to fill, so check your data for bad
  readings first (see [Editing Measurements](../data/editing.md)).
