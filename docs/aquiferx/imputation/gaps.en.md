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

![An example well: during a 12-year gap the level the maps use misses a drought, and after the last reading it stays flat for 10 years and then ends](../../static/images/aquiferx/gap-one-well.png)

During the gap, the water level fell in a drought and came back up. The curve goes smoothly from the 1978 reading to the 1990 reading, so the
maps from the mid-1980s show a level that is much too high at this well.

The well was read for the last time in 1996. By default, the app goes on using the 1996 reading for 10 more years, which is the flat orange
line, and then leaves the well off the maps. In this example, the real water level keeps falling after 1996, so the maps show it too high in
those years as well.

## What Impute Gaps does

For each well, the app finds the wells in the aquifer whose water levels have followed it most closely, called its **neighbors**. It then uses
the neighbors' readings to estimate the missing levels. The neighbors don't have to be close by. The method is
called **MC+LNN** (see [How MC+LNN Works](method.md)).

This well in the Escalante Valley-Beryl-Enterprise aquifer wasn't read from 1961 to 1971:

![MC+LNN filling the 1961 to 1971 gap of (C-36-16) 3ddc- 1, with the readings of its neighbors below](../../static/images/aquiferx/impute-gap.png)

The dashed line is the PCHIP curve, which crosses the gap in a smooth arc. The blue line is the MC+LNN estimate. It follows the neighbors,
shown at the bottom. The water level falls earlier in the gap than the curve suggests, and it rises and falls every year, as it does when
the well is being read.

The result is a water level for every month, filled in one of three ways:

- **Gaps shorter than 6 months** keep the PCHIP curve, which does well across a short gap.
- **Longer gaps** are filled by MC+LNN.
- **Before the first reading and after the last,** MC+LNN goes up to 10 years, but only if the well has readings in at least 60 different
  months. With fewer, it goes 12 months, and after that the first or last reading is held, as in the maps from Part 4. At Escalante, 52 of the
  213 wells have enough readings for the full 10 years.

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
