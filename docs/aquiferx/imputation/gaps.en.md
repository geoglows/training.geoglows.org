# Gaps in Well Records

Few wells are read regularly for decades. Many go unread for years at a time, and many others are read for a while and then dropped. In
Escalante Valley-Beryl-Enterprise, the example aquifer in Part 4, 94 of the 213 wells on the maps have a gap of more than 5 years, and 164
were read for the last time before 1990.

The maps in Part 4 take each well's water level from the PCHIP curve, the smooth curve through the well's readings (see
[The Time Series Chart](../timeseries/chart.md#the-curve-between-measurements)). Across a gap of several years, the curve can't show what the
water level did. **Impute Gaps** fills the long gaps from the readings of other wells in the aquifer, and you can then make the maps again
from the filled records. It works only on water levels, not on water quality.

## What gaps do to the maps

For every map, the app reads each well's level off its PCHIP curve on the date of the map. This causes two problems:

- **In a long gap,** the curve runs smoothly from the last reading before the gap to the first reading after it. If there was a drought in
  between, the maps miss it.
- **Before the first reading and after the last,** there is no curve. The app holds the first or last reading, using the same level for up to
  10 years, and then leaves the well off the maps.

This example well shows both. The maps miss a drought during the gap, and after 1996 they use the last reading while the water level keeps
falling:

![An example well: during a 12-year gap the level the maps use misses a drought, and after the last reading it stays flat for 10 years and then ends](../../static/images/aquiferx/gap-one-well.png)

## What Impute Gaps does

**Impute Gaps** fills the gaps in a well's record from other wells in the same aquifer. While one well wasn't being read, others often
were, and wells in the same aquifer tend to rise and fall together. For each well, the app finds the wells that follow it most closely,
called its **neighbors**, and uses their readings to estimate the missing levels. The neighbors don't have to be close by. The method is
called **MC+LNN** (see [How MC+LNN Works](method.md)).

This well in the Escalante Valley-Beryl-Enterprise aquifer wasn't read from 1961 to 1971:

![MC+LNN filling the 1961 to 1971 gap of (C-36-16) 3ddc- 1, with the readings of its neighbors below](../../static/images/aquiferx/impute-gap.png)

The dashed line is the PCHIP curve, which crosses the gap in a smooth arc. The blue line is the MC+LNN estimate. It follows the neighbors,
shown at the bottom. The water level falls earlier in the gap than the curve suggests, and it rises and falls every year, as it does when
the well is being read.

The result is a water level for every month, filled in one of three ways:

- **Gaps shorter than 6 months** keep the PCHIP curve, which does well across a short gap.
- **Longer gaps** are filled by MC+LNN.
- **Before the first reading and after the last,** MC+LNN continues for up to 10 years. If a well has readings in fewer than 60 months, it
  continues for only 12 months, and the first or last reading is held for the rest.

## How close the filled values come

The method was tested by hiding real readings, filling the gaps, and comparing the filled values with the hidden readings. The test used
more than 4,400 wells in 51 aquifers. This table compares MC+LNN with the PCHIP curve:

| Length of the gap | MC+LNN was closer in | Typical error, compared with PCHIP |
|---|:-:|:-:|
| Under 6 months | 46% of the tests | 8% larger |
| 6 to 12 months | 61% | 17% smaller |
| 1 to 2 years | 63% | 23% smaller |
| 2 to 3 years | 59% | 16% smaller |
| 3 to 5 years | 63% | 17% smaller |
| Over 5 years | 57% | 11% smaller |

MC+LNN did better in gaps of 6 months or more, so the app leaves the shorter ones to PCHIP. A second test hid the first or last years of
each record. There, MC+LNN was closer than holding the first or last reading in 53 to 62% of the tests.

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
