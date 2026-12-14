# Exploring a Region

## Opening a region and an aquifer

Click a region in the tree, or its outline on the map, to open it. The map zooms to the region and draws its aquifers, and their names
appear in the tree below the region. Click an aquifer, in the tree or on the map, to show its wells.

![The Escalante Valley-Beryl-Enterprise aquifer in the Utah sample region](../../static/images/aquiferx/app-aquifer.webp)

A region can also be **single-unit**, with no aquifers inside it: the whole region is one aquifer, for a study area you treat as a
whole, such as one basin (see [Regions and Aquifers](../data/regions-aquifers.md#single-unit-or-with-aquifers)). Opening one shows its
wells at once, with no aquifer to click, and its saved maps and models appear right below it in the tree.

## Well markers

Each well is a dot colored by how many measurements it has of the current data type, which is water table elevation unless you pick
another (see [Data types](#data-types)). The **Wells** legend on the map gives the colors: blue for two or more, enough to draw a
record, gray for one, and red for none of this data type, though the well may have others. Pointing at a well shows its name, ID,
ground surface elevation, depth where it is known, and number of measurements.

Once you run **Analyze Trends**, the dots show each well's water level trend instead, and the legend changes to match (see
[Trends](../timeseries/trends.md)).

## Selecting a well

Click a well to select it. It gets a gold ring, and the chart panel opens under the map with its measurements. To find a well by name
or ID instead, type in **Search wells** at the top left of the map and pick it from the list, which selects the well and zooms the map
to it. Click an empty spot in the aquifer to clear the selection.

## The chart panel

![(C-36-16)29daa- 1 selected in Escalante Valley-Beryl-Enterprise, with its chart under the map and the pointer at February 1992](../../static/images/aquiferx/app-one-well.webp)

The chart plots the well's measurements of the current data type against time, with a dot at each measurement and a line through
them. The title names the data type and the well, and the unit is at the right end of the controls. Pointing at the chart shows the
date and the value under the pointer, as at February 1992 in the picture.

The checkboxes above the chart add to it. **GSE**, for water table elevation, draws the well's ground surface elevation as a dashed
line, and the gap down to the water level below it is the depth to water. **PCHIP**, checked by default, draws the line through the
dots as a smooth curve; unchecked, the line runs straight from dot to dot. **Trend Line** fits a straight line through the record, and **MAvg** draws a
moving average, over the number of months set in the box that appears beside it. [The Time Series Chart](../timeseries/chart.md)
explains each of them.

Drag the bar between the map and the chart to give the chart more room, or click the arrows at the right of its controls to open it in
a larger window. Drag across the chart to zoom to those dates, and click **Reset Zoom** to go back. **View/Edit** opens a table of the
well's measurements, where you can correct or delete them, and **Export CSV** downloads what the chart shows. Both are in
[Editing and Exporting](../data/editing.md).

## Comparing wells

To plot more wells on the same chart, **Shift-click** them, and Shift-click a selected well again to drop it. Holding **Shift** and
dragging a box selects every well inside it. The chart draws each well in its own color, with a legend underneath, and the bar above
the map names the first well and counts the others. **View/Edit** works on one well at a time.

![Two wells selected and plotted together. Both show the aquifer's decline of about 2 ft a year, with a yearly swing on top](../../static/images/aquiferx/app-two-wells.webp)

## Nested wells

Some wells share a spot on the map: nested wells, finished at different depths in one borehole or a few feet apart. Their markers lie
on top of each other, and pointing at the spot says how many more wells are there. Clicking it opens a list of them, shallowest first,
with each well's depth and number of measurements: pick one, or **Select all** to plot them together.

![Three wells of one nest, finished at 180, 264 and 302 ft, at one spot in Escalante Valley-Beryl-Enterprise](../../static/images/aquiferx/app-nested.webp){ width="452" }

## Filtering wells

An aquifer can have hundreds of wells, many with only a reading or two. The **Filter wells** settings at the bottom of the panel hide
the ones you don't need. **At least *N* measurements** hides wells with fewer measurements of the current data type, and 10 or 20
leaves the wells with a useful record, as in the picture. **Measured *from* to *to*** keeps only wells with at least one measurement
between those two years, which separates wells still being measured from wells abandoned long ago.

![Escalante Valley-Beryl-Enterprise with only the wells that have 20 or more measurements](../../static/images/aquiferx/app-filter.webp)

The filters also decide which wells the search finds and a box selects. The app remembers them between visits, so set **At least**
back to 0 to see every well again.

## Labels

The **Show on map** checkboxes turn the well markers on and off and label each aquifer and each well with its name or ID. Well labels
crowd quickly, so they are most useful zoomed in or with a filter on. The label size is in [Settings](my-data.md#settings).

## Data types

![The Data type list with the Oregon region open](../../static/images/aquiferx/panel-datatype.webp){ align=left width="300" style="margin: 0 18px 12px 0" }
So far the map and the chart have shown water table elevation. When a region holds other kinds of measurement too, such as water
quality samples, a **Data type** list appears in the control panel, under the region tree and above **Show on map**. It names each type
with its unit, and stays hidden in a region that holds water levels only.

<div style="clear: both"></div>

Picking a type changes everything at once: the marker colors count that type, the chart plots it, and the analyses use it, except
filling gaps, which works on water table elevation only. To try it, open a Sample Data region that shows the list, as Oregon does in
the picture.
