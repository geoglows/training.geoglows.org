# Reading the Results

Once a model is saved, open it to check its fills before you rely on them. The chart shows each well's filled series against its
readings, with R² and RMSE from readings hidden while fitting, and Get Info gives the hidden-readings check for the aquifer as a whole.
A model you trust can then stand in for the readings when you make water table maps.

## Opening a model

A saved model appears in the tree under its aquifer, next to the aquifer's water table maps. Some Sample Data aquifers have one, named
`mc_lnn` and built with the default settings, among them Escalante Valley-Beryl-Enterprise in the Utah sample. Click a model to open it,
and click it again to close it. A dot marks the open model. Pointing at a model shows its months, how many wells it fills and how many
of them by MC+LNN, and when it was made.

While a model is open, the map colors each well by how the model filled it, in the chart's colors: blue for MC+LNN, red for PCHIP and
held readings only, and gray for a well not in the model. The Wells legend switches to these three colors, and pointing at a well says
which it is. In Escalante that gives 155 blue wells, 58 red and 500 gray.

With a model open and one well selected, the chart shows the model's series for that well instead of its readings. A band across the
top names the model, holds the **Combined** checkbox, and gives the well's R² and RMSE (see
[How MC+LNN Works](method.md#the-fit-statistics)) and the result of its hidden-readings check (see
[below](#the-hidden-readings-check)). For a well MC+LNN couldn't fill, the band reads *PCHIP and held readings only*, and pointing at it
gives the reason. The chart then shows the well's saved series, with no **Combined** checkbox, since there is no MC+LNN line to compare.
For a well the model left out, the band reads *This well is not in the model* and names the setting it misses. With two or more wells
selected, the chart goes back to the readings.

## MC+LNN's estimate

When a model opens, **Combined** is unchecked. The chart shows MC+LNN's estimate for every month in blue, the PCHIP curve through the
readings in red, and the readings as green dots. The estimate comes from the regression fitted to all the well's readings, and in a gap
of 6 months or more it is what the model saved. Over the months with readings, the blue line shows how closely that regression follows
the record.

![The same well with Combined and Test values unchecked: MC+LNN's estimate for every month beside the readings and their PCHIP curve](../../static/images/aquiferx/impute-separate.webp)

**Test values**, next to **Combined** and unchecked to start with, adds MC+LNN's test values as hollow blue dots, one for each month with
readings. Each one is the value predicted with that sixth of the record hidden (see [How MC+LNN Works](method.md#the-readout)). The R²
and RMSE in the band compare these dots with the readings. At 3ddc- 1, the dots sit within a few feet of the readings through 2012.
From 2013 on they sit above the readings each March, by 1 ft in 2013 and by 33 ft in 2026. Fitted on the readings up to 2012, the
regression didn't foresee how fast the well fell after that. Those misses make up most of the well's RMSE of 6.77 ft.

A reading inside the model's months is placed on the nearest first of the month. A reading outside them keeps its date, and the axis
stretches out to it.

## The filled series

With **Combined** checked, the chart shows the series the model saved, colored by how each month was filled: red for PCHIP, blue for
MC+LNN, and dashed gray for a held reading, with the readings as green dots (see
[How MC+LNN Works](method.md#the-saved-series)).

![The Escalante model on (C-36-16) 3ddc- 1 with Combined checked: PCHIP in red, MC+LNN in blue](../../static/images/aquiferx/impute-combined.webp)

(C-36-16) 3ddc- 1 in Escalante was read 82 times from December 1953 to March 2026, and from 1979 on once a year, in March. Each gap
between those readings is a year long, so from 1979 on MC+LNN fills eleven months of every year and PCHIP keeps the months with
readings. MC+LNN also fills the ten years before December 1953, and the months of 2026 after the last reading. At the scale of the whole
record, the red (one month a year) barely shows. The figure in [Gaps in Well Records](gaps.md#what-impute-gaps-does) shows the pieces
over a few years.

## The chart's controls

Some of the chart's controls change while a model is on the chart:

- **MAvg** draws a moving average of the saved series as a dashed orange line, with its window in **months**, using the same Gaussian
  weights as on the readings' chart (see [The Time Series Chart](../timeseries/chart.md#moving-average)). It is offered when
  **Combined** is checked.
- **GSE** draws the well's ground surface elevation, in either view.
- **PCHIP**, **Trend Line** and **View/Edit** are hidden until you close the model.
- **Export CSV** saves the well's monthly series as `<well>_model_<model>.csv`, with the columns Date, Value (the saved series), Filled
  by (PCHIP, MC+LNN or held reading) and MC+LNN (its estimate fitted to all the readings, empty for a well MC+LNN couldn't fill).

Pointing at the chart shows the month and each value, to two decimals. Under the chart, **Processing Log** opens the log of the run that
made the model, with a line for each well and its check.

## The hidden-readings check

The last item in the band compares MC+LNN with readings it never saw (see
[How MC+LNN Works](method.md#the-hidden-readings-check)). For 3ddc- 1 it reads *Hidden readings: MC+LNN 1.22 · PCHIP 2.04 ft*. The run
hid five years of the well's record, the five readings from March 1979 to March 1983, and filled the well again without them. Then it
compared that fill, and the PCHIP curve across the gap, with the hidden readings. The numbers are the RMSE of each. Pointing at the item
gives the dates and how many readings were scored. A well with too few readings around the middle of its record shows
*No hidden-reading check*.

Get Info gives the same comparison for the aquifer: how many wells were checked, at how many MC+LNN came closer than PCHIP, and the
median RMSE of each. For Escalante, MC+LNN came closer at 87 of the 109 wells checked, with a median RMSE of 1.47 ft, against PCHIP's
2.39 ft.

The check covers a long gap in the middle of a record. Maps made from the measurements fill such a gap with the PCHIP curve. So where
MC+LNN came closer at most wells, maps made from the model fill those gaps better.

## Managing models

Click the three dots next to a model to open its menu:

- **Edit** renames the model, and its file too.
- **Get Info** shows the model's title, code, aquifer and date. It also shows its settings (the months it covers, the wells it fills,
  the limit beyond each record, and PCHIP for gaps under 6 months and MC+LNN for longer ones), how many wells it fills, how many by
  MC+LNN and how many by PCHIP and held readings only, the median R² and RMSE of the MC+LNN wells, and the hidden-readings check for the
  aquifer.
- **Delete** deletes the model, after you confirm.

You can open Sample Data models and look at them, but you can't rename or delete them.

A model made before November 2026 used an older method, an extreme learning machine driven by soil moisture. It is listed crossed out,
marked *older method*, and can no longer be opened. Clicking it offers to delete it. Run Impute Gaps again to replace it. Maps made from
it keep working, because a map stores its own values.

## Using a model for water table maps

In Spatial Analysis, an aquifer with a saved model offers a **Data Source** choice: **Measurements** or **Imputed Data**. With Imputed
Data, each map takes its well values from the chosen model's saved series instead of from the readings. **Direct** takes the series'
value in the map's month, and **Moving Average** takes a moving average of it over a window you set. The wells on the maps are the
model's wells, and each one keeps a value as long as its series runs, so the same wells stay on the maps from one year to the next. The
Sample Data maps named `wte_kriging_mc_lnn` were made this way, with Direct (see
[Running a Spatial Analysis](../spatial/running.md)).

## Reading a model with care

MC+LNN's fills are estimates, so check a model before you rely on it.

- Start with the hidden-readings check, in Get Info for the aquifer and in the band for each well. It tests MC+LNN in a long gap, where
  the neighbors may be estimates themselves.
- For the wells that matter to you, uncheck **Combined**, check **Test values**, and see how the dots sit against the readings. Where they
  miss by a wide margin in some stretch of the record, the values in the gaps of that stretch are doubtful too.
- R² and RMSE come from estimates made with a sixth of the record left out at a time. The first and last sixths are predicted from the
  rest only, so a well whose level changed direction late in its record can score poorly even where its gaps are filled well. 3ddc- 1
  is an example.
- Values before a well's first reading and after its last follow the neighbors and the seasons, up to the limit you set. A change that
  reached the well but not its neighbors doesn't show in them.
- The same readings and settings always give the same model, so running it again changes nothing. To see how much a well depends on its
  readings, edit or remove a doubtful reading, of the well or of a neighbor, and run Impute Gaps again under a new title.
