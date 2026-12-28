# Running a Spatial Analysis

A well shows the water level at one place. **Spatial Analysis** takes the readings of all the wells in an aquifer, estimates the level
everywhere between them, and draws the result as a map. It makes one map for each date in a range you choose, so you can see how the
water table changes over the years. It maps water quality parameters, such as nitrate or chloride, in the same way.

![The water table of the Escalante Valley-Beryl-Enterprise aquifer in March 1960, with the wells that have 20 or more measurements](../../static/images/aquiferx/map-intro.webp)

This map shows the water table of the Escalante Valley-Beryl-Enterprise aquifer, in the Utah sample, in March 1960. The colors and the
contour lines give its elevation in feet: highest in the south, in red, and lowest in the northeast, in blue. The blue dots are wells.
The slider at the bottom moves through the other maps in the set, one for each March from 1941 to 1999.

Once you have a set of maps, you can draw [cross sections](cross-sections.md) through them. From water level maps, the app also works
out the [change in storage](storage.md), which is how much water the aquifer has gained or lost.

## Starting the analysis

![Spatial Analysis](../../static/images/aquiferx/button-spatial.webp){ align=left width="44" style="margin: 0 18px 12px 0" }

Open an aquifer in My Data. If its region has more than one data type, choose the one to map in the **Data type** list in the panel.
Then click **Spatial Analysis**, the button shown here, at the top right of the window.

<div style="clear: both"></div>

