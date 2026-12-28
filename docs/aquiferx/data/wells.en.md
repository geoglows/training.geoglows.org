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

The app uses a well's ground surface elevation (GSE) to turn depths to water into water table elevations, and to draw the **GSE** line on
the chart. If your file has surveyed elevations, the app uses those. It looks up the elevation of any well whose elevation is blank or 0,
or of every well if the file has no elevation column.

In the United States, the elevations come from the USGS 3D Elevation Program, at a resolution of about 15 m, or up to about 70 m when the
wells are spread over a large area. Elsewhere, and where the USGS has no value, they come from the Copernicus elevation model,
at about 90 m.

These elevations can be off by several meters, and by more in steep ground, so use surveyed elevations where you have them. For the 363
Monterey County practice wells, the looked-up elevations are within 5.8 ft of DWR's surveyed ones for 90% of the wells.

The lookup starts by itself once you have chosen the columns, and the window shows how many wells are done. It is best to let it finish
before you click **Save Wells**, because any wells still waiting are saved without an elevation. If the lookup fails, click **Try again**.

You can also fill in missing elevations later. Click the three dots beside the region in the tree and pick **Look up missing
elevations**. This changes only the wells that have no elevation. If every well has one, the menu doesn't show this choice.

### Well depth

A well's depth is the distance from the ground surface down to the bottom of the well's casing or screen, in the region's length unit. It is
optional, so leave the cell empty if you don't know it. Pointing at the well on the map shows its depth, and Spatial Analysis can use it to
choose among [nested wells](../spatial/running.md#nested-wells).

Well records often list two depths. The hole is usually drilled deeper than the well that is built in it, and the extra length is filled
in. For example, a driller may drill to 500 ft and then install a well that ends at 420 ft. Use the 420 ft, which may be called the
completed, finished or constructed depth. Don't use the 500 ft, which may be called the hole depth or the total depth drilled.

The difference matters most for nested wells. Three wells built in that one 500 ft hole might end at 120, 260 and 420 ft. Their well
depths tell them apart, but their hole depth is the same.

### Wells inside two aquifer outlines

Aquifer outlines can overlap, most often when you have made a separate aquifer for each depth (see
[Regions and Aquifers](regions-aquifers.md#aquifers-at-different-depths)). If you choose **Assign by location** and a well is inside two
outlines, the app can't tell which of the two aquifers the well belongs to. A red notice then says how many wells have this problem, and
you can't save until it is fixed.

To fix it, tell the app which aquifer each well is in:

1. In the red notice, click **Download the list of wells (CSV)** to see which wells they are and which aquifers each one is inside.
2. In your own wells file, add a column with the aquifer ID of every well.
3. Choose the file again, this time with **Use aquifer_id column from CSV**.

## Downloading wells from the USGS

If your region is in the United States, you can download its wells from the US Geological Survey (USGS) instead of uploading a file. The
**USGS Download** button doesn't appear for regions in other countries.

In the **Add Wells** window, choose **USGS Download**. It gets the wells the USGS lists inside the region's aquifers. To get only one
aquifer's wells, set **Download Scope** to **Selected Aquifer**. Each well comes with:

- its USGS monitoring location ID, such as `USGS-373236113111401`, as the well ID
- the USGS site name
- its location
- the land surface altitude the USGS gives for the site, converted to the region's unit, as its ground surface elevation. If the USGS
  gives none, the app looks one up (see [Ground surface elevation](#ground-surface-elevation)).
- the depth of the finished well, where the USGS gives one, converted to the region's unit

The USGS limits how often its service can be called. Without a key it allows 30 requests an hour, which is enough for a small area. With
a free key from api.data.gov, which **Get a free key** links to, it allows 1,000. Paste the key in **API Key**, and the browser
remembers it.
{: #usgs-api-key }

Click **Download All** to get the wells. The window shows how many it found. Then click **Save Wells** to add them to the region. Once the region has USGS wells, **Refresh**
gets the list again and keeps only the wells the region doesn't have yet.

![Downloading wells from the USGS](../../static/images/aquiferx/data-wells-usgs.webp){ width="544" }

The USGS often lists nested wells, several wells at different depths at one place. The download keeps them all, and Spatial Analysis picks
one at each place (see [Running a Spatial Analysis](../spatial/running.md#nested-wells)).

The download brings the wells without their measurements. To add those, use **USGS Levels** in Add Measurements (see
[Measurements](measurements.md#downloading-water-levels-from-the-usgs)).

### Wells in two aquifers in a download

The download puts each well in the aquifer whose outline it is inside. If a well is inside two outlines, the app can't tell which aquifer
it belongs to, as when you have made a separate aquifer for each depth (see
[Regions and Aquifers](regions-aquifers.md#aquifers-at-different-depths)). The download leaves these wells out, and an amber notice says
how many there are. Wells the region already has are not affected.

To add the wells that were left out:

1. In the amber notice, click **Download the list of wells (CSV)**. The list is a wells file with everything filled in except the aquifer.
2. Open it in a spreadsheet and fill in the `aquifer_id` column. The list shows which aquifers each well is inside, and its depth if the
   USGS has it, to help you choose.
3. Back in the **Add Wells** window, choose **Upload CSV** and **Use aquifer_id column from CSV**, and pick the file.
