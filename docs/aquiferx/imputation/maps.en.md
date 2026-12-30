# Making Maps from Imputed Data

Once you have run Impute Gaps, you can make water table maps from the filled records. This page shows how to make these maps, and how they
differ from maps made without imputation.

## Making the maps

Open the aquifer and click **Spatial Analysis**, as you did in Part 4 (see [Running a Spatial Analysis](../spatial/running.md)). At the top
of the first step, set **Data Source** to **Imputed Data**. If the aquifer has more than one model, pick one from the list next to the
buttons.

![The Temporal step on Escalante Valley-Beryl-Enterprise with Imputed Data chosen](../../static/images/aquiferx/map-wizard-imputed.webp){ width="800" }

These settings work a little differently with a model:

- **Wells.** You don't choose wells here, because you already chose them when you ran Impute Gaps. The maps use the wells in the model.
- **Start Year and End Year.** The app suggests the same years as it does without imputation, and you can change them. A model ends at the
  last reading the aquifer had when you ran Impute Gaps.
- **Temporal Method.** Keep **Direct** to map the water level in the month of each map, taken from the filled records. To map the longer-term
  change, choose **Moving Average**, which averages the levels over several months first.

Click **Next** and go through the other steps as you did in Part 4. In the last one, **Title & Run**, the app suggests the title `kriging`, as
it does without imputation. Add the name of the model, as in `kriging_mc_lnn`, so you can tell the two sets of maps apart in the region tree.
Then click **Run Analysis**.

Some aquifers in the Sample Data come with maps made this way, listed as `wte_kriging_mc_lnn`.

## Comparing maps with and without imputation

Imputation changes a map most where wells have long gaps around its date. The East Side Aquifer in California, the example in
[Part 6](../case-studies/east-side.md), has seven wells that weren't read for nine years, from August 1996 to 2005. The first two maps show
the water table around these wells in December 1998, in the middle of that gap. The third is the difference between them, which is how much
higher the water table is with imputation:

![The water table around seven wells in December 1998: a deep low without imputation, most of it gone with imputation, and the difference, up to 55 ft](../../static/images/aquiferx/imputed-maps.png)

Without imputation, there is a deep low in the water table around the wells in the north. With imputation, most of it is gone. The time
series of wells A and B show why:

![Wells A and B from 1994 to 2010: across the gap, the PCHIP curve stays at the August level, and the filled record rises every winter](../../static/images/aquiferx/imputed-wells.png)

At both wells, the water level goes down in summer and comes back up in winter. In the years with readings in both months, December is
typically 48 ft higher than August at well A, and 36 ft higher at well B. The last reading before the gap was taken in August, and so was the
first one after it. The PCHIP curve joins the two and stays at the August level for nine years, so without imputation, the December 1998 map
is too low here.

The filled record rises every winter, because MC+LNN follows other wells that were read in those years. In December 1998, it is at −35 ft at
well A, and the PCHIP curve is at −104 ft. In the app's check, which hides five years of readings and fills them again, MC+LNN came closer than
PCHIP at all seven wells. It was typically 11 ft off, and PCHIP was 33 ft off (see [Reading the Results](results.md#checking-one-well)).

If most of your wells were read every year around the date of your maps, the maps with and without imputation will be nearly the same.

To compare two sets of your own, put their storage change on one chart: open one set, then hold Shift and click the other (see
[Storage Change](../spatial/storage.md#comparing-sets-of-maps)).
