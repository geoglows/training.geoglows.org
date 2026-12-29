# Gaps in Well Records

Few wells are read regularly for decades, and many go unread for years at a time. In Escalante Valley-Beryl-Enterprise, the example aquifer
in Part 4, 94 of the 213 wells on the maps have a gap of more than 5 years. When a map falls inside one of these gaps, the level it uses for
the well comes from readings taken years earlier and years later, and the real level may have been quite different.

**Impute Gaps** helps by looking at the rest of the aquifer. While one well wasn't being read, other wells usually were, and the water levels
in an aquifer tend to rise and fall together. The app uses the readings from those other wells to estimate the level at the unread well for
each month of the gap. In our tests, these estimates were usually closer to the real level than the ones in the Part 4 maps when the gap was 6
months or longer (see [How close the filled values come](#how-close-the-filled-values-come)). Once the gaps are filled, you can make the maps
again from the filled records, and they should be more accurate, especially for the years when many wells weren't read.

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

MC+LNN did better in gaps of 6 months or longer, so Impute Gaps uses it for those and leaves the shorter gaps to the PCHIP curve.

The results differ from one aquifer to another. Each run can make the same kind of test on your own wells (see
[Reading the Results](results.md#the-hidden-readings-check)).

## Before the first reading and after the last

Few wells were read over the whole period of your maps. For dates before a well's first reading, the maps in Part 4 use that first reading,
going back up to 10 years. For dates after its last reading, they use the last one, for up to 10 years (see
[Running a Spatial Analysis](../spatial/running.md#which-wells)).

Impute Gaps uses MC+LNN for as many of these years as it can. In our tests, that was a little more accurate than using the first or last
reading, with a typical error 5 to 18% smaller. How many years it can fill depends on how many different months the well has readings in:

- **60 months or more:** MC+LNN fills up to 10 years.
- **12 to 59 months:** MC+LNN fills one year, and the first or last reading is used for the other nine.
- **Fewer than 12 months:** the first or last reading is used for all 10 years.

## Limits of the method

The filled values are estimates, so keep these limits in mind:

- **Some wells can't be filled by MC+LNN.** A well needs readings in at least 12 different months, and neighbors that follow it. Without
  them, it keeps the PCHIP curve in all its gaps.
- **MC+LNN knows only what the neighbors show.** If a new pump lowers the water level at one well and not at its neighbors, the filled
  values won't show it.
- **A bad reading can spread.** One wrong reading at a neighbor can show up in the wells it helps to fill, so check your data for bad
  readings first (see [Editing Measurements](../data/editing.md)).