Sample Data can't be changed, so to map one of its aquifers, you first copy its region to My Data. Click **Spatial Analysis** as usual, and
the app offers to make the copy. Click **Copy to My Data**. When the copy opens, open the aquifer in it and click **Spatial Analysis**
again (see [Sample Data and My Data](../start/my-data.md#sample-data)).

If you only want to look at some maps, you don't need a copy. Some Sample Data aquifers, including the one above, already have a set (see
[Viewing the Maps](maps.md)).

In My Data, the button opens a wizard, **Build Spatial Raster**, with up to four steps:

1. **Temporal** sets the dates of the maps, which wells go on them, and how each well's value on a map date is found.
2. **Nested Wells** keeps one well at each place where two or more are less than 20 m apart. It appears only when there are such places.
3. **Spatial** sets how the map is filled in between the wells.
4. **Title & Run** names the set of maps and makes them.

The rest of this page goes through the steps in order.

## Temporal

![The Temporal step of Spatial Analysis on Escalante Valley-Beryl-Enterprise](../../static/images/aquiferx/map-wizard.webp)

### Data source

**Data Source** appears only for water levels in an aquifer whose well records have been filled with Impute Gaps. It starts on
**Measurements**, which makes the maps from the wells' readings, as this page describes. **Imputed Data** makes them from the filled
records. Part 5 covers that choice (see [Making Maps from Imputed Data](../imputation/maps.md)).

### The two charts

The first chart draws the PCHIP curve of every well with two or more readings. The wells that go on the maps are in color and the rest in
gray, and the title counts both. Two dashed green lines mark the first and last map dates. Below it, **Wells read in each half-year** counts
the wells with at least one reading in each half of each year: green for the wells on the maps, gray for the others. For Escalante
Valley-Beryl-Enterprise, the title shows 213 wells on the maps out of 364 with two or more readings. The bars are tallest in the 1950s. From
the late 1980s, the bars for the second half of each year shrink to a few wells, because the wells still being read were measured once a
year, in March.

### Dates

Three settings choose the dates of the maps.

- **Start Year** and **End Year** set the first and last map.
- **Month** sets the month of every map. Each map falls on the 1st of that month.
- **Interval** is **1 year**, **6 months** or **3 months**. A 6- or 3-month interval counts from the month, so March gives March and
  September, or March, June, September and December.

The line under Interval counts the maps and gives their first and last dates. For Escalante it reads *59 maps, each on the 1st of the
month, from March 1941 to March 1999*.

#### The month

A map's value at a well comes from the well's PCHIP curve at the map's date, and the curve is only a smooth join between readings (see
[The Time Series Chart](../timeseries/chart.md#what-the-curve-can-tell-you)). From 1980 on, every Escalante well read in a year was read
in March, and from about 1985 most were read only then. A map on March 1 falls next to each well's reading for that year. A map on
September 1 takes each well halfway between two March readings, where the curve knows nothing of the summer's pumping. So it shows a
level between two springs, not the late-summer low. Where wells are read in different seasons, a map on any one date mixes values read
near that date with values taken from the curve between readings.

The Month box starts at the month with the most readings among the wells that go on the maps. The note under it gives that month's
share of their readings: *Most readings fall in March (27%)* for Escalante. If you choose another month, the note adds its share too. In
the Utah sample, the busiest month is March in every aquifer with a map. Where wells are read in two seasons, a 6-month interval starting
from the busier one maps both.

#### The years

Start Year and End Year start as the first and last years in which enough wells have a reading before that year's map date and another
after it: at least 1 in 5 of the wells on the maps, and at least 10. Before the first of those years and after the last, most of the
maps' values would come from the few wells read then, or from readings held from other years (see below). For Escalante, 43 of the 213
wells are needed. In March 1941, 58 of them were inside their records, in 1960 114, and in 1999 43. From 2000 on fewer than 43 were (35
in 2020), so the years run from 1941 to 1999. You can type other years. Maps after 1999 rest on the wells read then, and on other wells'
readings held for up to 10 years.

### Which wells

Two settings choose which wells go on the maps, and for how long.

- **Min Observations / Well** and **Min Time Span / Well (years)**, both 5 to start with, choose the wells for the maps: wells with at least
  that many readings, spread over at least that many years. The line under them counts the wells that qualify and the wells left out, 213
  and 500 for Escalante. A well with fewer readings, or with readings close together, gives a curve that says little about the years between
  them.
- **Hold each well's first and last readings for up to (years)** keeps each well on the maps beyond its record. Before its first reading
  the map uses that reading, and after its last reading the last one, for up to that many years. It is checked for water levels, with 10
  years to start with. When it is unchecked, a well is on the maps only from its first reading to its last.

#### Why hold the readings

When a well leaves the maps, the water table can seem to rise or fall when it hasn't. In this example, well B sits in a low spot in the
water table. It was last read in 1996, so with a 10-year hold it is on the map for 2006 but not on the map for 2007. Without it, the app
draws the 2007 water table straight across from well A to well C, and the low spot is gone. The maps show a rise there, though the water
level is the same at every well:

![Two cross sections: the 2006 map follows the low water level at well B, and the 2007 map, without well B, runs straight from well A to well C, a false rise](../../static/images/aquiferx/gap-map.png)

Without the hold, every well would leave the maps right after its last reading. Holding the reading keeps it on longer, but the held level
can be out of date. Two tests checked which is better. They hid the first or the last 3, 5 or 10 years of each record, at 4,596 wells in 50
aquifers of eight regions, and compared two maps at the hidden readings: one with the well's nearest reading held, and one without the well.
Holding the reading came closer at 65 to 79% of the stretches after the record, and at 63 to 78% of those before it. Over the 10-year
stretches after the record it stayed ahead every year. It was closer at 84% of the hidden readings in the first year and at 68% in years 7
to 10, so 10 years is the default. The tests covered water levels only, so the hold starts unchecked for water quality.

### Value at each date

The **Temporal Method** list sets how each well's value at a map date is read from its record:

- **PCHIP**, the default, reads the PCHIP curve through the readings at the map's date (see
  [The Time Series Chart](../timeseries/chart.md#the-curve-between-measurements)).
- **Moving Average** reads the PCHIP curve through a moving average of the readings, with
  **MA Window (months)** set to 12 to start with. Each reading is replaced by a weighted average of the readings around it, with
  Gaussian weights whose standard deviation is a quarter of the window, as on the chart (see
  [The Time Series Chart](../timeseries/chart.md#moving-average)). It evens out the seasons and single odd readings, so a map shows the
  level the well was heading toward. With the hold on, the value held is the moving average at the first or last reading.

## Nested Wells

When wells that go on the maps are less than 20 m apart, which is mostly nested wells at different depths, this step keeps one well at
each such place (see [Nested Wells](places.md)). Escalante has four such places among its 213 wells.

## Spatial

The **Spatial** step sets how each map is made.

- **Spatial Method** is **Kriging**, the default, or **IDW (Inverse Distance)**.
- **Resolution (columns)**, 50 to start with, sets the map grid: that many columns across the aquifer's outline from west to east, with
  square cells and as many rows as the outline's height needs. Escalante's maps have 50 columns and 55 rows of cells about 900 m on a
  side, 1,381 of them inside the outline. A finer grid shows more detail between close wells, and takes longer to compute.
- **Kriging Options**: **Variogram Model** (**Exponential**, the default, **Spherical** or **Gaussian**), **Enable nugget** (off), and
  **Range**, which is **Auto (1/3 diagonal)**, **Custom (meters)** or **Percentage** of the diagonal.
- **IDW Options**: **Exponent** (2), **Nodal Function** (**Classic**, **Gradient Plane** or **Quadratic**), and **Neighbors**, which is
  **All Wells** or **Nearest N** (12).

For what each option does, and why exponential kriging without a nugget is the default, see
[Interpolation Methods](interpolation.md).

**General Options** apply to either method:

- **Truncate Low** and **Truncate High** clip every map to a lowest and a highest value. Truncate High starts at the highest reading,
  rounded up.
- **Log Interpolation** interpolates the logarithm of the values and then converts the result back. It suits concentrations that span
  several orders of magnitude. It isn't available when any value is zero or below.

## Title and run

The last step asks for a **Title**, made of letters, numbers, spaces, hyphens and underscores. It starts as `kriging`, or as `idw`,
`idw_gp` or `idw_quad` for IDW with each nodal function. Under it is the file the maps will be saved in, such as
`escalante_valley_beryl_enterprise/raster_wte_kriging.json`, with *Name already exists* if the aquifer already has maps of that data
type with that title. The **Options Summary** box repeats the settings.

Once your choices are complete, click **Run Analysis**. A progress bar follows the run through the wells and the maps. The run works in the background, so the
page stays responsive. **Cancel** stops it without saving anything. Maps at the start or end of the range with no well values at all are
dropped.

When the run ends, the wizard gives the number of maps, the first and last dates and the aquifer. If the Nested Wells step ran, it
also says how many places had more than one well and how many wells it left out. Click **View Results** to open the maps (see
[Viewing the Maps](maps.md)).
