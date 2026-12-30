# Running an Imputation

Impute Gaps fills the well records of one aquifer at a time.

![The Impute Gaps icon, a magic wand](../../static/images/aquiferx/button-impute.webp){ align=left width="44" style="margin: 0 18px 12px 0" }

To start, open an aquifer in My Data, with water table elevation as the data type. Then click the **Impute Gaps** icon, the magic wand shown
here, at the top right of the window.

<div style="clear: both"></div>

The Sample Data can't be changed. If you click the icon there, the app offers to copy the region to My Data. Click **Copy to My Data**, open
the aquifer in the copy, and click the icon again.

The icon opens the Impute Gaps window, which has two steps.

## Wells and options

The first step shows the wells' records and lets you choose what to fill:

![The first step of the Impute Gaps wizard on Escalante Valley-Beryl-Enterprise](../../static/images/aquiferx/impute-wizard.webp){ width="800" }

The top chart shows the record of each well, and the bottom chart shows how many wells were read in each half of the year. In both, the
wells that will be filled are in color and the rest are in gray. You can keep the suggested settings or change
them:

- **Min Observations / Well** and **Min Time Span / Well (years)** choose which wells to fill, as they do in Spatial Analysis (see
  [Which wells](../spatial/running.md#which-wells)). A well that is left out can still be a neighbor and help to fill the others.
- **Fill beyond each record for up to (years)** sets how far to go before each well's first reading and after its last. With more years,
  wells stay on the maps longer, but the filled values get further from any reading.
- **Check** tests the result on your own wells. It hides five years of readings from each well, fills them again, and compares. The run
  takes longer, but you learn how far to trust the filled values (see
  [Reading the Results](results.md#the-hidden-readings-check)).

## Title and run

In the second step, give the model a title and check your options:

![The second step of the Impute Gaps window: the title, a summary of the options, and Run Imputation](../../static/images/aquiferx/impute-title.webp){ width="640" }

You can keep the suggested title. Here it is `mc_lnn_2`, because the copy of the Utah sample already has a model named `mc_lnn`. Then click
**Run Imputation**. For the 213 wells at Escalante, the run took about a minute on a laptop.

When it finishes, the window tells you how many wells were filled and how the check came out:

![Imputation Complete: 213 wells filled, and MC+LNN closer than PCHIP at 87 of the 109 wells checked](../../static/images/aquiferx/impute-done.webp){ width="640" }

In this run, MC+LNN filled 155 of the 213 wells. The other 58 couldn't be filled that way, so they have the PCHIP curve in their gaps. In the
check, MC+LNN was closer to the hidden readings than the PCHIP curve at 87 of the 109 wells that could be checked.

The result is saved as a **model**, listed under the aquifer in the region tree. Click **View Results** to open it (see
[Reading the Results](results.md)).
