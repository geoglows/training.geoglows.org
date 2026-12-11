# Aquifer Analyst Overview

## What the app does

Aquifer Analyst works with groundwater monitoring data: the water levels and water quality measured in wells. It organizes those
records by region and aquifer, plots them, fills the gaps in them, and turns them into maps of the water table and estimates of how much
water an aquifer has gained or lost.

It complements the [GRACE Regional Analyst](../grace/background/overview.md). GRACE measures changes in groundwater storage from space, but at a
resolution of about 300 km, which limits it to large basins and aquifer systems. For smaller aquifers, Aquifer Analyst estimates the same
quantity from the wells themselves: it interpolates the measured water levels into maps of the water table and turns the change in those
maps into a record of storage change over time, the basis for judging whether an aquifer is being used sustainably. In a large aquifer with
a good monitoring network the two apps overlap, and comparing them is a useful check on both.

Everything in the app hangs on four levels:

- A **region** is the area you are studying, such as a state, a basin or a country. It has an outline and a length unit, feet or meters,
  that every elevation and depth in it uses.
- **Aquifers** divide a region into the units you want to analyze, each with its own outline. A region can also be treated as a single
  unit, in which case the whole region is one aquifer.
- **Wells** are points in an aquifer, each with an ID, a name, a location and a ground surface elevation.
- **Measurements** are dated values at a well. Water table elevation is the main one, and any number of water quality parameters, such as
  nitrate or total dissolved solids, can sit alongside it.

![The water table of the Escalante Valley-Beryl-Enterprise aquifer in Utah in 2019, interpolated from well records, and the
change in groundwater storage since 1940](../static/images/aquiferx/app-overview.webp)

The app is free and runs in a web browser at
[apps.geoglows.org/previews/aquiferx](https://apps.geoglows.org/previews/aquiferx){:target="_blank"}. It has no server of its own: the
regions you add are stored by your browser on your computer, and you keep a copy by downloading a backup. With it you can:

- explore three ready-made regions, Utah, Oregon and Arizona, without loading anything
- bring in your own regions, aquifer outlines, wells and measurements from CSV, GeoJSON and shapefiles, in the coordinate system they
  came in
- download wells and water levels from the USGS, and water quality samples from the Water Quality Portal
- plot the record of one well or several, with a smooth curve through the measurements, the ground surface, a trend line and a moving
  average
- classify wells and aquifers by how fast their water levels are rising or falling
- fill the gaps in well records month by month from the wells whose readings rise and fall with each well's own
- interpolate maps of the water table by kriging or inverse distance weighting, animate them through time, draw cross sections through
  them, and compute how much water the aquifer has gained or lost

## What this documentation covers

**Part 1, Getting Started,** tours the app with its Sample Data: [the interface](start/interface.md), [where your data is
kept](start/my-data.md) and [exploring a region](start/exploring.md).

**Part 2, Adding Your Data,** builds a Monterey County region from [practice files](data/preparing-files.md), from its outline and
aquifers to its wells and water levels, and covers water quality data.

**Part 3, Time Series and Trends,** covers [the well chart](timeseries/chart.md) and how [Analyze Trends](timeseries/trends.md) rates
wells and aquifers by how fast their water levels change.

**Part 4, Filling Gaps,** explains [why well records have gaps](imputation/gaps.md) and how Impute Gaps fills them with
[MC+LNN](imputation/method.md).

**Part 5, Water Table Maps,** [maps the water table](spatial/running.md) between wells over time and computes [how much water the
aquifer has gained or lost](spatial/storage.md).

**Part 6, Case Studies,** follows [the East Side Aquifer](case-studies/east-side.md) of the Salinas Valley from its wells to maps and
storage change.

**Reference** holds [Troubleshooting](reference/troubleshooting.md) and the [Glossary](reference/glossary.md).
