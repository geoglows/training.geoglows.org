# Making Maps from Imputed Data

Once you have run Impute Gaps, you can make water table maps from the filled records. This page shows how to make the maps, and how to
compare them with the maps from the measurements.

## Making the maps

Open the aquifer and click **Spatial Analysis**, as you did in Part 4 (see [Running a Spatial Analysis](../spatial/running.md)). At the top
of the first step, set **Data Source** to **Imputed Data**. If the aquifer has more than one model, pick one from the list next to the
buttons.

![The Temporal step on Escalante Valley-Beryl-Enterprise with Imputed Data chosen](../../static/images/aquiferx/map-wizard-imputed.webp){ width="800" }

The rest works as it does for measurements, with a few differences:

- **Dates.** You can choose only dates that the model covers.
- **Wells.** The maps use every well in the model, so there are no settings for choosing wells.
- **Temporal Method.** **Direct** uses the model's value for the month of the map. **Moving Average** smooths the values first.
- **Title.** The app suggests `kriging`, as it does for measurements. If the aquifer already has maps with that title, use another one, such
  as `kriging_mc_lnn`.

Some aquifers in the Sample Data come with maps made this way, listed as `wte_kriging_mc_lnn`.

## Comparing with the maps from the measurements

To see how much the filled records change the result, put the storage change of both sets on one chart. Open one set, then hold Shift and
click the other (see [Storage Change](../spatial/storage.md#comparing-sets-of-maps)).

![The storage change of two sets of Escalante maps, from the filled records and from the measurements](../../static/images/aquiferx/map-storage.webp)

At Escalante, the two curves stay close. From 1941 to 1999, the maps from the filled records (`kriging_mc_lnn`) show a loss of
1,033,000 acre-ft, and the maps from the measurements (`kriging`) show a loss of 1,038,000 acre-ft.

Both curves drop sharply from 1988 to 1989. Filling the gaps doesn't change that, because the drop comes partly from wells that leave the
maps that year (see [Storage Change](../spatial/storage.md#reading-the-curve)).
