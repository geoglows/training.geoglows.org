# Storage Change

A set of water level maps gives the water table across the aquifer on each date. The change from one map to the next, times the
aquifer's storage coefficient, gives the volume of water the aquifer gained or lost. The **Storage Change** chart shows that volume, added up from
the first map, so the curve starts at zero and each point is the change in storage since the first date. The figure in
[Viewing the Maps](maps.md#opening-a-set-of-maps) shows it under the Escalante Valley-Beryl-Enterprise maps.

## How it is computed

For each pair of maps in a row, the change in storage is added up over the cells:

$$
\Delta V_k = S \sum_{c} \left( h_{c,k} - h_{c,k-1} \right) A_c
$$

Here *h*<sub>c,k</sub> is the value of cell *c* on map *k*, *S* is the storage coefficient, and *A*<sub>c</sub> is the cell's area. A
cell with no value on either map is skipped. The curve is the running total: *V*<sub>0</sub> = 0 and *V*<sub>k</sub> =
*V*<sub>k−1</sub> + Δ*V*<sub>k</sub>. Every cell on the grid spans the same longitude and latitude, so its area shrinks with the cosine
of its latitude:

$$
A_c = R^2\, \Delta\lambda\, \Delta\varphi\, \cos\varphi_c
$$

Here *R* = 6,371 km, Δ*λ* and Δ*φ* are the cell's width and height in radians, and *φ*<sub>c</sub> is the latitude of its center. The
Escalante Valley-Beryl-Enterprise grid has 1,381 cells inside the outline, each about 0.81 km², for 1,118 km² (276,000 acres) in all.

## The controls

The **Storage Change** tab has four controls.

- **Storage Coeff.**, 0.1 to start with, is *S*. The − and + buttons change it by 0.05, and the box takes any value from 0.01 to 1. For an
  unconfined aquifer it is the specific yield: the volume of water drained from a unit area of the aquifer when the water table falls by
  one unit. At 0.1, a 1 ft fall across one acre releases 0.1 acre-ft. The curve is proportional to *S*, so doubling it doubles every
  value.
- The unit list gives the volume in **acre-ft** (the default) or **ft³** in a region measured in feet, and in **MCM** (million cubic
  meters, the default), **m³** or **km³** in a region measured in meters.
- **PCHIP**, checked to start with, draws the line between the maps' dates as a smooth curve instead of straight segments.
- **Export CSV** saves the curve as `storage_change_<code>.csv`, with the date and the volume for each set of maps on the chart.

The note next to the controls gives the set's interval and resolution. The curve has a point for each map, and pointing at the chart
shows the date and the volume.

On the Escalante maps, with *S* = 0.1, the aquifer lost about 1.04 million acre-ft from March 1941 to March 1999. That is an average
fall of the water table of 37.5 ft over its 276,000 acres. The loss was slow in the 1940s, about 3,000 acre-ft from 1941 to 1946. It
looks fastest from 1986 to 1991, about 230,000 acre-ft in five years, but a third of that comes in one year, when 27 wells left the maps
(see below).

## Comparing sets of maps

With a set of maps open, hold Shift and click another set in the tree to add its curve to the chart. Shift-click it again to take it off.
The chart's title becomes *Storage Change Comparison*, a legend names each set by its title, and Export CSV writes a column for each set.
The map shows only the set you opened first.

Comparing the maps an aquifer gets from its measurements with the maps from its gap-filling model shows how much the filled values change
the curve.

![The storage change of two sets of Escalante maps, from the gap-filling model and from the measurements](../../static/images/aquiferx/map-storage.webp)

The figure compares two sets of Escalante maps. `kriging` was made from the measurements, as in the Sample Data. `kriging_mc_lnn` was made
in a My Data copy, from the aquifer's gap-filling model, with Direct and the other settings at their defaults. From 1941 to 1999, the maps
from the model lose 985,000 acre-ft, 5% less than the maps from the measurements. They also gain 36,000 acre-ft by 1946, where the others
barely change. Both take their largest step from 1988 to 1989. The model, too, extends each well only up to 10 years past its last
reading, so 29 wells leave its maps that year (see below).

## Reading the curve

Four things affect what the curve means.

- **The maps cover the whole outline.** Every cell has a value on every map, whether it is near the wells or far from them. Where there
  are no wells nearby, the map follows a weighted mean of all the wells, so those cells rise and fall with the aquifer's wells as a
  whole.
- **Wells joining and leaving move the surface.** When a well joins or leaves the maps, the surface around it changes even though the
  water hasn't, and the curve steps. While a well's last reading is held, the map keeps the well at that level as the wells around it
  fall. When the hold ends, the fall shows up in one step. On the Escalante maps, the largest step is a loss of 80,000 acre-ft from March
  1988 to March 1989, against a median of 14,000 acre-ft a year. It comes as 27 wells last read in 1978 leave the maps. At the wells
  themselves, holding still comes closer to the water level than dropping each well at its last reading (see
  [Running a Spatial Analysis](running.md#why-hold-the-readings)). Active Wells shows which wells each map is based on (see
  [Viewing the Maps](maps.md#what-the-map-shows)). Comparing a set of maps from a gap-filling model with the set from the measurements
  shows what the filled values change.
- **The date sets the season.** With one map a year in March, the curve measures storage from spring to spring, after the winter's
  recovery. Maps in other months, or every 3 or 6 months, also show the swing between seasons, if enough wells were read in each season.
- **The storage coefficient is a single number.** One value of *S* stands for the whole aquifer and every depth the water table passes
  through. Where it is known only roughly, read the curve for its shape, and judge the size of the change against other estimates of *S*.
