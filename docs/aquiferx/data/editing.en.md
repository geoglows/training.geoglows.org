# Editing and Exporting

You can change or delete measurements in a table of a well's record, or right on the chart. Saved changes can't be undone, so back up
first if you might want the original values again. In a Sample Data region, editing first offers to copy the region to My Data, where
you can make the change.

## The measurement table

With one well selected, click **View/Edit** in the chart panel to open **Edit Measurements**. It lists every measurement of the current
data type, by date.

- To change a value, type the new one in its box.
- To delete a measurement, click the bin at the end of its row. The row is crossed out. Click the bin again to bring it back.
- **Save Changes** saves your edits and deletions together. **Cancel** leaves the record as it was.

The **Outlier threshold** box marks values that are far from the measurements around them in time. For each value, the app takes the
measurements within two years on either side (or the six nearest, if there are fewer), leaving out the value itself. From their
quartiles Q1 and Q3 and their interquartile range IQR = Q3 − Q1, the value is marked if it is below Q1 − k·IQR or above Q3 + k·IQR. The
slider sets k from 1 to 5, starting at 3, and the number of marked values is shown at the right.

![The measurement table of a well, with the outlier check](../../static/images/aquiferx/edit-table.webp){ width="704" }

Because each value is compared with its neighbors in time, a long rise or fall is not marked. At the well in the picture, the water
table fell from an elevation of 23 ft in 1960 to about 0 by 2000 and has stayed there, and the check marks 2 of its 61 values. The
value of 0 in January 1986, more than 9 ft below the values around it, is most likely a missing reading stored as zero: DWR's record
gives the depth to water that day as 140.1 ft, the same as the ground surface elevation. The other, 2.0 ft in November 2021, is only
2.2 ft above the median of its neighbors, but five of the six lie within 0.7 ft of each other, so even a small step stands out. With the
slider at 4, only the 1986 value is marked. A marked value may be a real event, such as a pumping test, so look at it on the chart
before you delete it.

In a well read in two seasons, the check can mark ordinary readings. Well 901, in the East Side Aquifer, is read each August, often
twice, and again in November or December, when the water level is about 38 ft higher. Most of the neighbors of a December reading are
then August readings, so the check marks some December readings, such as −19.9 ft on December 2, 1998. Yet the December readings a
year before and a year after are −28.5 and −28.3 ft.

## On the chart

![The menu of a measurement on the chart](../../static/images/aquiferx/edit-point-menu.webp){ align=right width="260" }

Right-click a measurement's dot on the chart to open its menu:

- **Edit** opens a box with the date and value. Type the new value and press **Enter** or click **Save**.
- **Delete** asks you to confirm, then deletes the measurement.

Each change is saved right away. This is the quickest way to deal with one bad reading you can see on the chart.

<div style="clear: both"></div>

## Removing data in bulk

To remove a lot of data at once, use these, where the data came in or in the region tree:

- **Replace all**, when importing measurements, deletes the region's measurements of the types you are importing (see
  [Measurements](measurements.md#measurements-already-in-the-region)).
- **Replace All**, when importing wells or aquifers, deletes the region's wells and measurements, and for aquifers the aquifers too (see
  [Wells](wells.md#uploading-a-wells-file) and [Regions and Aquifers](regions-aquifers.md#adding-aquifers)).
- **Custom Data Types** deletes a custom type with all its measurements (see
  [Water Quality](water-quality.md#custom-data-types)).
- **Delete** in the menu of an aquifer or a region in the tree (see
  [Regions and Aquifers](regions-aquifers.md#editing-a-region) and [Exploring a Region](../start/exploring.md#the-region-menu)).

## Exporting

**Export CSV** in the chart panel saves the selected wells' measurements to a CSV file: one row per measurement, with its date as
YYYY-MM-DD, its value, and the well ID, well name and aquifer ID, so the file can be imported again. The file is named after the first
well and the data type. If a gap-filling model is open for one well, it saves the model's monthly series instead (see
[Reading the Results](../imputation/results.md#mclnns-estimate)).

To take a whole region somewhere else, use **Download** in the region's menu, or **Back up** for all of My Data. Both make a zip file of
the region's own files. Other software can read it, and Aquifer Analyst can restore it (see
[Sample Data and My Data](../start/my-data.md#backing-up-and-restoring)).
