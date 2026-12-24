# Editing and Exporting

This page shows how to correct or delete measurements, and how to export your data. You can edit a well's measurements in a table, or right
on the chart.

Saved changes can't be undone, so back up first if you might want the original values again. You can't edit Sample Data. If you try, the app
offers to copy the region to My Data, where you can make the change.

## The measurement table

With one well selected, click **View/Edit** in the chart panel to open **Edit Measurements**. It lists every measurement of the current
data type, by date.

- To change a value, type the new one in its box.
- To delete a measurement, click the bin at the end of its row. The row is crossed out. Click the bin again to bring it back.
- **Save Changes** saves your edits and deletions together. **Cancel** leaves the record as it was.

### Finding outliers

The table also helps you find values that may be wrong. It compares each value with the others within about two years of it, and shows a value
in red if it is very different from them. The number of outliers is at the top right.

![The measurement table of a well, with the outlier check](../../static/images/aquiferx/edit-table.webp){ width="704" }

In the picture, the value for January 1986 is 0, while the values around it are about 8 to 11 ft. It is probably a missing reading that
was entered as zero, so it should be deleted.

The check is based on the **interquartile range (IQR)**, a common measure of how spread out a set of values is. If you sort the nearby values
from lowest to highest, the IQR is the range covered by the middle half of them. A value is marked as an outlier if it is above or below
that middle half by more than a set number of IQRs.

The **Outlier threshold** slider sets that number, from 1 to 5. It starts at 3. Move it left to mark more values, or right to mark only the
most extreme ones.

An outlier isn't always a mistake. The water level may really have changed, for example because of pumping, or because the well is measured in
both wet and dry seasons. Look at the value on the chart before you delete it.

## On the chart

![The menu of a measurement on the chart](../../static/images/aquiferx/edit-point-menu.webp){ align=right width="260" }

Right-click a measurement's dot on the chart to open its menu:

- **Edit** opens a box with the date and value. Type the new value and press **Enter** or click **Save**.
- **Delete** asks you to confirm, then deletes the measurement.

Each change is saved right away. This is the quickest way to deal with one bad reading you can see on the chart.

<div style="clear: both"></div>

## Removing data in bulk

You can also delete a whole set of data at once, instead of one measurement at a time. How you do it depends on what you want to delete:

- **A region or an aquifer.** Point at its name in the region tree. Three dots appear beside it. Click them to open a menu, and choose **Delete**.
  This also deletes the wells and measurements in it (see
  [Regions and Aquifers](regions-aquifers.md#editing-a-region)).
- **A custom data type and all its measurements.** In the Add Data window, click the gear on the **Measurements** card, and delete the type
  there (see [Water Quality](water-quality.md#custom-data-types)).

If you want to replace old data with a new file, you don't need to delete the old data first. Import the new file and choose
**Replace all**:

- **For measurements**, this deletes the region's measurements of the types in the new file (see
  [Measurements](measurements.md#measurements-already-in-the-region)).
- **For wells**, it deletes all the region's wells and their measurements (see [Wells](wells.md#uploading-a-wells-file)).
- **For aquifers**, it deletes all the region's aquifers, wells and measurements (see
  [Regions and Aquifers](regions-aquifers.md#adding-aquifers)).

## Exporting

**Export CSV** in the chart panel saves the selected wells' measurements to a CSV file: one row per measurement, with its date as
YYYY-MM-DD, its value, and the well ID, well name and aquifer ID, so the file can be imported again. The file is named after the first
well and the data type. If a gap-filling model is open for one well, it saves the model's monthly series instead (see
[Reading the Results](../imputation/results.md#mclnns-estimate)).

To take a whole region somewhere else, click the three dots beside it in the region tree and choose **Download**. To take all of My Data,
click **Back up**. Both make a zip file of
the region's own files. Other software can read it, and Aquifer Analyst can restore it (see
[Sample Data and My Data](../start/my-data.md#backing-up-and-restoring)).
