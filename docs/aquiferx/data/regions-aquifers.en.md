# Regions and Aquifers

## The Add Data window

Everything you add goes into My Data. To open the **Add Data** window, switch the panel to **My Data** and click **Add Data**, or
**Add a region** when My Data is empty. To add to a Sample Data region, copy it to My Data first (see
[Sample Data and My Data](../start/my-data.md#copying-a-sample-region)).

![The Add Data window for a new region with aquifers, before any are added](../../static/images/aquiferx/data-hub-new.webp){ width="800" }

The buttons along the top are your My Data regions. Click one to choose it, or click **Add Region** to make a new one. The three cards
below add aquifers, wells and measurements to the chosen region. Each card shows how many the region has, and the Measurements card
breaks them down by data type.

A card you can't use yet is dimmed, with the reason under it. All three are dimmed until you choose a region. **Aquifers** stays dimmed
in a single-unit region, which has no aquifers. In a region with aquifers, **Wells** and **Measurements** stay dimmed until you add
aquifers, because each well has to belong to one.

This window only adds data. To rename or delete, use the menus in the region tree (see [Changing a region](#changing-a-region)).

## Creating a region

![Creating a region](../../static/images/aquiferx/data-new-region.webp){ align=right width="480" }

**Add Region** opens **Create New Region**:

- **Region Name.** Any name. Under it is the folder name the region will have in backups and downloads, made from the name. If that
  folder name is taken, a number is added.
- **Length Unit.** Feet or meters. It applies to ground surface elevations, water table elevations, and the maps and storage figures
  made from them.
- **Single-unit region.** On by default. See the next section.

Click **Next** and pick the outline, a GeoJSON file or a zipped shapefile (see [Preparing Your Files](preparing-files.md#outlines)).
**Create Region** saves the region and chooses it in the Add Data window.

<div style="clear: both"></div>

### Single-unit or with aquifers

A **single-unit** region is one aquifer. Its outline is also the aquifer's outline, and wells go straight into it. Use it for a study
area you treat as a whole, such as one basin.

Turn single-unit off when the region holds several aquifers, such as a state or a large river basin, and you want to explore and map
each one separately. The region then needs an aquifer file before it can take wells. Water table maps, storage change and gap filling
all work on one aquifer at a time, so draw the aquifers the way you want those results split.

You can change this setting and the length unit in **Edit** until the region has wells. After that they are fixed, because the saved
wells and measurements depend on them.

## Adding aquifers

On the **Aquifers** card, click **Add Aquifers** and pick a GeoJSON file or a zipped shapefile with one feature per aquifer. The
**Map Aquifer Columns** window then asks which attribute holds each aquifer's name (required) and which holds its ID (optional).
**Edit Column Mapping** opens this window again. **Save Aquifers** adds the aquifers.

![Choosing the attribute that names each aquifer](../../static/images/aquiferx/data-aquifer-columns.webp){ width="544" }

Aquifers without an ID are numbered 1, 2, 3 and so on, after the highest number already in use. If your wells or measurements files say
which aquifer each row belongs to, give the aquifers those same IDs so they match.

When the region already has aquifers, the window asks what to do with them:

- **Append** adds the new aquifers and skips any whose ID the region already has.
- **Replace All** deletes every aquifer in the region, with all their wells and measurements, and saves the new ones instead. The app
  asks you to confirm. This cannot be undone.

### Aquifers at different depths

Some places have wells at different depths, such as in the shallow and deep zones of a layered aquifer. These wells can stay in one
aquifer, and a water table map then uses one of them at each place (see [Wells at One Place](../spatial/places.md)). To map each depth
separately, make each depth its own aquifer, with its own wells and water table maps.

To do that, put the outline in the aquifer file once for each depth, as separate features with their own names and IDs, such as
`Salinas 180 ft` and `Salinas 400 ft`. Then add the wells from a file with an Aquifer ID column that gives each well the ID of its depth,
and choose **Use aquifer_id column from CSV** (see [Wells](wells.md#uploading-a-wells-file)). A well inside both outlines can't be placed
by its location. **Assign by location** refuses it, and a USGS or Water Quality Portal download leaves it out and lists it with its
depth (see [Wells](wells.md#wells-in-two-aquifers-in-a-download)). Give such wells an Aquifer ID and add them from a file.

A single-unit region has only one aquifer, so turn single-unit off for a region you will split by depth.

## Changing a region

![The Edit Region window of a region that has wells](../../static/images/aquiferx/data-edit-region.webp){ align=right width="416" }

Point at a My Data region in the tree and click the three dots to open its menu:

- **Edit.** Change the region's name, length unit and single-unit setting. The unit and single-unit setting are fixed once the region
  has wells. Turning single-unit on removes the region's aquifers. Turning it off leaves the region with no aquifers until you add some.
- **Hide Region** and **Show Region.** Take the outline off the map and put it back.
- **Download.** Save the region as a zip file, in the same layout as a backup.
- **Look up missing elevations.** Shown only when some of the region's wells have no ground surface elevation. It looks up those wells
  and keeps the elevations the others have (see [Wells](wells.md#ground-surface-elevation)).
- **Delete.** Delete the region and everything in it, including saved water table maps and gap-filling models. This cannot be undone,
  so back up first if you might want any of it.

<div style="clear: both"></div>

An aquifer's menu has **Rename** and **Delete**. Deleting an aquifer also deletes its wells and their measurements.
