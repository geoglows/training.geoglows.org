# Gaps in Well Records

Few wells are read regularly for decades, and many go unread for years at a time. In Escalante Valley-Beryl-Enterprise, the example aquifer
in Part 4, 94 of the 213 wells on the maps have a gap of more than 5 years. The app has two ways to make maps from records like these.

**Without imputation**, which is what you did in Part 4, you run Spatial Analysis on the measurements. The app draws a PCHIP curve, a smooth
curve through each well's readings (see [The Time Series Chart](../timeseries/chart.md#the-curve-between-measurements)). For each map, it
takes the water level at the well from that curve, in the gaps too.

**With imputation**, there are two steps:

1. **Fill the gaps.** You run **Impute Gaps** on the aquifer. It builds a model, which is a time series for each well with a water level for
   every month. Where a well has a long gap, the levels are estimated from other wells in the aquifer instead of the PCHIP curve (see
   [Running an Imputation](running.md)).
2. **Make the maps.** You run **Spatial Analysis** and choose the model as the data source in place of the measurements. The maps are then
   made from the filled time series (see [Making Maps from Imputed Data](maps.md)).

The second way takes an extra step, but the maps should be more accurate, especially for the years when many wells weren't read. In our tests,
the levels Impute Gaps put in long gaps were usually closer to the real ones (see
[Accuracy with and without imputation](#accuracy-with-and-without-imputation)).

Imputation works only on water levels. It can't fill gaps in water quality data.

## Without imputation

Between two readings, the PCHIP curve stays between their two levels, so it doesn't add highs or lows that nobody measured. When a well is
read often, that is what you want. In a long gap, the real water level can go well above or below the two readings, and the curve doesn't
show it.

For example, we took a well in Utah that was read at least once a year, and hid its readings from 1980 through 1991:

![A well with 12 years of its readings hidden: the level the maps use misses a rise of about 45 ft](../../static/images/aquiferx/gap-one-well.png)

In the wet years of the mid-1980s, the water level rose about 45 ft, and then it came back down. The curve misses all of it, because the
readings on the two sides of the gap are only 12 ft apart. Maps from 1984 to 1987 would show the water level at this well about 35 ft too low.

## With imputation

Impute Gaps fills the gap from other wells. While one well wasn't being read, others usually were, and the water levels in an aquifer tend to
rise and fall together. For each well, the app finds the wells in the aquifer whose water levels have followed it most closely, called its
**neighbors**, and uses their readings to estimate the missing levels. The neighbors don't have to be close by. The method is called
**MC+LNN** (see [How MC+LNN Works](method.md)).

To see how well this works, we took a well at Escalante that was read several times a year, hid five years of its readings, and let the app
fill the gap:

![Five years of hidden readings at (C-36-16)31ccc- 1: the MC+LNN estimate runs close to them, and the PCHIP curve runs well below them](../../static/images/aquiferx/impute-hidden.png)

The PCHIP curve joins the last reading before the gap to the first one after it. They were taken in July and October, when the water level was
down for the season, so the curve stays low for all five years. It is typically 12 ft off the hidden readings. The MC+LNN estimate rises and
falls every year and declines slowly, as the hidden readings do, and it is typically less than 2 ft off.

## Accuracy with and without imputation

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

Many wells were first read after your first map, or last read before your last one. Both ways of making maps can keep using these wells for up
to 10 years beyond their readings:

- **Without imputation,** the app repeats the well's first or last reading (see
  [Running a Spatial Analysis](../spatial/running.md#which-wells)).
- **With imputation,** the app takes the average of the MC+LNN estimate and the first or last reading. In our tests, the average came closer
  to the real levels than either one alone (see [How MC+LNN Works](method.md#beyond-the-record)).

These two wells in Utah were read about once a year. We hid the first 10 years of readings at one and the last 10 years at the other, and
filled them both ways:

![Two wells with 10 years of readings hidden, one before its first reading and one after its last: without imputation the level stays the same, and with imputation it follows the hidden readings](../../static/images/aquiferx/impute-ends.png)

At the first well, the water level was falling, so the first reading is too low for the years before it. At the second, the water level rose
after the last reading, and repeating that reading misses the rise. The neighbors show both changes, so imputation follows them. It is
typically less than 2 ft off the hidden readings, and the repeated readings are 7 to 9 ft off.

Most wells improve less than these two. We ran this test more than 1,100 times, at wells in six regions. The levels were closer with
imputation in 68% of the tests, and the typical error was 7% smaller.

## Limits of the method

The filled values are estimates, so keep these limits in mind:

- **Some wells can't be filled by MC+LNN.** A well needs readings in at least 12 different months, and neighbors that follow it. Without
  them, it keeps the PCHIP curve in all its gaps.
- **MC+LNN knows only what the neighbors show.** If a new pump lowers the water level at one well and not at its neighbors, the filled
  values won't show it.
- **A bad reading can spread.** One wrong reading at a neighbor can show up in the wells it helps to fill, so check your data for bad
  readings first (see [Editing Measurements](../data/editing.md)).
