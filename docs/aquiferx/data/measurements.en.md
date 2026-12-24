# Measurements

Measurements are the dated values recorded at each well, such as water levels or nitrate concentrations. This page shows how to import
them from a file, and how to download water levels from the USGS if the region is in the United States.

Before you add measurements, set up the region and its aquifers (see [Regions and Aquifers](regions-aquifers.md)) and add its wells (see
[Wells](wells.md)). You can skip adding the wells if your file has both wells and measurements in it, as water quality files often do.
Each row then needs the well's coordinates, and the app adds the wells as it imports the measurements.

To start, open the Add Data window, choose the region, and click **Add Measurements** on the **Measurements** card. The window offers up
to three sources:

- **Upload CSV**, for your own files
- **USGS Levels**, water levels for the USGS wells in a region in the United States
- **Water Quality (WQP)**, water quality results from the Water Quality Portal, in a region in the United States. The
  [Water Quality](water-quality.md#downloading-from-the-water-quality-portal) page covers it.

![The top of the Add Measurements window, with a file of water levels chosen](../../static/images/aquiferx/meas-top.webp){ width="704" }

## Uploading a measurements file

In a region with more than one aquifer, choose the **Aquifer Assignment** first. **Look up from wells**, the default, gives each
measurement the aquifer of its well, and you almost always want it. The other two choices put every measurement in one aquifer, or take
the aquifer from a column in the file.

Then click **Choose File** and pick the CSV file. The app reads the file and works out which columns hold the wells, the dates and the
measurements. More settings then appear under the file name, showing what it found. Check them, and change anything the app got wrong,
before you click **Save Measurements**. The sections below cover the settings one at a time.

### Columns

In the **Columns** panel, choose which column of your file holds each item. The app fills in its best guess from the column names, and you
can change any of them. The items with a red star are required.

Most measurements files are for wells that are already in the region. For these, leave **File includes both well locations and
measurements** unchecked. You then choose only two columns here: one that says which well each row is for, and the date. Use **Match wells by** to
say whether your file identifies the wells by ID or by name. (This choice doesn't appear if the region's wells have no names.)

![The Columns panel for a file with measurements only](../../static/images/aquiferx/meas-columns-ids.webp){ width="644" }

If your file has measurements for a well that isn't in the region, the app can't import them, because it has no well to attach them to. A
yellow warning says how many measurements this affects and names some of the wells. You can go ahead and save the rest. To import them
all, close the window, add the missing wells (see [Wells](wells.md)), and choose the measurements file again.

Some files hold both the wells and their measurements, as water quality files often do. Each row has the well's location and usually its
ID or name, along with the date and the measured values (see the [example](water-quality.md#importing-from-a-file)). For a file like this, check **File includes both well locations and
measurements**. The app then adds any wells that aren't in the region yet, and imports the measurements for all of them.

For this case, choose the latitude and longitude columns, and the well ID, name and depth columns if the file has them. The picture shows
the practice file of water quality samples, which has all five.

![The Columns panel for a file with well locations and measurements](../../static/images/aquiferx/meas-columns-wells.webp){ width="644" }

In both cases, check that **Date Format** matches the dates in your file (see [Preparing Your Files](preparing-files.md#dates)). If some
dates can't be read in that format, a notice says how many and shows a few, and their rows are skipped.

### How rows find their wells

When the file includes well locations, some of its wells may already be in the region. The **Well matching** panel works out which ones are,
and which are new. For each well in the file, it tries these in order:

1. **By ID.** The well ID is the same as the ID of a well in the region. A USGS site number matches with or without its `USGS-` prefix.
2. **By name.** The name is the same as a well's name, ignoring capitals, spaces and punctuation.
3. **By proximity.** The coordinates are within the **Proximity threshold** of a well, 100 m unless you change it. The nearest well
   wins.
4. **New.** The coordinates match no well, so a new well is made at that spot.
5. **Unmatched.** No ID or name matches, and the row has no coordinates. These rows are skipped.

The coordinates go through the same **Coordinate system** picker as in [Add Wells](wells.md#coordinate-systems). The counts along the
bottom show how the wells were matched. After you change the threshold or the coordinate system, click **Re-match** to run the matching
again.

![Matching the wells in a file to the region's wells](../../static/images/aquiferx/meas-matching.webp){ width="644" }

Check the proximity matches, since two wells can stand close together. Click **Review proximity matches** to list each one with its distance.
The **Reject** button turns a match into a new well.

A new well keeps the well ID from the file. If the file has no ID, the app makes one that starts with `aqx-`, from the well's name and
location. For example, a well named 011S001E23N001M at 36.9526° N, 121.8345° W becomes `aqx-011s001e23n001m-36.95N121.83W`. The new
well's depth comes from the **Well depth** column if the file has one (see [Wells](wells.md#well-depth)), and its ground surface
elevation is looked up as for [uploaded wells](wells.md#ground-surface-elevation). In a region with aquifers, it goes in the aquifer it
falls inside. If it falls inside no aquifer, the well isn't made and its rows are skipped.

If a new well is inside two aquifer outlines, the app can't tell which aquifer it belongs to. A red notice in the **Well matching** panel
says how many wells have this problem, and you can't save until it is fixed. Click **Download the list of wells (CSV)** in the notice to
see which wells they are. Add those wells first, from a wells file with an Aquifer ID column (see
[Wells](wells.md#wells-inside-two-aquifer-outlines)), and then choose the measurements file again.

### Data columns

The **Map data columns** panel is for the measurements themselves. It lists the columns of your file that hold the measured values, such as
water levels or nitrate. For each one, choose the type of data it holds.

![The data columns of a water quality file, each matched to a data type](../../static/images/aquiferx/meas-datacolumns.webp){ width="644" }

The app picks a type for each column it recognizes, from the column's name. For example, it picks **Water Table Elevation** for a column
named `Water Level`, and **Nitrate** for one named `NO3`. Check each choice, and change any that are wrong.

If the app doesn't recognize a column, it leaves the column unchecked, and the column isn't imported. This is what you want for a column
that isn't a measurement, such as notes. If it is a measurement, check its box and choose its type from the list. If the type isn't in the
list, choose **+ New custom type** and give it a code, name and unit (see [Water Quality](water-quality.md#custom-data-types)).

The unit for each type is shown at the right. Where it comes from depends on the type:

- **Water table elevation** uses the region's length unit, feet or meters, which you chose when you created the region.
- **Water quality parameters** such as nitrate use the unit set in the app's catalog. To see the catalog, click **View Catalog**.
- **Custom types** use the unit you gave when you created the type.

The app doesn't convert units, so the values in your file need to be in the unit shown. If the column's name includes a different unit, as
in `Nitrate (ug/L)`, a warning appears under it. Convert the values in your file before you import them.

**Depth to water.** Water levels are often recorded as the depth from the ground down to the water, but the app stores them as elevations.
If your file has depths, choose **Water Table Elevation** for that column and check the box under the list that says the values are depths.
The app then subtracts each depth from the well's ground surface elevation. If a well has no ground surface elevation, its depths are
skipped, and the summary after saving says how many.

### Duplicates

If the file has more than one row for a well on the same date, a notice says how many. Choose what to keep: **Average duplicates** (the
default), **Keep maximum** or **Keep all**. After saving, you can download a list of these rows (see
[Saving](#saving)).

![More than one water level on the same date at some wells](../../static/images/aquiferx/meas-duplicates.webp){ width="644" }

In the Monterey County water levels, 69 well-dates have two or three readings, taken at different times of day. At 54 of them the
readings are equal, and at 14 of the other 15 they differ by 0.05 ft or less. The last pair is 2.29 ft apart and worth a look. The
downloaded list gives its rows in the file.

### Measurements already in the region

If the region already has measurements of a type in the file, the window asks what to do with them. A measurement counts as the same
one if it is for the same well on the same date.

- **Add new only**, the default, keeps what is there and skips measurements the region already has.
- **Add and update** adds the new ones and overwrites the values of the ones it already has.
- **Replace all** deletes the region's measurements of those types and keeps only this import. The app asks you to confirm.

### Saving

![The summary after saving](../../static/images/aquiferx/data-levels-done.webp){ align=right width="480" }

Once your choices are complete, click **Save Measurements**. The app saves the measurements, along with any new wells and custom types. It
then shows a summary of what was imported: how many wells were added or matched, and how many measurements were saved for each data type.

Some rows of your file may not have been imported as they were. For example, a row is skipped if its date can't be read, its value isn't
a number, or its well isn't in the region. Two rows for the same well and date may have been averaged. The summary counts these rows and
gives the reason.

To see exactly which rows they were, click **Download the details, row by row (CSV)**. The button appears only if there are such rows. It
downloads a file you can open in a spreadsheet, with a line for each row that was skipped or changed. Each line gives:

- the reason, such as `Date not read` or `Well not found`
- the row's number in your file
- the well, date, data type and value
- what the app did with it, such as `skipped` or `averaged to 24.5`

Use the row numbers to find and fix the problems in your file, and then import it again. If your file has blank lines, the row numbers
will be slightly low, because blank lines aren't counted.

<div style="clear: both"></div>

## Downloading water levels from the USGS

If your region is in the United States, the app can download water levels from the US Geological Survey (USGS), so you don't need a file.
It gets them for the USGS wells that are already in your region. If you haven't added those wells yet, download them first (see
[Wells](wells.md#downloading-wells-from-the-usgs)).

In the **Add Measurements** window, choose **USGS Levels**. This button appears only when the region is in the United States and has wells.

![The Add Measurements window with USGS Levels chosen](../../static/images/aquiferx/meas-usgs.webp){ width="544" }

If the region has more than one aquifer, **Download Scope** lets you get the water levels for all its wells or for the wells in one aquifer.
**API Key** is the same key as for [downloading wells](wells.md#usgs-api-key). You can leave it blank for a small region. Then click
**Download USGS Measurements**.

When the download finishes, the window shows what it found. The picture shows a download for a region with 120
USGS wells in Oregon, 110 of which had water levels.

![The window after a download, with the Data Range box and the Data Quality Report](../../static/images/aquiferx/meas-usgs-done.webp){ width="544" }

**Data Range** gives the first and last dates, the number of measurements and the number of wells. If you want only some of the years,
change **Start Date** and **End Date** and click **Trim**.

The **Data Quality Report** shows how many measurements were received, kept and dropped, and gives the reason for each kind of problem.
In the picture, three were dropped because the well already had a measurement on the same date. Measurements are also dropped if the date
can't be read or the value is impossible. If a date has no day, the app sets it to the first of the month and lists it as fixed.

The USGS gives water levels as depths below the ground. The app converts them to water table elevations with each well's ground surface
elevation, so measurements at a well without one are dropped too.

To see every measurement that was dropped or fixed, click **Download the details, row by row (CSV)** at the bottom of the report. The link
appears only if there are any. Each line of the file gives the reason, the well, the date, the depth to water in feet, and what the app did
with the measurement.

Once you are satisfied with the data, click **Save Measurements**.

To bring the water levels up to date later, download them again. The window then asks what to do with measurements the region already has
(see [Measurements already in the region](#measurements-already-in-the-region)). **Add new only** adds just the new ones. **Add and update**
also picks up any values the USGS has corrected.
