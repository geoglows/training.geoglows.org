# Regions and Aquifers

Every analysis in Aquifer Analyst runs inside one aquifer of one region. The region's outline bounds the study area and fixes its length
unit. Its aquifers, each with its own outline, are the units the analyses treat separately: Spatial Analysis interpolates within one
aquifer's outline, Impute Gaps fills each well from the other wells of its aquifer, and Analyze Trends rates each aquifer by the median
of its wells. A region with one groundwater system can skip the aquifers and act as one. You set this up in the **Add Data** window:
create the region, add the aquifer outlines, and, where wells are screened at different depths, give each depth its own aquifer. Wells
and measurements come next (see [Wells](wells.md) and [Measurements](measurements.md)).

## The Add Data window

Everything you add goes into My Data. To open the **Add Data** window, switch the panel to **My Data** and click **Add Data**, or
**Add a region** when My Data is empty. To add to a Sample Data region, copy it to My Data first (see
[Sample Data and My Data](../start/my-data.md#sample-data)).

![The Add Data window for a new region with aquifers, before any are added](../../static/images/aquiferx/data-hub-new.webp){ width="800" }

The buttons along the top are your My Data regions. Click one to choose it, or click **Add Region** to make a new one. The three cards
below add aquifers, wells and measurements to the chosen region. Each card shows how many the region has, and the Measurements card
breaks them down by data type.

A card you can't use yet is dimmed, with the reason under it. All three are dimmed until you choose a region. **Aquifers** stays dimmed
in a single-unit region, which has no aquifers. In a region with aquifers, **Wells** and **Measurements** stay dimmed until you add
aquifers, because each well has to belong to one.

This window only adds data. To rename or delete, use the menus in the region tree (see [Editing a region](#editing-a-region)).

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

On the **Aquifers** card, click **Add Aquifers** and pick a GeoJSON file or a zipped shapefile with one shape per aquifer. The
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
aquifer, and a water table map then uses one of them at each place (see [Nested Wells](../spatial/places.md)). To map each depth
separately, make each depth its own aquifer, with its own wells and water table maps.

To do that, put the outline in the aquifer file once for each depth, as separate shapes with their own names and IDs, such as
`Salinas 180 ft` and `Salinas 400 ft`. Then add the wells from a file with an Aquifer ID column that gives each well the ID of its depth,
and choose **Use aquifer_id column from CSV** (see [Wells](wells.md#uploading-a-wells-file)). A well inside both outlines can't be placed
by its location. **Assign by location** refuses it, and a USGS or Water Quality Portal download leaves it out and lists it with its
depth (see [Wells](wells.md#wells-in-two-aquifers-in-a-download)). Give such wells an Aquifer ID and add them from a file.

A single-unit region has only one aquifer, so turn single-unit off for a region you will split by depth.

## Editing a region

![The Edit Region window of a region that has wells](../../static/images/aquiferx/data-edit-region.webp){ align=right width="416" }

To edit a My Data region, click the three dots beside it in the tree and pick **Edit**. In the window you can change the region's name,
length unit and single-unit setting. The unit and single-unit setting are fixed once the region has wells. Turning single-unit on
removes the region's aquifers. Turning it off leaves the region with no aquifers until you add some.
For the rest of the region's menu, see [Exploring a Region](../start/exploring.md#the-region-menu).

<div style="clear: both"></div>

An aquifer's menu has **Rename** and **Delete**. Deleting an aquifer also deletes its wells and their measurements.
