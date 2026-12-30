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

## Checking one well

The numbers above the chart tell you how close the model comes to this well's readings.

**Hidden readings** is the most useful one. When the model was made, the app hid five years of this well's readings, filled the gap both ways,
and compared the results with the hidden readings. At this well, the MC+LNN estimate was typically 4.91 ft off, and the PCHIP curve was 18.91 ft
off. So the estimate is the better choice for its long gaps.

**R²** and **RMSE** come from a second test, which covers the whole record. The app leaves out one sixth of the record at a time, estimates it
from the rest, and compares the estimates with the readings it left out. RMSE is the typical error, here 4.61 ft. An R² close to 1 means the
estimates follow the ups and downs of the readings.

To see this second test on the chart, check the **Test values** box. It is there only when **Combined** is unchecked:

![The test values of (C-37-17)14dcd- 2: hollow blue dots close to the green readings since 1979, and far from some of them before 1953](../../static/images/aquiferx/impute-test.webp)

Each hollow blue dot is the estimate for a month when the well was read, made without that reading. The farther it is from the green dot of the
same month, the larger the error. At this well, the estimates are typically about 3 ft off since 1979. Before 1953, they are about 14 ft off,
so the filled levels in those early years are less certain.

## Checking the whole aquifer

One well can do better or worse than the rest. To see how the hidden readings came out for all the wells together, click the three dots next to
the model in the region tree and choose **Get Info**. The result is at the bottom of the window:

![The Hidden Readings Check in Get Info: MC+LNN closer at 87 of the 109 wells checked](../../static/images/aquiferx/model-info.webp){ width="480" }

At Escalante, 109 wells had enough readings for the check, and MC+LNN came closer to the hidden readings at 87 of them. So imputation should
make the maps of this aquifer more accurate, mostly in years when many wells weren't read. To use the model, set **Data Source** to
**Imputed Data** when you run Spatial Analysis (see [Making Maps from Imputed Data](maps.md)).

If PCHIP comes closer at most of your wells, imputation doesn't help in your aquifer. Leave **Data Source** on **Measurements**, and the maps
will use the PCHIP curve in the gaps instead of the model.

## Managing models

Click the three dots next to a model to open its menu:

- **Edit** renames the model.
- **Get Info** shows its settings, how many wells were filled, and how well it did.
- **Delete** deletes the model, after you confirm.

Models in the Sample Data can't be renamed or deleted.
