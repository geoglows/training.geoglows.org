# Preparing Your Files

A region in Aquifer Analyst is built from four kinds of file: an outline of the region, outlines of the aquifers in it, a table of
wells, and tables of measurements. In the United States you can also download wells and measurements from the USGS and the Water
Quality Portal (see [Wells](wells.md), [Measurements](measurements.md) and [Water Quality](water-quality.md)).

Your files can use any column names. Each importer guesses which column holds each field, shows its guess, and lets you change it.

## How the files fit together

The region outline marks the study area. The aquifer outlines divide it into the aquifers you want to map and analyze separately. Each
well belongs to one aquifer. Each measurement is a dated value at one well, of one data type, such as a water table elevation or a
nitrate concentration. The picture shows all four for Monterey County, one of the [practice regions](#practice-files).

![The Monterey County practice region: its outline, nine aquifers, their wells, and the water levels of one well](../../static/images/aquiferx/files-map.png)

A single-unit region has no aquifer outlines, and its wells go straight into the region (see
[Regions and Aquifers](regions-aquifers.md#single-unit-or-with-aquifers)).

Two columns link the tables to the outlines and to each other. A well's **Aquifer ID** says which aquifer it is in, and a measurement's
**Well ID** says which well it belongs to. The next picture shows a few rows of each file and draws these links between them.

![The four files of a region, a few rows of each, and the columns that link them](../../static/images/aquiferx/files-links.png)

The wells file can leave out the **Aquifer ID** column. The app then puts each well in the aquifer whose outline it falls inside. The
measurements file can leave out the **Well ID** column. The app then matches each row to a well by its name or coordinates, and makes a
new well when none matches.

## Practice files

[aquifer-analyst-practice.zip](../../static/files/aquiferx/aquifer-analyst-practice.zip) holds the files used for the pictures in Part 2.
They make two regions in California from public data. Neither region is in the Sample Data.

- **Monterey County** has nine aquifers. Its files hold the county outline from the US Census Bureau, the outlines of the nine
  groundwater basins and subbasins in California DWR's Bulletin 118 that lie wholly inside the county, 363 DWR monitoring wells with
  their ground surface elevations (and depths for 325 of them), and 70,268 water levels from 1916 to 2026. DWR has no monitoring wells
  in one of the nine aquifers, Lockwood Valley, so it has no wells here.
- **Pajaro Valley** is a single-unit region. Its files hold the outline of the Pajaro Valley subbasin and 1,564 water quality samples
  from 161 wells, 1971 to 2023, from the Water Quality Portal. Each row gives the well's ID, name, location and, for 103 of the wells,
  depth. The import makes the wells from these rows.

Both regions have nested wells, several wells at one place at different depths (see [Wells at one place](#wells-at-one-place)). The
README.txt in the zip says where each file comes from.

To make the regions yourself, download the zip and unzip it. Then add the files in the order of Part 2: the outlines as shown in
[Regions and Aquifers](regions-aquifers.md), the wells file in [Wells](wells.md), and the water levels and water quality samples in
[Measurements](measurements.md). Each of these pages uses the practice files in its pictures.

## Outlines

Region and aquifer outlines are polygons, in one of two formats:

- **GeoJSON** (`.geojson` or `.json`), whose shapes are Polygons or MultiPolygons
- **a zipped shapefile** (`.zip`) with the `.shp`, `.shx` and `.dbf` files, plus the `.prj` file that gives the shapefile's
  coordinate system

A region file can hold several shapes, such as a mainland and its islands, and the region is all of them together. An aquifer file has
one shape per aquifer, with an attribute for the aquifer's name and, if you have one, an attribute for its ID.

A GeoJSON file is normally in latitude and longitude. A shapefile can be in any coordinate system, and the app converts it using the
`.prj` file. If the app can't tell what system a file is in, it says so. Zip the outline as a shapefile with its `.prj`, or save it in
latitude and longitude in your GIS software, and import it again.

## Units

Each region uses either feet or meters for lengths. You choose when you create the region, and you can change it only until the region
has wells. Ground surface elevations and water table elevations in your files must be in that unit. Elevations the app looks up or
downloads are converted to it.

## Tables

Wells and measurements come as CSV files: plain text, one row per line, with a header row that names the columns. The columns can be
separated by commas, tabs or semicolons. To save a CSV file from Excel, use **Save As** and pick **CSV UTF-8**.

If your spreadsheet writes decimals with a comma, as in `12,5`, it saves CSV files with semicolons between the columns. The app reads
these files as they are.

### Wells

A wells file has one row per well. It needs columns for the well ID, latitude and longitude. Include the other columns if you have
them. The last column of the table says what the app does with each one.

| Column | Needed | What the app uses it for |
|--------|--------|--------------------------|
| Well ID | yes | Tells the wells apart. Each ID must be unique within the region |
| Well name | no | Map labels, the chart's title and legend, and the well search. The ID is used if there is none |
| Latitude | yes | The well's place on the map. Or the northing (Y) in a projected system |
| Longitude | yes | The well's place on the map. Or the easting (X) in a projected system |
| Ground surface elevation | no | The GSE line on the chart, and turning depth to water into water table elevation when you import measurements. In the region's unit, negative below sea level. For a blank or 0, the app looks one up, which can be off by several meters |
| Well depth | no | How deep the finished well goes, in the region's unit. Shown when you point at a well, and in the list of wells at one place. When a map keeps one well at a place, it can keep the shallowest or the deepest |
| Aquifer ID | no | Puts the well in its aquifer. Without it, the app uses the aquifer outline the well falls inside |

```
Well ID,Well Name,Latitude,Longitude,GSE,Well Depth,Aquifer ID
367886N1216748W001,13783,36.7886,-121.67483,137,192,3-004.09
367386N1216740W001,901,36.73863,-121.67404,94,385,3-004.02
360137N1208920W001,189,36.0137,-120.89202,478.8,,3-004.05
```

DWR has no depth for the third well, so its Well Depth is blank. Any column that isn't needed can be left blank like this.

If your coordinates are in a projected system, such as UTM, the importer finds the system by itself (see
[Wells](wells.md#coordinate-systems)).

### Measurements

Each row of a measurements file has a date, a value, and something that says which well the value belongs to: a well ID, a well name,
or coordinates. The app matches the row to a well in the region, or makes a new well from the name and coordinates.

| Column | Needed | What the app uses it for |
|--------|--------|--------------------------|
| Date | yes | When the measurement was taken (see [Dates](#dates)) |
| Value | yes, one or more | The measurements. Each value column is one data type, such as water level or nitrate |
| Well ID | one of these three | Finds the well with that ID in the region |
| Well name | | Finds a well by name, or names a new well |
| Latitude and longitude | | Finds the well at that spot, or places a new well there |
| Well depth | no | The depth of a new well the import makes |
| Aquifer ID | no | Puts a new well in its aquifer |

The values can be laid out in two ways. In **long form**, each row holds one measurement:

```
Well ID,Date,WTE (ft)
367886N1216748W001,1960-12-08,23.3
367886N1216748W001,1961-12-11,22.7
367886N1216748W001,1962-12-14,22.1
```

In **wide form**, each row is one sample, with a column for each thing measured. Water quality data often comes this way:

```
Well ID,Station,Latitude,Longitude,Well Depth,Date,pH,Temperature (deg C),Specific Conductance (uS/cm),TDS (mg/L),Chloride (mg/L),Nitrate (mg/L as N)
USGS-365709121500401,011S001E23N001M,36.9525833,-121.8345,200,2013-02-05,7.2,17,210,147,10.7,0.458
USGS-365709121500401,011S001E23N001M,36.9525833,-121.8345,200,2018-04-04,7,17.5,233,177,12.1,0.497
USGS-365722121441601,011S002E22P001M,36.9562222,-121.7378056,300,2013-02-06,7.7,17,538,313,28.1,0.077
```

These rows also give each well's name (Station), coordinates and depth. The app uses them to find each well in the region, or to make
it when the region doesn't have it yet, so one file brings in both the wells and their measurements. A long-form file can carry these
columns too.

The importer offers each column it has not used for the well or the date as a data column, and suggests what it holds: water level, one
of the standard water quality parameters, or a new type of your own (see [Measurements](measurements.md#data-columns)). A unit in
parentheses after the column name, as in `TDS (mg/L)`, helps it check that the values are in the unit the app expects.

**Water levels** are water table elevations, in the region's unit, measured from the same datum as the ground surface elevations. If
your file has depth to water below the ground instead, the importer can convert it using each well's ground surface elevation.

**Water quality values** must be in the unit the app uses for that parameter, which the [catalog](water-quality.md#the-catalog) lists.
Convert them before importing if they are not: for example, arsenic from mg/L to µg/L, or nitrate as the ion to nitrate as N.

**Values that are not numbers**, such as `<0.05`, `ND` or `dry`, are skipped. The summary after the import says how many were skipped
and shows a few. If results below a detection limit matter to your work, decide how to record them and enter numbers before importing.
Write decimals with a point, unless the file is separated by semicolons (see [Tables](#tables)).

### Dates

Every date needs a day, a month and a year, in the same order all through the file. The importer reads three orders:

| Format | Examples |
|--------|----------|
| YYYY-MM-DD | `2024-01-15`, `2024/1/15` |
| MM/DD/YYYY | `01/15/2024`, `1/15/2024` |
| DD/MM/YYYY | `15/01/2024`, `15.01.2024`, `15-1-2024` |

A two-digit year from `50` to `99` is read as 1950 to 1999, and from `00` to `49` as 2000 to 2049. A time after the date is dropped, so
two readings of one well on the same day are [duplicates](measurements.md#duplicates).

The importer guesses the order from the dates in the file. A date such as `03/04/2020` could be March 4 or April 3, so check the
**Date Format** the importer picked before you save, and change it if it is wrong.

Rows with a date the importer can't read, such as `15-Jan-2024`, are skipped, and the importer tells you how many. Change month names to
numbers before importing.

### Wells at one place

Nested wells are wells at different depths in one borehole, or a few feet apart. Each one measures the water at its own depth. The app
keeps every well, so you can plot nested wells side by side (see [Exploring a Region](../start/exploring.md#nested-wells)). A water
table map can use only one of them, so Spatial Analysis keeps one well at each place when it makes a map (see
[Wells at One Place](../spatial/places.md)). To map wells at different depths separately, make each depth its own aquifer (see
[Regions and Aquifers](regions-aquifers.md#aquifers-at-different-depths)).
