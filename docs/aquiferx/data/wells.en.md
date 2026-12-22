# Wells

Once a region is set up, the next step is to add its wells. This page shows how to import them from a file of your own, or download
them from the USGS if the region is in the United States.

To start, open the Add Data window, choose the region, and click **Add Wells** on the **Wells** card. For a region in the United States,
the **Add Wells** window lets you choose between **Upload CSV** and **USGS Download**. For a region anywhere else, it goes straight to
uploading a file.

Sometimes the wells and their measurements come together in one file, which is typical of water quality data. Each row then gives a
well's location along with what was measured there. You don't need to add the wells first in that case. Import the file as measurements,
and the app adds the wells from it (see [Measurements](measurements.md#how-rows-find-their-wells)).

## Uploading a wells file

With **Upload CSV** chosen, work through the **Add Wells** window from top to bottom. The picture shows it with the Monterey County
practice wells loaded.

![Adding wells from a file](../../static/images/aquiferx/data-wells.webp){ width="544" }

1. Under **Aquifer Assignment**, choose how each well finds its aquifer:
    - **Use aquifer_id column from CSV**, if the file has a column of aquifer IDs that match the region's
    - **Assign all to one aquifer**, which you pick from a list
    - **Assign by location**, which puts each well in the aquifer whose outline it falls inside

    These choices appear only when the region has more than one aquifer. Otherwise, all the wells go to the region's one aquifer, or to
    the region itself if it is single-unit.

2. Click **Choose File** and pick the CSV file. The **Map Well Columns** window opens and asks which column holds the well ID, name, latitude, longitude,
   ground surface elevation, well depth and, if you chose the aquifer_id column, the aquifer ID. The ID, latitude and longitude are
   required.

    ![Choosing the column that holds each field of the wells file](../../static/images/aquiferx/data-well-columns.webp){ width="480" }

    Click **Done** to go back to the **Add Wells** window. If you picked the wrong column, click **Edit Column Mapping** there.

3. Under **Coordinate system**, check that the system in the menu is the one your file uses. It starts at latitude and longitude, which
   most files use. The line under the menu shows where the first well lands, with a check mark if it is inside the region and a warning
   if it is not (see [Coordinate systems](#coordinate-systems)).

4. If any wells have no ground surface elevation in the file, the app now looks it up from their locations. You can follow its progress
   in the window (see [Ground surface elevation](#ground-surface-elevation)).

5. Once your choices are complete, click **Save Wells** to add the wells to the region. Any row without a well ID or usable coordinates
   is skipped. So is any well that doesn't belong to one of the region's aquifers, and a notice above the button tells you beforehand how
   many of those there are.

When the region already has wells, an **Import Mode** choice appears above the file:

- **Append** adds the wells in the file and skips any whose ID the region already has. The wells it skips still take their depth from
  the file, if the file has a well depth column. If they have no elevation, they take the file's or the looked-up one. Use this to add
  depths and elevations to wells already in the region.
- **Replace All** deletes every well in the region, and all of the region's measurements, before it saves the new wells. The app asks
  you to confirm.

### Coordinate systems

If your file gives latitude and longitude, you can skip this section. It is for files whose coordinates are in another system, such as
UTM.

The app usually finds the right system for you. If the first well lands outside the region, the app looks for a system that puts the
wells inside it, and selects that one in the **Coordinate system** menu. The **Auto-detect** button beside the menu runs the same search.

More than one system can put the wells inside the region, so if you know which one your file uses, select it yourself. The menu lists Web
Mercator and the UTM zone the region is in. For any other system, choose **Enter an EPSG code** in the menu, type the code, and click
**Look up**. An EPSG code is the standard number for a coordinate system, such as `26912` for NAD83 / UTM zone 12N. You can search for
yours at [epsg.io](https://epsg.io){:target="_blank"}.

After you save, check on the map that the wells are where they should be.

### Ground surface elevation

Each well's ground surface elevation (GSE) is used in three places: to turn depths to water into water table elevations, in the USGS
water level download (for the same reason), and for the **GSE** line on the chart.

The app looks up the elevation of any well that has none in the file. If the file has no elevation column, that is all of the wells.
Otherwise, it is the wells whose elevation is blank or 0. The lookup starts once the well ID and coordinates are mapped and the wells land inside the region.

When all the wells are in the United States, the lookup reads USGS 3DEP elevations from the
[Terrain Tiles on AWS](https://registry.opendata.aws/terrain-tiles/){:target="_blank"}. These are map tiles at about 15 m resolution, and
each one covers many wells, so a few hundred wells take seconds. For wells spread over a large area it reads coarser tiles, down to about
70 m, and the window shows the resolution it used. If the tiles have no value for a well, the well gets the Copernicus DEM value from
Open-Meteo, at about 90 m, and the window says how many wells that happened to. Outside the United States, every well gets the
Open-Meteo value. All values are converted to the region's unit.

**Save Wells** doesn't wait for the lookup. Wells it hasn't reached yet are saved without an elevation. If the lookup fails, **Try
again** runs it again. Wells can also arrive without an elevation from a restored backup or a copied sample. In all these cases, use
**Look up missing elevations** in the region's menu. It appears when some wells have no elevation, looks those up, and keeps the
elevations the other wells have.

An elevation from a model can be off by several meters, and by more in steep ground. For the 363 Monterey County practice wells, the
tile elevations are within 5.8 ft of DWR's surveyed elevations for 90% of the wells. Use surveyed elevations where you have them.

### Well depth

A well's depth is measured from the ground down to the bottom of the finished well, in the region's unit. It is optional, so leave the
cell empty if you don't know it. Pointing at the well on the map shows its depth, and a water table map can use it to choose among
[nested wells](../spatial/places.md).

Give the depth of the finished well, not the depth the hole was drilled to. Several wells at different depths are often built in one
borehole, and with the drilled depth they would all get the same number.

### Wells inside two aquifer outlines

With **Assign by location**, a well inside more than one aquifer outline can't be placed, because its location doesn't say which aquifer
it is in. A red notice counts these wells, and **Save Wells** stays off. The **Download the list of wells (CSV)** button saves them, one line per
well, with the IDs of the aquifers around it and the well's ID, name, coordinates and row in the file. Outlines overlap when an aquifer
is split by depth (see [Regions and Aquifers](regions-aquifers.md#aquifers-at-different-depths)). In that case, give the file an Aquifer
ID column and use it.

## Downloading wells from the USGS

Choose **USGS Download** to get the groundwater sites that the USGS Water Data service lists inside the region's aquifers. Set **Download Scope**
to **Selected Aquifer** to get only one aquifer's wells. Each well gets:

- its USGS monitoring location ID, such as `USGS-373236113111401`, as the well ID
- the USGS site name
- its location
- the land surface altitude the USGS gives for the site, converted to the region's unit, as its ground surface elevation. If the USGS
  gives none, the app looks one up (see [Ground surface elevation](#ground-surface-elevation)).
- the depth of the finished well, where the USGS gives one, converted to the region's unit

The USGS limits how often its service can be called. Without a key it allows 30 requests an hour, which is enough for a small area. With
a free key from api.data.gov, which **Get a free key** links to, it allows 1,000. Paste the key in **API Key**, and the browser
remembers it.

Click **Download All** to get the wells. The window shows how many it found. Then click **Save Wells** to add them to the region. Once the region has USGS wells, **Refresh**
gets the list again and keeps only the wells the region doesn't have yet.

![Downloading wells from the USGS](../../static/images/aquiferx/data-wells-usgs.webp){ width="544" }

The USGS often lists nested wells, several wells at different depths at one place. The download keeps them all, and a water table map
picks one at each place (see [Nested Wells](../spatial/places.md)).

The download brings the wells without their measurements. To add those, use **USGS Levels** in Add Measurements (see
[Measurements](measurements.md#downloading-water-levels-from-the-usgs)).

### Wells in two aquifers in a download

The download places each well in the aquifer whose outline it falls inside. A well inside more than one outline, as where an aquifer is
split by depth (see [Regions and Aquifers](regions-aquifers.md#aquifers-at-different-depths)), can't be placed that way, so the download
leaves it out, unless the region already has it. An amber notice counts these wells. The **Download the list of wells (CSV)** button saves them as
a wells file: ID, name, latitude, longitude, ground surface elevation, depth, an empty `aquifer_id` column, and the aquifers whose
outlines hold the well. Fill in each well's aquifer, by its depth if the aquifer is split by depth, and add the file with
**Upload CSV** and **Use aquifer_id column from CSV**.
