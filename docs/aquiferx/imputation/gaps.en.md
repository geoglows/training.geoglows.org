# Gaps in Well Records

In Part 4 you made water table maps from the wells' measurements. Those maps depend on well records that are often full of gaps. This page
shows what the gaps do to the maps, and how **Impute Gaps** fills them, so that you can make the maps again from filled records. Impute Gaps
works only on water levels, not on water quality.

Well records have gaps for many reasons. A program measures a set of wells twice a year for a decade, loses its funding, and starts
again years later with other wells. A well goes dry or is replaced. A new monitoring network begins long after the old one stopped. The
records that result are runs of readings with gaps of months to decades between them, and they start and stop at different times.

## What gaps do to the maps

A map for March 1985 needs a water level for March 1985 at each of its wells, and many wells weren't read near that date. When you make
maps from the measurements, the app works out the missing levels from each well's own readings:

- **Between two readings,** it takes the level from the PCHIP curve that joins them on the chart. Across a gap of many years, that curve is
  only a smooth line. If a drought lowered the water level and it recovered before the next reading, the curve doesn't show it, and
  neither do the maps (see [The Time Series Chart](../timeseries/chart.md#what-the-curve-can-tell-you)).
- **Before the first reading and after the last,** there is no curve. The maps use the first or last reading for up to 10 years by
  default. Beyond that, the well is left off, which changes the water table drawn around it (see
  [Running a Spatial Analysis](../spatial/running.md#why-hold-the-readings)).

This example well shows both. The maps miss a drought during the gap, and use the 1996 reading until 2006, while the water level keeps
falling:

![An example well: during a 12-year gap the level the maps use misses a drought, and after the last reading it stays flat for 10 years and then ends](../../static/images/aquiferx/gap-one-well.png)

## What Impute Gaps does

**Impute Gaps** gives each well in an aquifer a value for every month of its record, and for up to 10 years before and after it. It saves
these series together as a model of the aquifer.

Inside a well's record, a gap of less than 6 months keeps the PCHIP curve. A longer gap is filled by MC+LNN, which estimates the well's
level from other wells in the aquifer whose readings rise and fall with its own.

![MC+LNN filling the 1961 to 1971 gap of (C-36-16) 3ddc- 1, with the readings of its neighbors below](../../static/images/aquiferx/impute-gap.png)

This well, (C-36-16) 3ddc- 1, is in the Escalante Valley-Beryl-Enterprise aquifer in the Utah sample. It was not read between March 1961 and
March 1971. The PCHIP curve crosses the gap in a smooth arc (dashed). Twelve of the well's 15 neighbors, the wells whose readings track it
most closely, were read during those years, and MC+LNN carries their ups and downs into the gap. It puts most of the 17 ft decline in the
first half of the decade, where the curve puts it in the second. And the level rises and falls each year, as the well's readings do after
1971.

Before a well's first reading and after its last, MC+LNN goes on estimating the level from the neighbors. If the neighbors keep falling
after the last reading, the estimate falls too, where a held reading would stay flat. There are limits to this:

- A well read in fewer than 60 months gets 12 months of estimates, and after that its first or last reading is held. A well read in fewer
  than 12 months gets no estimates, only the held reading.
- Ten years from the well's record, the values stop, and the well is left off the maps, as it is when the maps are made from the
  measurements. You can change the 10 years when you run Impute Gaps (see [Running an Imputation](running.md#the-options)).

Each run can also test the model on readings it never saw. It hides five years of readings from the middle of each well's record,
fills the well again without them, and compares both MC+LNN and the PCHIP curve with the hidden readings. The chart shows the result for
each well, and Get Info for the aquifer (see [Reading the Results](results.md#the-hidden-readings-check)).

The next pages show [how to run Impute Gaps](running.md), [how the method works](method.md), [how to read the results](results.md), and
[how to make maps from them](maps.md).

## How close the filled values come

You can test a gap-filling method by hiding readings that exist, filling them, and comparing. Two tests did this with a Python copy of
the method. They used every well with at least 8 readings that doesn't share its site with another well, in 51 aquifers of eight
regions: Utah, Oregon and Arizona, and five others in the Caribbean, the Middle East and West Africa.

The first test hid a stretch of 3 months, 6 months, or 1, 2 or 3 years from the middle of each well's record: 16,494 stretches at
4,415 wells. At each hidden reading, it compared MC+LNN with the PCHIP curve across the gap left by the hiding:

| Gap left by the hiding | Stretches | MC+LNN closer | PCHIP closer | Typical miss of MC+LNN, against PCHIP's |
|---|--:|--:|--:|--:|
| under 6 months | 1,319 | 46% | 54% | 8% larger |
| 6 to 12 months | 1,839 | 61% | 39% | 17% smaller |
| 1 to 2 years | 3,201 | 63% | 37% | 23% smaller |
| 2 to 3 years | 3,223 | 59% | 41% | 16% smaller |
| 3 to 5 years | 3,513 | 63% | 37% | 17% smaller |
| over 5 years | 612 | 57% | 43% | 11% smaller |

"Closer" compares the RMSE (root mean square error) of the two methods over a stretch's hidden readings. The typical miss is the median,
over the stretches, of MC+LNN's RMSE divided by PCHIP's. MC+LNN was scored on the 90% of hidden readings it could fill; at the others,
both methods are PCHIP. In gaps under 6 months PCHIP came out a little ahead, which is why Impute Gaps leaves those gaps to PCHIP. From
6 months on, MC+LNN was closer at 57 to 63% of the stretches.

The second test hid the first or the last 3, 5 or 10 years of each record (24,354 stretches at 4,596 wells in 50 of the aquifers) and
compared MC+LNN with the nearest reading held. MC+LNN reached 55 to 58% of the hidden readings, because a well with fewer than 60 months
of readings is extended only 12 months, and one with fewer than 12 not at all. Where it reached, it came closer than the held reading at
53 to 56% of the stretches after the record, with a typical miss 5 to 8% smaller. Before the record it was closer at 59 to 62%, with a
typical miss 10 to 18% smaller. Wells with long records did best. With 120 months of readings or more, MC+LNN was closer at 62% of the
stretches after the record and 69% before it.

The results varied from place to place. In the first test's gaps of more than a year, MC+LNN came closer at 73% of the stretches in
Utah, 65% in Oregon and 52% in Arizona, and in two of the other regions PCHIP came closer more often. The check each run makes gives the
same comparison for your own wells.

The app's MC+LNN leaves out the climate series that the Python version can also use. With 3, 5 or 10 years hidden from the middle of
each record in the second test's wells, the version with soil moisture and the version without were each closer at about half the
stretches, with the same typical miss.

## What MC+LNN can and cannot know

For each well, MC+LNN learns how its level followed its neighbors, the seasons and a steady trend over the months it was read, and
carries that into the gaps. That works well for a well that rises and falls with the wells around it, through wet and dry years and
the pumping season. A change that reaches the well but not its neighbors, such as a new pump nearby or a recharge basin built next to
it, leaves no mark in the neighbors' records, so it doesn't show in the filled values. Where the neighbors themselves were not read,
their records are first filled from the rest of the aquifer, and MC+LNN works from those estimates. Before the first reading and after
the last, MC+LNN drops the trend and follows only the neighbors and the seasons.

### Limits of the method

MC+LNN has four limits to keep in mind.

- **A well needs readings in at least 12 months, and neighbors that track it.** Wells without them keep the PCHIP curve across every gap,
  and their first and last readings are held. In the Escalante Valley-Beryl-Enterprise model, 58 of the 213 wells had fewer than 12 months
  of readings.
- **The series can jump where MC+LNN hands over to PCHIP.** MC+LNN fills a long gap right up to the readings on either side, without
  being shifted to meet them (see [How MC+LNN Works](method.md#the-saved-series)).
- **R² and RMSE are measured at the months with readings.** In those months the neighbors were often read too, so the scores can make
  MC+LNN look better than it does in a long gap, where the neighbors may be estimates themselves. The hidden-readings check tests a long
  gap directly.
- **One neighbor's reading can move the estimate.** A single odd or doubtful reading at a neighbor shows up in the wells it helps fill.
  Check your data for bad readings before you run Impute Gaps (see [Editing Measurements](../data/editing.md)).

Treat the filled values as estimates. Look at the hidden-readings check in Get Info, and look at the chart for the wells that matter
most to you, comparing the filled stretches with the readings on either side.
