# Troubleshooting

Where the app shows a message, the heading quotes its start, so you can use the browser's Find to get to it.

## My Data and backups

### My Data is empty, or a region is missing

My Data is kept by one browser on one computer (see [Sample Data and My Data](../start/my-data.md#my-data)). Another browser, another
computer, or a private window can't see it, and a private window throws away what was added in it when it closes. Clearing the
browser's data for the site also removes it. Use **Restore** to load your latest backup.

The app asks the browser to keep My Data even when disk space runs low, and **Settings** says whether the browser has agreed. A backup is
the only copy that survives clearing the browser's data, so back up after each session of work you wouldn't want to repeat.

### Restore says "This file has no regions in it"

A backup holds one folder per region at the top level of the zip file, each with a `region.json` in it. If you unzip a backup and then
compress the folder it made, you get a zip that holds a folder of region folders, with no region at the top. Open the folder, select the
region folders themselves, and compress those. The same message comes from a zip that isn't a backup at all, such as a zipped shapefile.

### Restore says "This file could not be read as a backup"

The file isn't a zip file, or the download was cut short. Download or copy the backup again.

### Editing, Impute Gaps or Spatial Analysis offers Copy to My Data

Sample Data can't be changed. Anything that would change a region, including saving a model or a set of maps in it, needs a copy in My
Data (see [Sample Data and My Data](../start/my-data.md#sample-data)). Copy the region and carry on in the copy.

### A save fails with "Failed to save"

The rest of the message gives the browser's reason. If it mentions the quota, the browser has no more room for the site. Free up some
disk space, or back up and delete regions, maps and models you no longer need. The **Settings** window (the gear at the top of the panel) shows how much space the site is using.

## Outlines and coordinates

### An outline is refused: "the coordinates are not longitude and latitude"

The GeoJSON file has projected coordinates, such as UTM meters, and doesn't say what system they are in. Zip the layer as a shapefile
with its `.prj` file, or save it in longitude and latitude (WGS 84) from QGIS or ArcGIS, and add it again (see
[Preparing Your Files](../data/preparing-files.md#outlines)).

### An outline is refused: "…which could not be looked up"

The GeoJSON file names its coordinate system, but the app couldn't get the system's definition from epsg.io. Check your internet
connection and try again, or use one of the two formats above.

### Wells land outside the region

The coordinate preview reads *outside region*, or a notice says wells fall outside every aquifer and will be skipped. Check these, in
order:

1. **The columns.** **Edit Column Mapping** in Add Wells, or the Columns panel in Add Measurements, shows which column is used for the
   latitude and which for the longitude. If they are swapped, the wells land far from the region.
2. **The signs.** Longitudes west of Greenwich and latitudes south of the equator are negative. If the file leaves off the minus sign,
   the wells land on the other side of the world.
3. **The coordinate system.** Projected coordinates, such as UTM eastings and northings, need their system chosen in the
   **Coordinate system** menu or by its EPSG code (see [Wells](../data/wells.md#coordinate-systems)).

**Auto-detect** only tries coordinate systems, so it can't fix the first two.

### Wells are skipped because they fall outside every aquifer

With **Assign by location**, a well goes in the aquifer whose outline it falls inside, and a well inside none is skipped. If the wells
are where they should be, the aquifer outlines don't cover them. Add an aquifer for those wells, or give the file an Aquifer ID column
and choose **Use aquifer_id column from CSV**, which places each well by its ID wherever it is.

### Save Wells or Save Measurements stays off: wells inside more than one aquifer outline

Some of the wells are inside two aquifer outlines, so the app can't tell which aquifer they belong to. Click **Download the list of
wells (CSV)** in the notice to see which wells they are, and add them from a wells file with an Aquifer ID column (see
[Wells](../data/wells.md#wells-inside-two-aquifer-outlines)).

## Tables

### The importer finds one column, or splits the columns in odd places

The app tells commas, tabs and semicolons apart by looking at the first line of the file, which must be the header row. A title or note
above the header confuses it, and so does a separator it doesn't read, such as `|`. Delete any lines above the header, and save the
table from your spreadsheet as CSV.

### Values are skipped as "not a number"

Values such as `<0.05`, `ND` or `dry` aren't numbers. The summary after saving counts them and shows a few. Write decimals with a point,
unless the file is separated by semicolons, and decide how to record results below a detection limit before importing (see
[Preparing Your Files](../data/preparing-files.md#measurements)).

### The dates come out wrong

A date such as `03/04/2020` could be March 4 or April 3. The importer reads a file of such dates as day first if one of them has a first
number over 12, or if they are written with points. So a file that puts the day first can still be read month first. Check
**Date Format** in the Columns panel before saving. If measurements were already saved with the wrong dates, import the file again with
the right format and **Replace all**, as long as the file holds all of the region's measurements of those types (see
[Measurements](../data/measurements.md#measurements-already-in-the-region)).

### Dates that "can't be read" or "could not be read"

Before saving, a notice in the Columns panel counts the dates the chosen **Date Format** can't read, and their rows are skipped. The
summary after saving counts them again. A date in another order, such as `2024-01-15` under DD/MM/YYYY, needs the right format chosen. A
date with a month name, such as `15-Jan-2024`, needs the month written as a number. A date with a day the month doesn't have, such as
`31.04.2024`, needs fixing. The **Download the details, row by row (CSV)** button lists each skipped row with its row number in the file (see
[Measurements](../data/measurements.md#saving) and [Preparing Your Files](../data/preparing-files.md#dates)).

### "No measurements match existing wells. Import cannot proceed."

Each row's well ID, or its name if you chose to match by name, must be the same as that of a well already in the region. Compare a few IDs in the file with the region's. To see a well's ID, point at it on the map. A spreadsheet that opened the file may have
changed the IDs, dropping the leading zeros of `0123` or turning a long number such as `373236113111401` into `3.73236E+14`. Keep the
IDs as text in the spreadsheet. If the wells aren't in the region yet, add them first. If the file holds both the wells and their measurements, you can check
**File includes both well locations and measurements** instead, and the app adds them (see
[Measurements](../data/measurements.md#columns)).

### Depths to water are skipped: the well has no ground surface elevation

To turn a depth into an elevation, the app needs the well's ground surface elevation. Add the wells with their elevations, or let the
elevation lookup fill them in, before importing the depths (see [Wells](../data/wells.md#ground-surface-elevation)). For wells already in
the region without one, click the three dots beside the region in the tree and choose **Look up missing elevations**, or add a wells file that has their elevations with
**Append**. Then add the file of depths again with **Add new only**, which adds the depths skipped before and leaves the rest as they are.

### A unit warning appears under a data column

The column name gives a unit that differs from the catalog's unit for that parameter, such as `Arsenic (mg/L)` where the catalog uses
µg/L. The app doesn't convert the units in your files, so convert the values before importing (see
[Water Quality](../data/water-quality.md#the-catalog)).

## Downloads

### USGS or Water Quality Portal is not offered

Both cover the United States only, and the importers offer them when the region's center is in the United States.

### "Max retries exceeded — you may be rate-limited"

Without an API key, the USGS service answers only 30 requests an hour. Get a free key with **Get a free key**, paste it in **API Key**,
and download again (see [Wells](../data/wells.md#downloading-wells-from-the-usgs)).

### "USGS request timed out"

The USGS service didn't answer in time, three times in a row. Try again later, or set **Download Scope** to **Selected Aquifer**.

### "This area contains more than … USGS wells — too many to download at once"

Set **Download Scope** to **Selected Aquifer** and download each aquifer in turn.

### "No USGS site IDs found"

The **USGS Levels** source in Add Measurements downloads water levels only for wells whose IDs are USGS site numbers, with or without the `USGS-` prefix, or IDs of another
agency in the same form. Add the wells with a [USGS well download](../data/wells.md#downloading-wells-from-the-usgs) first.

### USGS water levels are dropped for wells without an elevation

The USGS reports depth to water, and the app converts it using each well's ground surface elevation. The **Data Quality Report** counts
the records of wells without one. Give those wells an elevation as described
[above](#depths-to-water-are-skipped-the-well-has-no-ground-surface-elevation), and download again.

### "This query matches … results — too large to download at once"

The Water Quality Portal download stops above 250,000 results. Shorten the dates, pick fewer parameters, or set the scope to one aquifer.

### "WQP request failed after retries"

The portal didn't answer. Check your connection, try again later, or narrow the query as above.

### Fewer Water Quality Portal results than the estimate

The **Estimate** button counts the whole rectangle around the region, but the download keeps only sites inside the aquifer outlines. The cleanup
then drops results that aren't numbers (such as those below a detection limit), results for the wrong sample fraction, and results in
units it can't convert with certainty. The **WQP cleanup** note counts each kind (see
[Water Quality](../data/water-quality.md#downloading-from-the-water-quality-portal)).

### The elevation lookup failed

The panel reads *The lookup failed*, with the reason, and wells saved now get no elevation. The lookup needs an internet connection.
Click **Try again** and wait until it finishes before you click **Save Wells**. If you already saved, click the three dots
beside the region in the tree and choose **Look up missing elevations**.

## Trends and the chart

### Analyze Trends is grayed out

Trends are rates of a water level. Choose **Water Table Elevation** in the panel's **Data type** list.

### Wells show Insufficient data

A well needs readings in the trend window at least two years apart. The window always ends today, so make it longer with **+** (see
[Trend Analysis](../timeseries/trends.md#the-trend-window)).

### The chart draws straight lines between readings

Either **PCHIP** is unchecked, or more than 25 wells are selected, in which case the chart joins the readings with straight lines to stay
quick.

## Gap filling and maps

### Impute Gaps is not at the top right

The button appears once an aquifer is open, with **Water Table Elevation** as the data type.

### Next stays off in the first step of a wizard

No wells qualify: the line under **Min Observations / Well** and **Min Time Span / Well** counts none. Lower those two settings. In
Spatial Analysis, Next also stays off while **Start Year** is after **End Year**.

### The title reads *Name already exists*

The aquifer already has a model, or a set of maps of that data type, with that title. Give the new one a different title.

### A model is struck through and marked *older method*

It was made before November 2026 with a method Impute Gaps no longer uses, and it can't be opened. Delete it and run Impute Gaps again
(see [Reading the Results](../imputation/results.md#managing-models)). Maps made from it keep working.

### A well reads *PCHIP and held readings only*

MC+LNN needs a well with readings in at least 12 months, and neighbors that track it. Pointing at the band shows the reason for that well
(see [Gaps in Well Records](../imputation/gaps.md#limits-of-the-method)).

### Spatial Analysis fails: "Every timestep came out empty"

No well has a value on any map date. Check that the years cover the wells' readings, and lower the well settings.

### Log Interpolation can't be checked

Some of the values are zero or below, and the logarithm of those doesn't exist.

### A map has a spot of high or low values around one well

Without a nugget, kriging passes through every well's value. So one reading far from the readings of the wells around it shows up as a
spot on that date's map. Select the well, look at its record on the chart, and check the reading with **View/Edit** (see
[Editing Measurements](../data/editing.md#the-measurement-table)).

### The storage curve jumps in one year

Wells joining or leaving the maps move the surface even though the water hasn't moved. Turn on **Active Wells** and step across the jump
to see which wells changed (see [Storage Change](../spatial/storage.md#reading-the-curve) and the
[East Side case study](../case-studies/east-side.md#a-step-that-is-not-water)).

### The cross section has a gap

The line runs outside the aquifer's outline there, where the maps have no cells.

### The cross section reads *Ground surface unavailable*

The ground surface is read from elevation tiles over the internet. Check your connection, then uncheck **GSE** and check it again to read
it once more.
