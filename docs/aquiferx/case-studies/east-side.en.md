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

Two wells, one at each end of the aquifer, show how its water levels have changed. Click well 901, near Salinas at the aquifer's northwest end. Then Shift-click 10410, near Gonzales at the southeast end, to chart both
(see [Exploring a Region](../start/exploring.md)).

![The East Side Aquifer with wells 901 and 10410 selected and labeled, and their records on the chart](../../static/images/aquiferx/case-wells.webp)

Both wells are lower now than when they were first read, but they fell at different times. At 10410, the red curve, the level dropped about
25 ft around 1960 and has stayed about the same since. At 901, the blue curve, it kept falling until the early 1990s. The level was 24 ft
above sea level in 1944 and about 50 ft below sea level in December 1990. It has come back part of the way since then.

The zigzag in the blue curve comes from the seasons. For most of its record, 901 was read in August and again in November or December, and
the August level is typically about 40 ft lower. This is common where wells pump water for crops in summer.

## Trends

To see whether the other wells are rising or falling too, click **Analyze Trends** at the top right (see
[Trend Analysis](../timeseries/trends.md)). Each well takes a color that shows how fast its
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

The wells give the water level at 41 points. To see the water table across the whole aquifer, and how much water it has lost, make maps from
their readings. Click **Spatial Analysis** at the top right and run it with the defaults (see
[Running a Spatial Analysis](../spatial/running.md)):

- Most readings fall in December (38%), so the maps are dated December 1, one a year from 1953 to 2025: 73 maps.
- 36 wells have 5 or more readings spread over 5 years or more, and 5 are left out. Each well's first and last readings are held for up
  to 10 years.
