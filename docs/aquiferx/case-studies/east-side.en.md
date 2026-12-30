# The East Side Aquifer, Salinas Valley

This case study takes one aquifer through the app from start to finish: two of its wells, the trends of all of them, water table maps
from the measurements, a gap-filling model, maps from the model, the storage change of both sets of maps, and a cross section. The East
Side Aquifer is a subbasin of the Salinas Valley groundwater basin in Monterey County, California (Bulletin 118 number 3-004.02). It is a
strip of 233 km² (57,600 acres) along the foot of the Gabilan Range, from Salinas to Gonzales. Its water levels come from California
DWR's Periodic Groundwater Level Measurements, the same records Part 2 imports.

Each step links to the page that covers it in full. The numbers are the ones the app gives for this data, and if you run it yourself
with the same settings, you get the same maps and model.

## The region

If you worked through Part 2, the Monterey County region is already in your My Data (see
[Regions and Aquifers](../data/regions-aquifers.md)). If not, download
[monterey-county.zip](../../static/files/aquiferx/monterey-county.zip), which is the region as Part 2 leaves it. Switch the panel to
**My Data** and click **Restore** (see [Sample Data and My Data](../start/my-data.md#backing-up-and-restoring)). Restore adds the region
and leaves the rest of My Data as it is.

Open Monterey County, then East Side Aquifer. It has 41 wells, with 3,100 readings from January 1916 to June 2026.

## Two wells

Click well 901, near Salinas at the aquifer's northwest end. Then Shift-click 10410, near Gonzales at the southeast end, to chart both
(see [Exploring a Region](../start/exploring.md)).

![The East Side Aquifer with wells 901 and 10410 selected and labeled, and their records on the chart](../../static/images/aquiferx/case-wells.webp)

Both wells are lower now than when they were first read, but they fell at different times. At 10410, the red curve, the level dropped about
25 ft around 1960 and has stayed about the same since. At 901, the blue curve, it kept falling until the early 1990s. The level was 24 ft
above sea level in 1944 and about 50 ft below sea level in December 1990. It has come back part of the way since then.

The zigzag in the blue curve comes from the seasons. For most of its record, 901 was read in August and again in November or December, and
the August level is typically about 40 ft lower. This is common where wells pump water for crops in summer.

## Trends

Click **Analyze Trends** at the top right (see [Trend Analysis](../timeseries/trends.md)). Each well takes a color that shows how fast its
level has risen or fallen over the last 30 years:

![The wells colored by their trends over 30 years](../../static/images/aquiferx/case-trends-30.webp)

More wells are falling than rising: 19 of the 41 are in Decline, and 13 are in Increase or Extreme Increase. Of the two wells above, 10410 is
in Static, and 901 is in Increase, because its lowest levels came before these 30 years.

To look at the last 10 years, click the **−** next to **Window**, beside the Analyze Trends button, until it shows **10 yr**:

![The same wells over 10 years](../../static/images/aquiferx/case-trends-10.webp)

Now 34 of the 41 wells are rising. Water levels in the aquifer fell from 1998 to 2014, stayed low for a few years, and have risen since. The
30-year window covers both the fall and the rise, and the 10-year window covers mostly the rise.

The window always ends on the day you open it, so your counts may differ a little.

## Maps from the measurements

Click **Spatial Analysis** and run it with the defaults (see [Running a Spatial Analysis](../spatial/running.md)):

- Most readings fall in December (38%), so the maps are dated December 1, one a year from 1953 to 2025: 73 maps.
- 36 wells have 5 or more readings spread over 5 years or more, and 5 are left out. Each well's first and last readings are held for up
  to 10 years.
- **Nested Wells** finds one place: two wells 4.3 m apart, finished at 370 and 680 ft. It keeps the 370 ft well, whose readings
  differ from those of nearby wells by 5.2 ft, against 22.6 ft for the other (see [Running a Spatial Analysis](../spatial/running.md#nested-wells)).
- Kriging on 50 columns makes a grid of 50 by 49 cells about 620 m on a side, 602 of them inside the outline.

The run takes a few seconds and opens the maps, with the storage change chart below them.

![The maps from the measurements in December 1992, with their storage change curve](../../static/images/aquiferx/case-map-1992.webp)

December 1992 is the lowest map. The water table runs from 73 ft at the southeast end to −100 ft in the low near Salinas. With a storage
coefficient of 0.1 (see [Storage Change](../spatial/storage.md)), the storage curve shows the aquifer losing about 280,000 acre-ft from
December 1953 to December 1992. That is a fall of 48.5 ft averaged over its 57,600 acres. The losses came in spells, in 1959 to 1962, in
1976 and 1977, and in 1984 to 1992, and the years after each spell made up part of it, as in 1963, 1978 and 1983. After 1992 the curve
rose to −148,000 acre-ft by 1998, fell to −260,000 in 2014 and stayed near there until 2018, and stood at −152,000 in December 2025.
Nearly half the water lost by 1992 had come back.

## A step that is not water

The largest one-year fall on the curve, 53,000 acre-ft, comes from December 1979 to December 1980. Turn on **Active Wells** on the map's
card and step from 1979 to 1980 (see [Viewing the Maps](../spatial/maps.md#what-the-map-shows)). Seven wells near Salinas turn from gray
to green.

![December 1979 with Active Wells on](../../static/images/aquiferx/case-active-1979.webp){ width="49%" }
![December 1980: seven more wells near Salinas are on the map](../../static/images/aquiferx/case-active-1980.webp){ width="49%" }

The seven were first read in August 1990, at levels between −54 and −113 ft. The hold carries each first reading back 10 years, so from
the 1980 map on, they bring 1990's levels into the low near Salinas, which earlier maps drew from fewer wells. The 21 wells on both maps
changed by +0.1 ft at the median from 1979 to 1980. The low did deepen through the 1980s, as 901's December level fell from −17 to −50 ft.
But the maps show the seven wells' share of that fall all at once, in 1980.

A smaller step of the same kind comes in 2005, when five wells first read in March 2015 join the maps. The curve gains 20,000 acre-ft,
while the wells already on the maps changed by −0.1 ft at the median. Before you read a step in a storage curve as water gained or lost,
use Active Wells to check whether wells joined or left the maps that year (see
[Storage Change](../spatial/storage.md#reading-the-curve)).

## Filling the gaps

Click **Impute Gaps** and run it with the defaults (see [Running an Imputation](../imputation/running.md)). It fills the same 36 wells,
all of them by MC+LNN, in about 15 seconds on a laptop. In the hidden-readings check, MC+LNN came closer than PCHIP at 27 of the 29 wells
checked, with a median RMSE of 7.92 ft against PCHIP's 16.39 ft (see
[Reading the Results](../imputation/results.md#checking-one-well)).

![The model on well 1825 with Combined checked: readings, PCHIP and MC+LNN](../../static/images/aquiferx/case-impute.webp)

Well 1825, near Salinas, was read each August and December from 1990, with no readings from August 1996 to August 2005. Across that gap,
PCHIP joins two August lows and stays near −84 ft, so on the maps from the measurements the well's December value from 1996 to 2004 is
about −83 ft. MC+LNN fills the gap with the yearly swing of other wells in the aquifer, and its December values lie between −64 and −28 ft. The
other six wells first read in August 1990 have the same gap.

Before 1990, the model gives the average of the MC+LNN estimate and the first reading (see
[How MC+LNN Works](../imputation/method.md#beyond-the-record)). The first reading at 1825, in August 1990, was −113 ft. Most of the other
wells stood higher in the early 1980s than in 1990, so the model puts 1825 at −75 ft in December 1980. It also raises the other six wells
that join the maps that year, by 9 to 39 ft above their first readings.

## Maps from the model

Run Spatial Analysis again, choose **Imputed Data**, and keep the other defaults. That gives the same 73 December maps, from the model's
36 wells (see [Making Maps from Imputed Data](../imputation/maps.md)). The title starts as `kriging`, which
the first set already uses, so give it another one, such as `kriging_mc_lnn`. With the new maps open, Shift-click `wte_kriging` in the
tree to add the first set's curve to the chart (see [Storage Change](../spatial/storage.md#comparing-sets-of-maps)).

![The storage change of the maps from the model and from the measurements](../../static/images/aquiferx/case-storage.webp)

The two curves have the same shape and end close together. By December 1992 the maps from the model lose 278,000 acre-ft, against 280,000,
and in December 2025 they stand at −147,000, against −152,000. The model's curve is higher in two periods, and the seven wells near Salinas
explain both:

- **1980 to 1989,** by up to 25,000 acre-ft. The maps from the measurements carry the 1990 readings of these wells back to 1980. The model
  gives them higher levels, so the fall from 1979 to 1980 is 34,000 acre-ft instead of 53,000.
- **1996 to 2005,** by up to 29,000 acre-ft. In December 1998, the model puts these wells 11 to 69 ft above the PCHIP lines between their
  August lows. The other wells on that map differ by a median of 3 ft, up or down.

## A section along the valley

Open the model's maps and move to December 1992. Click **Cross Section** and draw a line from the southeast end of the aquifer to the low
near Salinas. Then check **GSE** (see [Cross Sections](../spatial/cross-sections.md)).

![A cross section of the model's maps along the valley in December 1992, with the ground surface](../../static/images/aquiferx/case-section.webp)

The line is 114,518 ft (21.7 miles) long. In December 1992 the water table along it stands at 53 ft at A, a little higher 10,000 ft on,
falls below sea level about 42,000 ft from A, and is lowest, at −76 ft, about 96,000 ft from A, near Salinas. The ground falls from 275 ft
at A to about 100 ft over the last 50,000 ft. Pointing at the chart shows the depth to water at each point: up to 250 ft under the higher
ground of the first 40,000 ft, and between about 105 and 180 ft from 60,000 ft on. The section follows the slider, so moving through the
dates shows the water table along the line year by year.

## What the case study shows

The steps above show four things about the East Side Aquifer and about the app's tools.

- From 1953 to 1992, the East Side Aquifer lost about 280,000 acre-ft at a storage coefficient of 0.1, in three spells of falling levels.
  By 2025 nearly half of it had come back. The storage coefficient scales every number on the curve, so the size of the loss is only as
  good as that one value.
- The largest step on the curve came from wells joining the maps with readings held from ten years later. Active Wells finds such a step
  in a few clicks.
- Gap filling changed the curve most where wells read only in August and December went years without a reading.
- Over the last 30 years, more wells fell than rose, and over the last 10 years, most of them rose. Check more than one window before you
  describe a trend.
