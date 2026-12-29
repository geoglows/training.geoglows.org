# Viewing the Maps

This page shows how to open a set of maps from Spatial Analysis, step through its dates, and read the charts that come with it.

## Opening a set of maps

A set of maps shows how the water table, or the concentration of a water quality parameter, changed across an aquifer over the years. Each
run of Spatial Analysis makes one set, with a map for each date.

To open a set, click it in the region tree, where it is listed under its aquifer. In a single-unit region, it is listed under the region.
The map for the first date appears over the aquifer, with a slider at the bottom for moving to the other dates, and a chart opens under the
map. Click the set again to close it.

If you haven't made any maps yet, open a set from the Sample Data: in the Utah region, click **Escalante Valley-Beryl-Enterprise**, then
**wte_kriging**. The picture shows this set with the slider moved to March 1960:

![The Escalante Valley-Beryl-Enterprise maps in March 1960, with the storage change curve below](../../static/images/aquiferx/map-view.webp)

## What the map shows

The colors show the value at each place in the aquifer on one date. In the picture above, that is the elevation of the water table: highest
where the map is red, in the south, and lowest where it is blue, in the northeast. The legend at the top right gives the values for the
colors. The dark lines are contours: the value is the same all along a line. To read the value at one spot, point at it.

A color means the same value on every date, so you can compare the maps as you move through the years. In the middle of the Escalante
aquifer, the map turns from yellow-green in 1941 to dark blue in 1999, because the water table there fell by about 80 ft.

The two buttons under the legend tell you more about the map:

- **Active Wells** shows which wells the map is based on. Click it, and the wells used for the date shown turn green and the rest turn gray.
  Escalante has 713 wells, but the March 1960 map uses only 175 of them. Most of the others have fewer than 5 readings, or readings over
  less than 5 years. Some were last read more than 10 years before that date, or first read more than 10 years after it. You set these
  limits when you run Spatial Analysis (see [Which wells](running.md#which-wells)). The farther a place is from the green wells, the less
  certain the map is there.
- **Cross Section** lets you draw a line across the aquifer and see the water table along it (see [Cross Sections](cross-sections.md)).

To change the colors, click the name at the top of the legend and choose another color scale.

## Moving through the dates

Use the bar at the bottom of the map to move through the dates. Drag the slider to a date, or click the play button to watch the maps change
over time. A red dashed line on the chart below moves with the date, so you can match the map to the curve.

## The charts

The charts under the map sum up the whole aquifer. A set of water level maps opens with **Storage Change**, which shows how much water the
aquifer has gained or lost since the first map (see [Storage Change](storage.md)). The tab next to it, **Raster Statistics**, shows the
typical value at the wells. If you select a well, its own chart opens in another tab.

### Raster statistics

For water levels, the **Raster Statistics** chart shows the mean of the wells on each map. At Escalante, it falls by about 50 ft from 1941 to
1999:

![The Raster Statistics of the Escalante maps: the mean of the wells' values on each map](../../static/images/aquiferx/map-stats.webp)

Some of a change like this can come from the wells and not the water. The 1941 map has 173 wells and the 1999 map has 49, and only 26 wells
are on both. To see what happened to the aquifer as a whole, use the Storage Change chart, which compares the same places from one map to
the next.

To see how much the wells differ from each other, click the gear and turn on one of the bands, such as **25th to 75th percentile**, which
covers the middle half of the wells. Point at the chart to see the values for a date and the number of wells.

## Water quality maps

Maps of a water quality parameter work the same way, but the colors show a concentration. These are the maps of chloride in the Rio Cobre
aquifer in Jamaica, with the slider at November 2023:

![Chloride in the Rio Cobre aquifer, Jamaica, in November 2023, with the wells that have 5 or more samples, and the Raster Statistics chart below](../../static/images/aquiferx/map-quality.webp)

Chloride is low inland, in the north, and higher toward the coast in the south. In the dark red areas it is above 190 mg/L.

Storage change applies only to water levels, so the chart below the map is Raster Statistics. For water quality it shows the median: half
the wells are above it and half below. A few wells with very high values can pull the mean far up, and they have little effect on the
median. In November 2023 the mean was 105 mg/L and the median 52 mg/L.

Check how many wells are behind the maps before you read a change as a trend. Here the median drops from 86 mg/L in 2016 to 50 mg/L in
2017, but the number of wells more than doubles, from 26 to 59. Many of the added wells are in the north, where chloride is low.

## Managing maps

Click the three dots next to a set of maps in the region tree to open its menu:

- **Edit** renames the set.
- **Get Info** shows how the maps were made: the dates, the data, and the settings chosen in Spatial Analysis.
- **Delete** deletes the set, after you confirm.

Maps in the Sample Data can't be renamed or deleted. To change them, or to add maps of your own, copy the region to My Data first.
