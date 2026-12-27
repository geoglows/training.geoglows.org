# Making Maps from Imputed Data

Once Impute Gaps has filled an aquifer's well records, you can make water table maps from them. In the long gaps, the maps then use
MC+LNN's estimates in place of the PCHIP curve. This page shows how to make the maps, and how to compare them with the maps from the
measurements.

## Making the maps

Open the aquifer and click **Spatial Analysis**, as you did in Part 4 (see [Running a Spatial Analysis](../spatial/running.md)). At the top
of the Temporal step, set **Data Source** to **Imputed Data**. If the aquifer has more than one model, pick one from the list next to the
buttons.

![The Temporal step on Escalante Valley-Beryl-Enterprise with Imputed Data chosen](../../static/images/aquiferx/map-wizard-imputed.webp){ width="800" }

The rest of the wizard works the same way, with a few differences:

- **Dates:** a blue band on the first chart shows the months the model covers, here nearly the whole chart. Start Year and End Year accept only years whose map date
  falls inside those months.
- **Wells:** the settings for choosing wells and for holding readings are gone. The maps use every well in the model. Each one stays on the
  maps for its whole record, and for up to 10 years before and after it unless you changed that limit when you ran Impute Gaps.
- **Temporal Method:** **Direct**, the default, takes the model's value in the map's month. **Moving Average** takes a moving average of the
  model's monthly values, with the same weights and window as for the measurements.
- **Title:** it starts as `kriging`, the same as for the measurements. If the aquifer already has maps with that title, change it, for
  example to `kriging_mc_lnn`.

Some Sample Data aquifers come with maps made this way. They are named `wte_kriging_mc_lnn` in the tree.

## Comparing with the maps from the measurements

The storage change chart shows how much the filled values matter. Open one set of maps, then hold Shift and click the other set in the tree
to add its curve (see [Storage Change](../spatial/storage.md#comparing-sets-of-maps)).

![The storage change of two sets of Escalante maps, from the filled records and from the measurements](../../static/images/aquiferx/map-storage.webp)

This chart compares two sets of maps of Escalante Valley-Beryl-Enterprise. `kriging` was made from the measurements, and `kriging_mc_lnn`
from the filled records, both with the default settings. From 1941 to 1999, the maps from the filled records lose 985,000 acre-ft, 5% less
than the maps from the measurements. The two curves differ from the start: by 1946 the filled records gain 36,000 acre-ft, where the
measurements barely change.

Both curves take their largest step from 1988 to 1989. Impute Gaps doesn't remove that step, because it comes from wells leaving the maps.
Many wells were last read in 1978, and by default both sets of maps keep a well for only 10 years after its last reading (see
[Storage Change](../spatial/storage.md#reading-the-curve)).
