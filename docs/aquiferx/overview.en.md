# Aquifer Analyst Overview

Aquifer Analyst works with groundwater monitoring data: the water levels and water quality measured in wells. It organizes these
records by region and aquifer, plots them, and maps the water table and water quality across an aquifer over time. It also fills gaps in
water level records, and estimates how much water an aquifer has gained or lost.

It complements the [GRACE Regional Analyst](../grace/overview.md). GRACE measures changes in groundwater storage from space, but only
at a resolution of about 300 km, so it suits large basins and aquifer systems. For smaller aquifers, Aquifer Analyst estimates the same
thing from the wells themselves. It interpolates the measured water levels into maps of the water table, and turns the change in those
maps into a record of storage change over time. That record is the basis for judging whether an aquifer is being used sustainably. In a
large aquifer with a good monitoring network both apps apply, and comparing them is a useful check on each.

The app organizes data in four levels:

- A **region** is the area you are studying, such as a state, a basin or a country. It has an outline and a length unit, feet or meters,
  that every elevation and depth in it uses.
- **Aquifers** divide a region into the units you want to analyze, each with its own outline. A region can also be a single unit, and
  then the whole region is one aquifer.
- **Wells** are points in an aquifer, each with an ID, a name, a location and a ground surface elevation.
- **Measurements** are dated values at a well. Water table elevation is the main one, and any number of water quality parameters, such as
  nitrate or total dissolved solids, can be stored alongside it.

![The water table of the Escalante Valley-Beryl-Enterprise aquifer in Utah in 2019, interpolated from well records, and the
change in groundwater storage since 1940](../static/images/aquiferx/app-overview.webp)

The app is free and runs in a web browser at
[apps.geoglows.org/previews/aquiferx](https://apps.geoglows.org/previews/aquiferx){:target="_blank"}. It has no server of its own. The
regions you add are stored by your browser on your computer, and you keep a copy by downloading a backup. With it you can:

- explore the ready-made Sample Data regions without loading anything
- bring in your own regions, aquifer outlines, wells and measurements from CSV, GeoJSON and shapefiles, in the coordinate system they
  came in
- in the United States, download wells and water levels from the USGS, and water quality samples from the Water Quality Portal
- plot the record of one well or several, with a smooth curve through the measurements, the ground surface, a trend line and a moving
  average
- classify wells and aquifers by how fast their water levels are rising or falling
- interpolate maps of the water table, or of a water quality parameter, by kriging or inverse distance weighting, animate them through
  time, and draw cross sections through them
- compute how much water the aquifer has gained or lost from its water level maps
- fill the gaps in water level records, month by month, using other wells whose readings rise and fall with each well's own

## What this documentation covers

**Part 1, Getting Started,** tours the app with its Sample Data: [the interface](start/interface.md), [where your data is
kept](start/my-data.md) and [exploring a region](start/exploring.md).

**Part 2, Adding Your Data,** builds a Monterey County region from [practice files](data/preparing-files.md), from its outline and
aquifers to its wells and water levels, and covers water quality data.

**Part 3, Time Series and Trends,** covers [the well chart](timeseries/chart.md) and how [Analyze Trends](timeseries/trends.md) rates
wells and aquifers by how fast their water levels change.

**Part 4, Spatial Analysis,** [maps the water table or a water quality parameter](spatial/running.md) between wells over time, and
computes [how much water the aquifer has gained or lost](spatial/storage.md).

**Part 5, Filling Gaps,** shows [what gaps in water level records do to the maps](imputation/gaps.md), how to
[fill them with Impute Gaps](imputation/running.md), how to [make maps from the filled records](imputation/maps.md), and how the method,
[MC+LNN](imputation/method.md), works.

**Part 6, Case Studies,** follows [the East Side Aquifer](case-studies/east-side.md) of the Salinas Valley from its wells to maps and
storage change.

**Reference** holds [Troubleshooting](reference/troubleshooting.md) and the [Glossary](reference/glossary.md).
