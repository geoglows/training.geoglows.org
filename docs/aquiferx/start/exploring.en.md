# Exploring a Region

## Opening a region and an aquifer

Click a region in the tree, or its outline on the map, to open it. The map zooms to the region and draws its aquifers, and their names
appear in the tree below the region. Click an aquifer to show its wells.

![The Escalante Valley-Beryl-Enterprise aquifer in the Utah sample region](../../static/images/aquiferx/app-aquifer.webp)

A region can also be **single-unit**, with no aquifers inside it: the whole region is one aquifer, for a study area you treat as a
whole, such as one basin (see [Regions and Aquifers](../data/regions-aquifers.md#single-unit-or-with-aquifers)). Opening one shows its
wells at once, with no aquifer to click, and its saved maps and models appear right below it in the tree.

## Well markers

Each well is a dot colored by how many measurements of the current data type it has:

- **blue**, two or more, enough to draw a record
- **gray**, one
- **red**, none of this data type, though the well may have others

After **Analyze Trends**, the colors show water level trends instead, and the legend changes to match (see [Trends](../timeseries/trends.md)).

Point at a well to see its name, ID, ground surface elevation, depth where it is known, and number of measurements.

## Selecting wells

Click a well to select it, and the chart panel opens under the map with its measurements (see [The chart panel](#the-chart-panel)).
To find a well by name or ID, type in **Search wells** at the top left of the map.

To compare wells, select more than one:

- **Shift-click** a well to add it to the selection, or to remove it.
- Hold **Shift** and **drag a box** to select every well inside it.

![Two wells selected and plotted together. Both show the aquifer's decline of about 2 ft a year, with a yearly swing on top](../../static/images/aquiferx/app-two-wells.webp)

The selected wells get a gold ring on the map, and the chart draws each one in its own color, with a legend underneath. The bar above
the map names the first well and counts the others. Click an empty spot in the aquifer to clear the selection.

## The chart panel

![(C-36-16)29daa- 1 selected in Escalante Valley-Beryl-Enterprise, with its chart under the map and the pointer at February 1992](../../static/images/aquiferx/app-one-well.webp)

The chart panel plots the selected wells' measurements of the current data type over time. Its title names the data type and the well,
and the right end of its controls gives the unit. Each measurement is a dot, and a curve joins the dots. Pointing at the chart shows
the date and the value there, as at February 1992 in the picture. Drag the bar between the map and the chart to give either one more
room.

The checkboxes above the chart add to it. **GSE**, for water table elevation, draws the well's ground surface elevation, and the
distance from that line down to the curve is the depth to water. **PCHIP**, checked by default, makes the curve a smooth one through
every dot; unchecked, straight lines join the dots. **Trend Line** fits a straight line through the record, and **MAvg** draws a
moving average, over the number of months set in the box that appears beside it. [The Time Series Chart](../timeseries/chart.md)
explains each of them.

Drag across the chart to zoom to those dates, and click **Reset Zoom** to go back. The arrows at the right of the controls open the
chart in a larger window. With one well selected, **View/Edit** opens a table of its measurements, where you can correct or delete
them. **Export CSV** downloads what the chart shows. Both are in [Editing and Exporting](../data/editing.md).

## Nested wells

Nested wells, finished at different depths in one borehole or a few feet apart, share a spot on the map, and their markers lie on top
of each other. The popup of such a well says how many more wells are there. A click on the spot opens a list of them, shallowest first,
with each well's depth and number of measurements: pick one, or **Select all** to plot them together.

![Three wells of one nest, finished at 180, 264 and 302 ft, at one spot in Escalante Valley-Beryl-Enterprise](../../static/images/aquiferx/app-nested.webp){ width="452" }

## Filtering wells

The **Filter wells** settings at the bottom of the panel hide wells you are not interested in:

- **At least *N* measurements** hides wells with fewer measurements of the current data type. Setting it to 10 or 20 leaves the wells
  with a useful record.
- **Measured *from* to *to*** shows only wells with at least one measurement between those two years, which separates wells that are
  still measured from wells abandoned long ago.

![Escalante Valley-Beryl-Enterprise with only the wells that have 20 or more measurements](../../static/images/aquiferx/app-filter.webp)

The filters change which wells are drawn, found by the search and caught by a box selection. The app remembers them between visits, so
set **At least** back to 0 to see every well again.

## Labels

**Show on map** labels each aquifer with its name or ID and each well with its name or ID. Well labels crowd quickly, so they are most
useful zoomed in or with a filter on. The label size is in [Settings](my-data.md#settings).

## Data types

![The Data type list with the Oregon region open](../../static/images/aquiferx/panel-datatype.webp){ align=left width="300" style="margin: 0 18px 12px 0" }
When a region holds more than one kind of measurement, a **Data type** list appears in the lower part of the control panel, under the
region tree and above **Show on map**. It names each type with its unit, and stays hidden for a region that holds water levels only.

<div style="clear: both"></div>

Picking a type changes everything at once: the marker colors count that type, the chart plots it, and the analyses use it. Filling gaps
works on water table elevation only. To try it, open a Sample Data region that shows the list, as Oregon does in the picture.