- **Nested Wells** finds one place: two wells 4.3 m apart, finished at 370 and 680 ft. It keeps the 370 ft well, whose readings
  differ from those of nearby wells by 5.2 ft, against 22.6 ft for the other (see [Running a Spatial Analysis](../spatial/running.md#nested-wells)).
- Kriging on 50 columns makes a grid of 50 by 49 cells about 620 m on a side, 602 of them inside the outline.

The run takes a few seconds and opens the maps, with the storage change chart below them.

![The maps from the measurements in December 1992, with their storage change curve](../../static/images/aquiferx/case-map-1992.webp)

The map shows December 1992, when the water table was at its lowest. It is highest near Gonzales, in red, and lowest near Salinas, in blue,
where it was as much as 100 ft below sea level.

The curve below the map shows how much water the aquifer has gained or lost since December 1953 (see [Storage Change](../spatial/storage.md)).
With a storage coefficient of 0.1, it had lost about 280,000 acre-ft by December 1992. That is the same as the water table falling almost
50 ft across the whole aquifer. The curve drops for a few years at a time and then recovers part of the loss. By December 2025, nearly half
of the water lost by 1992 had come back.

## The drop in 1980

The largest one-year drop on the curve, 53,000 acre-ft, is from December 1979 to December 1980. To see where it comes from, click
**Active Wells** at the right of the map, and move the slider from 1979 to 1980 (see
[Viewing the Maps](../spatial/maps.md#what-the-map-shows)). Seven wells near Salinas, circled here, turn from gray to green:

![December 1979 with Active Wells on: the seven circled wells near Salinas are gray](../../static/images/aquiferx/case-active-1979.webp){ width="49%" }
![December 1980: the seven circled wells are green, and the map near Salinas is blue](../../static/images/aquiferx/case-active-1980.webp){ width="49%" }

The green wells have a level on that date, and the gray ones don't. The seven wells were first read in August 1990, when their levels were
very low. The app uses a well's first reading for the 10 years before it, so these wells join the maps in 1980 with their levels of 1990.
The map turns blue near Salinas, and the curve drops. Levels near Salinas did fall in the 1980s, but over several years. The 21 wells that are
on both maps hardly changed from 1979 to 1980.

The same thing happens on a smaller scale in 2005, when five more wells join the maps and the curve rises. Before you read a step in a curve
as water gained or lost, use Active Wells to check whether wells joined or left the maps that year (see
[Storage Change](../spatial/storage.md#reading-the-curve)).

## Filling the gaps

The drop in 1980 shows a weakness of these maps. In the years when a well wasn't read, they have only the well's own readings to go by. They
repeat its first reading in the years before it, and across a gap, they use a PCHIP curve between the readings on either side. The seven wells
near Salinas have both problems. They were first read in 1990, and they weren't read from August 1996 to August 2005.

**Impute Gaps** fills these years with MC+LNN, which also uses the readings of the other wells in the aquifer (see
[Gaps in Well Records](../imputation/gaps.md)). Click it at the top right, and run it with the defaults (see
[Running an Imputation](../imputation/running.md)). It takes about 15 seconds on a laptop, and the app saves the filled records of the 36 wells
as a **model**. This is the model at well 1825, one of the seven:

![The model on well 1825 with Combined checked: readings, PCHIP and MC+LNN](../../static/images/aquiferx/case-impute.webp)

The well was usually read in August and December. Across the gap from 1996 to 2005, the PCHIP curve joins one August low to another, so it is
nearly flat. On the first set of maps, the well is therefore as low every December as it was in August. The blue line shows MC+LNN. It goes up
and down each year as other wells in the aquifer do, and its December levels are about 20 to 55 ft higher than the PCHIP curve.

The years before 1990 change too. On the first set of maps, the well stays at its first reading, −113 ft, all the way back to 1980. The model
uses the average of that reading and the MC+LNN estimate (see [How MC+LNN Works](../imputation/method.md#beyond-the-record)), which puts the
well at −75 ft in December 1980. The other six wells are higher that year as well.

To test the filled levels, the app hides five years of a well's readings and estimates them (see
[Reading the Results](../imputation/results.md#checking-one-well)). MC+LNN came closer than PCHIP at 27 of the 29 wells tested. It was typically
about 8 ft off, against 16 ft for PCHIP.

## Maps from the model

To see what the filled records change, make a second set of maps from them and compare the storage curves of the two sets. Run Spatial Analysis
again, choose **Imputed Data**, and keep the other defaults. That gives the same 73 December maps, from the model's
36 wells (see [Making Maps from Imputed Data](../imputation/maps.md)). The title starts as `kriging`, which
the first set already uses, so give it another one, such as `kriging_mc_lnn`. With the new maps open, Shift-click `wte_kriging` in the
tree to add the first set's curve to the chart (see [Storage Change](../spatial/storage.md#comparing-sets-of-maps)).

![The storage change of the maps from the model and from the measurements](../../static/images/aquiferx/case-storage.webp)

The green curve is from the model, and the blue one is from the measurements. They have the same shape, and they show almost the same loss
in 1992 and in 2025. The green curve is higher in two periods, by up to 29,000 acre-ft, and the seven wells near Salinas explain both:

- **1980 to 1989:** the model gives these wells higher levels than their first readings. The drop from 1979 to 1980 is about a third smaller.
- **1996 to 2005:** the model gives them higher December levels than the PCHIP curve does.

Filling the gaps hardly changes the total for the aquifer, but it changes the maps near Salinas a lot. In December 1998, the model puts the
seven wells 11 to 69 ft higher. The other wells typically differ by about 3 ft, some up and some down, and the storage curve averages them all
over the whole aquifer. The filled records matter most when you use the maps to find the water level in one place.

## A section along the valley

A cross section shows how the water table slopes along the valley and how far it is below the ground. Open the model's maps and move to December 1992. Click **Cross Section** and draw a line from the southeast end of the aquifer to the low
near Salinas. Then check **GSE** (see [Cross Sections](../spatial/cross-sections.md)).

![A cross section of the model's maps along the valley in December 1992, with the ground surface](../../static/images/aquiferx/case-section.webp)

The blue area shows the water table, and the brown line is the ground. The section is about 22 miles long, from A near Gonzales to A' near
Salinas. The water table slopes down toward Salinas. It falls below sea level more than a third of the way along, and its lowest point, near
Salinas, is 76 ft below sea level.

The space between the two lines is the depth to water. Point at the chart to read it. It is up to 250 ft under the higher ground near A, and
between about 105 and 180 ft in the second half of the section. The section follows the slider, so you can move through the dates to watch the
water table rise and fall.

## What the case study shows

The steps above show four things about the East Side Aquifer and about the app's tools.

- From 1953 to 1992, the East Side Aquifer lost about 280,000 acre-ft at a storage coefficient of 0.1.
  By 2025 nearly half of it had come back. The storage coefficient scales every number on the curve, so the size of the loss is only as
  good as that one value.
- The largest one-year drop on the curve came from seven wells joining the maps. Active Wells shows this in a few clicks.
- Filling the gaps hardly changed the total loss, but it changed the levels near Salinas a lot in the years when those seven wells weren't read.
- Over the last 30 years, more wells fell than rose, and over the last 10 years, most of them rose. Check more than one window before you
  describe a trend.
