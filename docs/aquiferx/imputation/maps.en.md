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

Imputation changes a map most where wells have long gaps around its date. The East Side Aquifer in California, the example in
[Part 6](../case-studies/east-side.md), has seven wells that weren't read for nine years, from August 1996 to 2005. These are two maps of
its northern end for December 1998, in the middle of that gap:

![The north of the East Side Aquifer in December 1998: the map from the measurements is much lower around seven wells than the map from the filled records](../../static/images/aquiferx/imputed-maps.png)

At these wells, the water level is low in August and typically 38 ft higher by December. The last reading before the gap was taken in August,
and at six of the seven wells so was the first reading after it. The PCHIP curve joins the two, so it stays at the August level all year
round, and the December map from the measurements comes out too low there.

About 20 other wells in the aquifer were read that winter. MC+LNN uses wells like these to put the winter rise back, so the map from the
filled records is up to 55 ft higher. In the app's check, which hides five years of readings and fills them again, MC+LNN came closer than PCHIP at all seven
wells. It was typically 11 ft off, and PCHIP was 33 ft off (see [Reading the Results](results.md#the-hidden-readings-check)).

If most of your wells were read every year around the date of your maps, the two sets will be nearly the same.

To compare two sets of your own, put their storage change on one chart: open one set, then hold Shift and click the other (see
[Storage Change](../spatial/storage.md#comparing-sets-of-maps)).
