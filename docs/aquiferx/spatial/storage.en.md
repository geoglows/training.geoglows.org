# Storage Change

The **Storage Change** chart shows how much water an aquifer has gained or lost over the years. It opens under the map when you open a set of
water level maps (see [Viewing the Maps](maps.md#opening-a-set-of-maps)). This is the chart for the Escalante Valley-Beryl-Enterprise maps:

![The storage change curve of the Escalante Valley-Beryl-Enterprise maps, from 1941 to 1999](../../static/images/aquiferx/storage-curve.webp)

The curve starts at zero on the date of the first map, and each point shows how much water the aquifer has gained or lost since then. At
Escalante, the curve is almost flat in the 1940s and falls in most years after that. By 1999 the aquifer had lost about 1 million acre-ft of
water. To read the value on a date, point at the curve.

## How it is computed

When the water table falls, water drains from the ground it leaves behind. Most of that ground is rock, sand, or clay, so the water that
drains takes up only a small part of the space. That part is the **storage coefficient**. If it is 0.1, a fall of 1 ft over one acre
releases 0.1 acre-ft of water (or a fall of 1 m over 1 km² releases 0.1 million m³).

![A block of ground 1 ft thick over 1 acre, with the water that can drain as blue dots, and the same water by itself, 0.1 acre-ft](../../static/images/aquiferx/storage-coefficient.png)

To find the change in storage from one map to the next, the app works out the volume between the two water tables and multiplies it by the
storage coefficient:

![A map of the water table with a line from A to A′, and the water tables of this map and the next along the line, with the volume between them filled in](../../static/images/aquiferx/storage-volume.png)

It does this from each map to the next and adds up the changes to draw the curve. Escalante has one map a year, so each point on its curve
adds one year's change. In all, the water table there fell by an average of 37.5 ft from 1941 to 1999, over an area of 276,000 acres. With a
storage coefficient of 0.1, the changes add up to a loss of:

37.5 ft × 276,000 acres × 0.1 = about 1 million acre-ft

## The controls

The most important control above the chart is **Storage Coeff.**, because every volume depends on it. If you double it, the volumes double
too. It starts at 0.1 for every aquifer, so type a value that fits yours. The best place to find one is a published study of the aquifer,
where it may be called the *specific yield*. In an unconfined aquifer, it is usually between 0.1 and 0.3. In a confined aquifer, it is much
smaller, 0.001 or less.

The app uses one storage coefficient for the whole aquifer, and it goes back to 0.1 when you reload the page.

The other controls change how the chart looks or save it:

- **The unit list** sets the unit of volume: **acre-ft** or **ft³** if the region is in feet, and **MCM** (million cubic meters), **m³**, or
  **km³** if it is in meters.
- **PCHIP** draws a smooth curve through the points. Uncheck it to join them with straight lines.
- **Export CSV** saves the dates and volumes to a file.

## Reading the curve

The curve comes from the maps, so anything that affects the maps affects the curve too:

- **A sudden step can come from the wells.** Wells join and leave the maps over the years (see [Which wells](running.md#which-wells)). When
  a well leaves, the map around it changes, even if the water table didn't. The largest drop on the Escalante curve, from 1988 to 1989,
  comes partly from this: 27 wells left the maps that year. To check a step on your own curve, click **Active Wells** and move the slider
  across it.
- **Some areas have no wells.** The curve covers the whole aquifer, and where there are no wells nearby, the water table is estimated from
  wells farther away.
- **One map a year leaves out the seasons.** The Escalante maps are all for March, so the curve compares one spring with the next. To see
  how storage rises and falls within a year, make a map every 3 or 6 months, if your wells are read that often.

## Comparing sets of maps

If you make two sets of maps of the same aquifer with different settings, you can put both curves on one chart. Open one set, then hold
Shift and click the other set in the region tree. A legend shows which curve is which, and the map stays on the first set. Shift-click the
second set again to remove its curve.

The closer the curves are, the less the settings matter. For an example, see
[Making Maps from Imputed Data](../imputation/maps.md#comparing-with-the-maps-from-the-measurements), which compares maps made from the
measurements with maps made from filled records.
