# Exploring a Region

## Opening a region and an aquifer

Click a region in the tree, or its outline on the map, to open it. The map zooms to the region and shows its aquifers, and their names
appear in the tree under the region. Click an aquifer, in the tree or on the map, to show its wells.

![The Escalante Valley-Beryl-Enterprise aquifer in the Utah sample region](../../static/images/aquiferx/app-aquifer.webp)

A **single-unit** region has no aquifers inside it. The whole region is treated as one aquifer (see
[Regions and Aquifers](../data/regions-aquifers.md#single-unit-or-with-aquifers)). When you open one, its wells show right away, and its
saved maps and models are listed under it in the tree.

## Well markers

Each well is a dot on the map. The color shows how many measurements the well has: blue for two or more, gray for one, and red for
none. The **Wells** legend on the map gives the same key. Only measurements of the current data type count. That is water table
elevation unless you pick another type (see [Data types](#data-types)), so a red well may still have measurements of another type.

Point at a well to see its name, ID, ground surface elevation, depth (if known) and number of measurements.

After you run **Analyze Trends**, the colors show each well's water level trend instead (see [Trends](../timeseries/trends.md)).

## Selecting a well

Click a well to select it. A gold ring marks it, and the chart panel opens under the map. To find a well by name or ID, type in
**Search wells** at the top left of the map and pick the well from the list. The map zooms to the well and selects it. To clear the
selection, click an empty spot in the aquifer.

## The chart panel

![(C-36-16)29daa- 1 selected in Escalante Valley-Beryl-Enterprise, with its chart under the map and the pointer at February 1992](../../static/images/aquiferx/app-one-well.webp)

The chart shows the well's measurements over time as dots joined by a line. The title gives the data type and the well's name, and the
unit is at the right end. Point at the chart to see the date and value at that spot, as for February 1992 in the picture.

Check **GSE** above the chart to add the well's ground surface elevation as a dashed line. The distance from that line down to the
water level is the depth to water. GSE is there only for water table elevation.

**PCHIP**, on by default, draws a smooth curve through the dots. The curve never overshoots: between two measurements it stays between
their values. Turn it off to join the dots with straight lines.

**Trend Line** fits a straight line to the well's measurements. Its slope is the well's average rate of rise or fall, so the line shows
at a glance whether the water level has gone up or down over the record, and how fast. For water levels, its color gives the rate's
class, from red for a fast decline to blue for a fast rise (see [Trends](../timeseries/trends.md#the-classes)). A well whose
measurements span less than two years gets no line.

**MAvg** adds a moving average as a dashed orange line. Each point on it averages the measurements around that date, giving the
nearest the most weight. The box next to it sets how wide that window is, in months. A 12-month window smooths out the rise and fall
within each year, such as a well drawn down every summer, and leaves the change from one year to the next.

[The Time Series Chart](../timeseries/chart.md) explains how each line is computed.

To give the chart more room, drag the bar between the map and the chart. The arrows at the right open the chart in a larger window. To
zoom in on a stretch of time, drag across the chart, and click **Reset Zoom** to go back.

**View/Edit** opens the well's measurements in a table, one row per date. Type in a value's box to change it, or click the bin at the
end of a row to delete that measurement. The table marks in red any value that is far from the measurements around it in time, which is
often a bad reading, and a slider sets how far counts. Nothing changes until you click **Save Changes**, and saved changes cannot be
undone. In Sample Data, editing first offers to copy the region to My Data. To edit or delete a single measurement, you can also
right-click its dot on the chart.

**Export CSV** saves the selected wells' measurements to a CSV file, one row per measurement with its date, value, well and aquifer, so
the app can import it again. [Editing and Exporting](../data/editing.md) covers both buttons.

## Comparing wells

To add a well to the chart, **Shift-click** it. Shift-click it again to remove it. To select all the wells in an area, hold **Shift**
and drag a box. Each well gets its own color, and a legend under the chart names them. The bar above the map shows the first well's
name and how many others are selected. **View/Edit** works on one well at a time.

![Two wells selected and plotted together. Both show the aquifer's decline of about 2 ft a year, with a yearly swing on top](../../static/images/aquiferx/app-two-wells.webp)

## Nested wells

Nested wells are wells at different depths in the same borehole, or a few feet apart. They sit at the same spot on the map, so their
dots overlap. Point at the spot to see how many wells are there. Click it to get a list of them, shallowest first, with each well's
depth and number of measurements. Pick one, or click **Select all** to plot them together.

![Three wells of one nest, finished at 180, 264 and 302 ft, at one spot in Escalante Valley-Beryl-Enterprise](../../static/images/aquiferx/app-nested.webp){ width="452" }

## Filtering wells

Use **Filter wells**, at the bottom of the panel, to hide wells you don't need. **At least *N* measurements** hides wells with fewer
than *N* measurements. Set it to 10 or 20 to keep only wells with a useful record, as in the picture. **Measured *from* to *to*** shows
only wells measured at least once between those two years. Use it to tell wells that are still measured from wells abandoned long ago.

![Escalante Valley-Beryl-Enterprise with only the wells that have 20 or more measurements](../../static/images/aquiferx/app-filter.webp)

The filters also apply to the search and to box selection. The app keeps them the next time you open it, so set **At least** back to 0
to see all the wells again.

## Labels

Use the **Show on map** checkboxes to show or hide the wells, and to label aquifers and wells by name or ID. Well labels get crowded,
so they work best when you are zoomed in or have a filter on. You can change the label size in [Settings](my-data.md#settings).

## Data types

![The Data type list with the Oregon region open](../../static/images/aquiferx/panel-datatype.webp){ align=left width="300" style="margin: 0 18px 12px 0" }
Some regions have other measurements besides water levels, such as water quality samples. These regions show a **Data type** list in
the control panel, under the region tree. The list names each type and its unit.

<div style="clear: both"></div>

Pick a type to switch the map colors, the chart and the analyses to it. Filling gaps works only on water table elevation. To try this,
open a Sample Data region that shows the list, as Oregon does in the picture.

## The region menu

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
