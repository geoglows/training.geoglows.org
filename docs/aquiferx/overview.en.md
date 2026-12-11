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

**Part 1, Getting Started,** is a tour of the app with its Sample Data, so there is nothing to load. [The App Interface](start/interface.md)
explains the panel, the map and the chart, and [Sample Data and My Data](start/my-data.md) explains where the regions you add are kept
and how to back them up. [Exploring a Region](start/exploring.md) opens a region and its aquifers, selects wells and filters what the
map shows.

**Part 2, Adding Your Data,** builds a region for Monterey County, California, from practice files you can download, in the order the
app needs them. It starts with [the files themselves](data/preparing-files.md): the columns, coordinate systems, dates and units they
may use. Then come [the region and its aquifers](data/regions-aquifers.md), [the wells](data/wells.md), with their ground elevations and
wells from the USGS, and [the measurements](data/measurements.md), with how each row finds its well and water levels from the USGS.
[Water Quality](data/water-quality.md) adds parameters such as nitrate, from a file or from the Water Quality Portal, and [Editing and
Exporting](data/editing.md) shows how to correct or delete measurements and export what the chart shows.

**Part 3, Time Series and Trends,** reads the water levels themselves. [The Time Series Chart](timeseries/chart.md) explains the curve
the chart draws between measurements and what it can and cannot tell you, along with the ground surface, the moving average and trend
lines. [Trends](timeseries/trends.md) shows how Analyze Trends rates every well and aquifer, from Extreme Decline to Extreme Increase,
over a window of years you set.

**Part 4, Filling Gaps,** deals with the gaps in well records, which carry straight into any map made from them. [Gaps in Well
Records](imputation/gaps.md) explains where the gaps come from, what Impute Gaps puts in their place and how close its values come.
[Running an Imputation](imputation/running.md) walks through the wizard, [How MC+LNN Works](imputation/method.md) gives the method in
full, and [Reading the Results](imputation/results.md) shows the filled records on the chart and how to map them.

**Part 5, Water Table Maps,** interpolates the water table between wells on a series of dates and measures from the maps how much water
the aquifer has gained or lost. [Running a Spatial Analysis](spatial/running.md) goes through the wizard, and [Wells at One
Place](spatial/places.md) explains how it keeps one well where nested wells stand together. [Interpolation Methods](spatial/interpolation.md)
gives kriging and inverse distance weighting in full, with the test behind the default settings. [Viewing the Maps](spatial/maps.md),
[Storage Change](spatial/storage.md) and [Cross Sections](spatial/cross-sections.md) cover what to do with a finished set: play through
its dates, compute the volume gained or lost, and draw the water table along a line.

**Part 6, Case Studies,** takes the Monterey County region from Part 2 through everything after it. [The East Side
Aquifer](case-studies/east-side.md) of the Salinas Valley goes from two of its wells and the trends of all of them to maps from the
measurements and from a gap-filling model, the storage change of each set, and a cross section. Readers who skipped Part 2 can download
the region and restore it.

**Reference** holds [Troubleshooting](reference/troubleshooting.md), the app's messages and other problems with what causes them and
what to do, and the [Glossary](reference/glossary.md) of the terms the app and this documentation use.
