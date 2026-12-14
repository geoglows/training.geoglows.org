# Sample Data and My Data

The switch at the top of the control panel chooses between two sets of regions. **Sample Data** holds ready-made regions to explore,
and **My Data** holds the regions you add.

## Sample Data

The Sample Data regions come with the app, and each is downloaded the first time you open it. Some of their aquifers already have
saved water table maps and gap-filling models, which appear under the aquifer in the tree.

You can't change Sample Data. Anything that would change a region, such as editing measurements, filling gaps or saving a water table
map, first offers to copy the region to My Data. You can change the copy, and the sample stays as it was.

## My Data

My Data holds the regions you create, copy or restore. Your browser stores it on your computer. That means:

- It is there the next time you open the app in the same browser.
- Another browser, or another computer, can't see it.
- Clearing your browser's data for the site removes it.
- Your files stay on your computer, because the app has no server that receives them. The USGS, Water Quality Portal and elevation
  lookups send out only the area or the well locations they need to search.

Back up whenever you have added or changed something you wouldn't want to lose (see [below](#backing-up-and-restoring)).

![My Data holding a copy of the Oregon sample region](../../static/images/aquiferx/app-mydata.webp)

When My Data is empty, the panel offers three ways to start: **Add a region** opens the Add Data window (see
[Regions and Aquifers](../data/regions-aquifers.md#the-add-data-window)), **Copy a sample
region** switches to Sample Data so you can copy one, and **Restore** loads a backup.

## Copying a sample region

![The menu of a Sample Data region](../../static/images/aquiferx/app-region-menu.webp){ align=right width="300" }

Point at a region in the tree and click the three dots beside it to open its menu. For a Sample Data region the menu has:

- **Copy to My Data.** Copies the region, with its aquifers, wells, measurements and saved analyses, into My Data and opens the copy.
- **Hide Region.** Takes the region's outline off the map, which helps when regions overlap. **Show Region** puts it back.
- **Download.** Saves the region as a zip file in the same layout as a backup.

<div style="clear: both"></div>

![The menu of a My Data region](../../static/images/aquiferx/app-mydata-menu.webp){ align=right width="300" }

A My Data region's menu also has **Hide Region** and **Download**. Instead of **Copy to My Data**, it has:

- **Edit.** Renames the region. Its length unit, and whether it is a single-unit region, can be changed until it has wells (see
  [Regions and Aquifers](../data/regions-aquifers.md#changing-a-region)).
- **Look up missing elevations.** Finds a ground surface elevation for each well in the region that has none. Adding wells looks them
  up already, so this is there only when that lookup was cut short or failed, or the wells came from a backup or a sample (see
  [Wells](../data/wells.md#ground-surface-elevation)).
- **Delete.** Deletes the region and everything in it from My Data. This can't be undone.

<div style="clear: both"></div>

## Backing up and restoring

**Back up** saves all of My Data to one zip file, named with the date, such as `aquifer-analyst-my-data-2026-11-06.zip`. The line
under the buttons says when you last backed up and how many changes you have made since. It turns into a warning when you have changes
that aren't in a backup.

**Restore** loads a backup zip into My Data. Before anything changes, a window lists the regions in the file and what will happen to
each one:

- **new**: the region is added.
- **replaces existing**: a region with the same ID is already in My Data, and the one in the backup replaces it.
- **added as** *a new ID*: the backup holds a region whose ID belongs to a Sample Data region, so it is added under a new ID.

Restore only adds to My Data. It never removes a region that isn't in the backup. To move your work to another computer, back up on one
and restore on the other.

A backup is an ordinary zip file with one folder per region. Each folder holds plain files that other software can read:

- `region.json`: the region's name, unit and settings
- `region.geojson` and `aquifers.geojson`: the outlines
- `wells.csv`: the wells
- `data_wte.csv`, and a `data_*.csv` for each water quality parameter: the measurements
- one folder per aquifer for its saved water table maps and models

## Settings

![The Settings window](../../static/images/aquiferx/app-settings.webp){ align=right width="340" }

The gear at the top of the panel opens **Settings**:

- **Light mode.** Light colors (the default), or dark colors when you turn it off.
- **Map label size.** The size of the aquifer and well labels turned on under **Show on map**.
- **My Data in this browser.** How much space the app is using in the browser.
- **Delete all My Data.** Deletes every region in My Data from this browser, after you confirm. Sample Data isn't affected. This can't
  be undone, so back up first if you might want any of it again.

<div style="clear: both"></div>
