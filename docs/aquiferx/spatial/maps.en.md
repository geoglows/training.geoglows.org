# Viewing the Maps

This page shows how to open a set of maps from Spatial Analysis, step through its dates, and read the charts that come with it.

## Opening a set of maps

Each run of Spatial Analysis is saved as one set of maps. It is listed in the tree under its aquifer, next to any gap-filling models, or
under the region itself in a single-unit region. Its name is the data type's code and the title, such as `wte_kriging`. Pointing at it
shows its first and last date, the interval, the resolution, the data type, and when it was made. Click it to open the maps, and click it
again to close them. A dot marks the open set. When you open an aquifer again, the set that was last open in it opens again too.

Some aquifers in the Sample Data come with a set made with the defaults (exponential kriging without a nugget, the busiest month, the
default years, and readings held up to 10 years). A set named `wte_kriging` was made from the measurements, and one named
`wte_kriging_mc_lnn` from records filled with Impute Gaps (see [Making Maps from Imputed Data](../imputation/maps.md)).

![The Escalante Valley-Beryl-Enterprise maps in March 1960, with the storage change curve below](../../static/images/aquiferx/map-view.webp)

## What the map shows

The open map colors each cell of the aquifer by its value on the date shown, under the aquifer's outline and the wells. Thin dark lines
are contours, at eight levels evenly spaced across the color scale. Pointing at the map shows the value of the cell under the pointer.

The color scale stays the same for every date in the set, so a color means the same value from one map to the next. It runs from the 2nd
to the 98th percentile of all the cells of all the maps, and the few values beyond those ends take the end colors. For the Escalante maps
that is 5,070 to 5,217 ft. The card at the top right shows the scale with five values. To choose another color ramp, click the data
type's name above it: BGYR (blue, green, yellow, red; the default), Viridis, Plasma, Turbo, Inferno or Blues. The contours also keep the
same levels on every date, so a contour moving across the aquifer from one map to the next shows the water table rising or falling there.

The card also has **Cross Section**, which draws a profile of the maps along a line (see [Cross Sections](cross-sections.md)), and
**Active Wells**. With Active Wells on, the wells with a value on the date shown are green and the rest dark gray, so you can see which
wells each map is based on. For maps made before November 2026, the app works out this list again from the readings. For such maps made
from a model, it then leaves out the years the model added beyond each record.

## Moving through the dates

The bar at the bottom of the map shows the set's title, a play button, a slider and the date shown. Drag the slider to a date, or click
play to step through the maps, two a second, from the date shown to the last. Play stops at the last map and goes back to the first. The
button at the right end of the bar closes the maps.

While a set of maps is open, the well chart, storage change chart and statistics chart in the panel below mark the date shown with a red
dashed line. The line moves as the date changes, and the cross section follows the date too.

## The charts

When you open a set of water level maps, the panel under the map opens on **Storage Change**: the change in the volume of water stored in
the aquifer since the first map (see [Storage Change](storage.md)). A set of water quality maps opens on **Raster Statistics**. The panel
has a tab for each chart that applies: **Water Level** (or the data type's name) when wells are selected, **Storage Change** for water
levels, **Raster Statistics**, and **Cross Section** once you draw a line.

### Raster statistics

The **Raster Statistics** chart sums up the values of the wells on each map, so you can see how the typical value changes over the years.
It starts with one line: the mean of the wells for water levels, and the median for water quality (see
[Water quality maps](#water-quality-maps)). The dashed red line marks the date of the map shown.

![The Raster Statistics of the Escalante maps: the mean of the wells' values on each map](../../static/images/aquiferx/map-stats.webp)

The gear at the top right turns the mean and the median on or off, and three bands that show how much the wells differ: one standard
deviation on either side of the mean, the 25th to the 75th percentile (the middle half of the wells), and the lowest to the highest
value. The bands are wide in most aquifers, because the water table slopes and concentrations differ from place to place. Pointing at the
chart shows the date, the number of wells on that map, and the values of whatever is turned on.

The statistics come from the wells' values on each date, the same values the map was interpolated from, and the number of wells changes
as wells join and leave the maps. On the Escalante maps, the mean falls from 5,140.8 ft in March 1941, over 173 wells, to 5,089.5 ft in
March 1999, over 49. Part of that change comes from which wells were read, because the wells still read in the 1990s are not the wells
read in the 1940s. The storage change curve compares each cell with itself, so it separates the two better.

## Water quality maps

You open maps of a water quality parameter, and move through their dates, in the same way. The colors and contours show a concentration
in place of an elevation. There is no storage change to work out, so the panel opens on Raster Statistics.

![Chloride in the Rio Cobre aquifer, Jamaica, in November 2023, with the wells that have 5 or more samples, and the Raster Statistics chart below](../../static/images/aquiferx/map-quality.webp)

The map shows chloride in the Rio Cobre aquifer in Jamaica in November 2023. Inland, in the north, it is mostly below 30 mg/L. Toward the
coast in the south it is higher, and in the dark red areas it is above 190 mg/L. The samples range from about 1 mg/L to more than
1,000 mg/L, so these maps were made with **Log Interpolation** (see [Running a Spatial Analysis](running.md#spatial)).

The dashed purple line in the chart is the median: half the wells on each map are above it and half below. The chart starts with the
median for water quality because a few wells often have values far above the rest, and they pull the mean up. In November 2023 the median
was 52 mg/L and the mean 105 mg/L, about twice as high.

As with water levels, check how many wells are behind each map before you read a change as a trend. The median falls from 86 mg/L in 2016
to 50 mg/L in 2017, when the number of wells on the map goes from 26 to 59. Many of the added wells are in the north, where chloride is
low.

## Managing maps

Click the three dots next to a set of maps to open its menu:

- **Edit** renames the set, and its file too.
- **Get Info** shows its settings in four parts. **General**: the title, the code, the data type, the aquifer, and when it was made.
  **Temporal**: the first and last dates, the interval, the data source (Measurements, or Imputed Data with the model's code), the
  method, and for Measurements the well settings and the hold. **Spatial**: the method, the resolution, the nested wells (the
  places, the distance, the wells left out and the rule), and the kriging or IDW settings. **Post-Processing**: any truncation or log
  transform.
- **Delete** deletes the set, after you confirm in the tree.

You can open Sample Data maps and read their Get Info, but you can't rename or delete them. Copy the region to My Data to change them, or
to make your own maps next to them.
