# Trend Analysis

A trend analysis shows where groundwater levels are falling, where they are rising, and how fast. It works out a rate of change for every
well in a region and for every aquifer, and colors the map by those rates, from red for the fastest declines to blue for the fastest rises.

To run it, open a region and click **Analyze Trends** at the top right. The map first shows the aquifers in their trend colors. Click an
aquifer to see the trends of its wells. Click the button again to turn the colors off.

Each well's rate, in feet or meters per year, comes from a straight line fitted to its measurements (see
[The trend of a well](#the-trend-of-a-well)). By default the app uses the last 30 years of measurements, and you can choose a shorter or
longer period (see [The trend window](#the-trend-window)). Each aquifer gets the median rate of its wells.

The analysis works on water table elevation only, and with another data type chosen the button is off. The colors stay on when you open
another region, which gets its own, and going Home turns them off.

## Aquifers and wells on the map

Each aquifer or well takes the color of its class (see [The classes](#the-classes)). Because an aquifer gets the median
rate of its wells, a few wells in a deep pumping cone don't decide its color. An aquifer whose wells have no rate in the window is
**Insufficient data**. An aquifer with only one rated well takes its rate from that well.

![The aquifers of the Utah sample colored by their median trend over 30 years, with the legend at the left](../../static/images/aquiferx/trends-aquifers.webp)

A legend at the left of the map says what is colored, **Aquifer Trend (median)** or **Well Trend**. It gives the unit, the limits of the
classes, and how many of the region's aquifers, or of the open aquifer's wells, fall in each class.

## The classes

Each rate falls in one of five classes. The limits are in the region's unit. An aquifer's limits are half a well's, because a whole
aquifer's median moving 1 ft a year is a bigger change than one well doing so.

| Class | Color | Well (ft/yr) | Well (m/yr) | Aquifer (ft/yr) | Aquifer (m/yr) |
|-------|-------|--------------|-------------|-----------------|----------------|
| Extreme Decline | red | below −2 | below −0.6 | below −1 | below −0.3 |
| Decline | orange | −2 to −0.5 | −0.6 to −0.15 | −1 to −0.25 | −0.3 to −0.075 |
| Static | yellow | −0.5 to +0.5 | −0.15 to +0.15 | −0.25 to +0.25 | −0.075 to +0.075 |
| Increase | light blue | +0.5 to +2 | +0.15 to +0.6 | +0.25 to +1 | +0.075 to +0.3 |
| Extreme Increase | blue | above +2 | above +0.6 | above +1 | above +0.3 |
| Insufficient data | near-black | | | | |

A rate exactly on a limit goes to the class nearer zero. For a well, −0.5 ft/yr is Static, and −2 ft/yr is Decline.

## The trend window

While trends are on, **Window** next to the button sets how many years back from today the fit reaches.

![The Analyze Trends button, turned on, with the Window control next to it set to 30 years](../../static/images/aquiferx/trends-window.webp){ width="223" }

It starts at 30 years. **−** and **+** change it by 5 years, from 5 years up to the age of the region's oldest measurement, rounded up to
a multiple of 5. In a region with a shorter record, the window is cut back to that age. Measurements before the window aren't used.

A long window gives the rate over decades and evens out wet and dry spells. A short window shows what the wells are doing now, but a
rate over a few years may only reflect a drought or a wet spell. Comparing two windows tells you whether a decline is steady or recent.
As the window gets shorter, wells not read during it turn to **Insufficient data**. The window always ends today, so a region whose
readings stopped years ago has little or nothing in its short windows.

## On the chart

Turning trends on also checks **Trend Line** in the chart panel. Each selected well then shows its fitted line, dashed and colored by
its class, from the start of the window to today (see [The Time Series Chart](chart.md#trend-line)). If the line runs above a well's
latest readings, the decline has sped up. If it runs below them, the decline has slowed. The line runs on to today even when the
readings stop earlier, so it says nothing about the years after a well's last reading.

![The wells of Escalante Valley-Beryl-Enterprise colored by trend, and the trend lines of two of them on the chart, zoomed to the 30-year window](../../static/images/aquiferx/trends-wells.webp)

## An example

In Escalante Valley-Beryl-Enterprise in the Utah sample, with the window at 30 years in November 2026, the aquifer's median rate is
−1.65 ft/yr, an Extreme Decline. Of the two wells used as examples in these pages, (C-36-16)29daa- 1 falls 2.88 ft a year over 618
readings (Extreme Decline), and (C-35-16)33bcc- 1 falls 1.47 ft a year over 390 readings (Decline), though its readings stop in 2002.
Only 45 of the aquifer's 713 wells have a trend. The rest have no readings two years apart in the last 30 years, so they show as
Insufficient data. With the window at 10 years, (C-36-16)29daa- 1 falls 2.48 ft a year, and (C-35-16)33bcc- 1 has no trend.

## The trend of a well

The app fits a straight line by least squares to a well's measurements inside the trend window, and calculates its slope *m*:

$$
m = \frac{n \sum t_i y_i - \sum t_i \sum y_i}{n \sum t_i^2 - \left(\sum t_i\right)^2}
$$

Here *y*<sub>i</sub> are the *n* water table elevations in the window and *t*<sub>i</sub> are their dates in years, so *m* is in feet or
meters per year, in the region's unit. A well needs measurements in the window at least two years apart to get a trend. Otherwise it is
**Insufficient data**, because two readings a few weeks apart could give a rate of hundreds of feet a year.

Each measurement counts the same in the fit. If a well was read seventy times a year for a decade and twice a year after that, its line
leans on the decade of frequent readings. If a well was read only in summer in its early years and only in winter later, it shows a rise
that is partly just the season. Look at the chart before you read much into one well's rate.

## Reading the result

Red and orange wells across a region point to a decline worth looking into. The colors can't tell you whether the cause is pumping, a
run of dry years or less recharge. Nor can they tell you whether blue wells show recovery, managed recharge or the rebound after a dry
spell. A straight line also hides the shape of a record: a well that fell for twenty years and then recovered can come out Static. The
chart of each well, and the maps and storage curve in Part 5 (see [Storage Change](../spatial/storage.md)), show the detail behind the
colors.
