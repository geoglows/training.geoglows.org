# Reading the Results

Each run of Impute Gaps saves a **model**, which holds the filled records of the aquifer's wells. This page shows how to look at the filled
records, and how to tell how far you can trust them.

## Opening a model

Click a model in the region tree to open it, and click it again to close it. To try one from the Sample Data, open
**Escalante Valley-Beryl-Enterprise** in the Utah region and click **mc_lnn**.

The colors of the wells on the map show how each one was filled:

![The wells at Escalante with the model open, colored by how each was filled](../../static/images/aquiferx/model-wells.webp){ width="600" }

Blue wells were filled by MC+LNN. Red wells couldn't be, so they have only the PCHIP curve and held readings. Gray wells aren't in the model.
Click a well to see its record in the chart.

## MC+LNN's estimate

The chart first shows the MC+LNN estimate in blue, the PCHIP curve in red, and the readings as green dots:

![MC+LNN's estimate for (C-37-17)14dcd- 2, beside the readings and their PCHIP curve](../../static/images/aquiferx/impute-separate.webp)

This lets you compare the two. Where the well was read often, they are close together. The well wasn't read from 1962 to 1976, and there they
differ. The PCHIP curve runs flat across the gap, because the readings on its two sides are at the same level. The MC+LNN estimate shows
the water level rising 8 to 10 ft in 1969 and again in 1973, because two of the well's neighbors rose in those years.

## The filled record

The MC+LNN estimate covers every month, but the model uses it only where it is needed. Where the readings are less than 6 months apart, the
model keeps the PCHIP curve. In longer gaps, it uses the estimate. To see the two put together, check the **Combined** box above the chart:

![The filled record of (C-37-17)14dcd- 2 with Combined checked](../../static/images/aquiferx/impute-combined.webp)

This is the well's filled record. When you make maps from the model, Spatial Analysis takes the water levels from it. The parts from the PCHIP
curve are red, and the parts from MC+LNN are blue. The dashed gray line is a held level, which is one level repeated because there is no
estimate to use. Here it covers the years up to 1949, when too few of the well's neighbors were read (see
[How MC+LNN Works](method.md#beyond-the-record)).

To save the record to a file, click **Export CSV**.

## The hidden-readings check

The numbers above the chart tell you how good the estimates are. The most useful one is **Hidden readings**. The app hid five years of this
well's readings, filled them again, and compared. The typical error was 4.91 ft for MC+LNN and 18.91 ft for PCHIP, so MC+LNN did much better here.

**R²** and **RMSE** compare the estimates with all of the well's readings. RMSE is the typical size of the error, and an R² close to 1 means
the estimates follow the readings well (see [How MC+LNN Works](method.md#the-fit-statistics)). To see where the errors are, uncheck
**Combined** and check **Test values**. Each hollow dot is an estimate made without the reading next to it. Where the dots are far from the
readings, don't rely on the filled values nearby.

To see the check for the whole aquifer, click the three dots next to the model and choose **Get Info**. At Escalante, MC+LNN was closer than
PCHIP at 87 of the 109 wells checked. If it is closer at most of your wells too, the model fills long gaps better than the maps you made from
the measurements do.

## Managing models

Click the three dots next to a model to open its menu:

- **Edit** renames the model.
- **Get Info** shows its settings, how many wells were filled, and how well it did.
- **Delete** deletes the model, after you confirm.

Models in the Sample Data can't be renamed or deleted.
