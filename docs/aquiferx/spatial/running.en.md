# Running a Spatial Analysis

A well shows the water level at one place. **Spatial Analysis** takes the readings of all the wells in an aquifer, estimates the level
everywhere between them, and draws the result as a map. It makes one map for each date in a range you choose, so you can see how the
water table changes over the years, and saves the maps together as a set. It maps water quality parameters, such as nitrate or chloride, in the same way.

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

1. **Temporal** sets the dates of the maps, which wells are used to make them, and how each well's value on a map date is found.
2. **Nested Wells** keeps one well at each place where two or more are less than 20 m apart. It appears only when there are such places.
3. **Spatial** sets how the map is filled in between the wells.
4. **Title & Run** names the set of maps and makes them.

The rest of this page goes through the steps in order.

## Temporal

The first step sets three things: the dates of the maps, the wells used to make them, and how each well's value on those dates is found. The
app fills in a value for each setting, some of them from the aquifer's data. This is the step for the Escalante aquifer:

![The Temporal step of Spatial Analysis on Escalante Valley-Beryl-Enterprise](../../static/images/aquiferx/map-wizard.webp)

The **Data Source** buttons at the top choose what the maps are made from. **Measurements** uses the wells' readings, and **Imputed Data**
uses records whose gaps have been filled with Impute Gaps (see [Making Maps from Imputed Data](../imputation/maps.md)). The buttons appear
only if the aquifer has filled records.

### The two charts

The two charts show what data you have to work with, which helps when you choose the dates.

The first chart draws one curve for each well, through its readings. A well with only a few readings isn't used to make the maps (see
[Which wells](#which-wells)). The wells that are used have colored curves, and the rest have gray ones. A well with a single reading
has no curve. The title above the chart counts the wells: in the picture, 213 of the 713 wells with readings are used. The two dashed green lines mark the dates of the first and last maps.

The second chart, **Wells read in each half-year**, counts the wells that were read in the first and second half of each year. The green
part of a bar counts the wells used to make the maps, and the gray part counts the rest. A tall green bar means that many of the wells
were read around that time. For Escalante the bars are tallest around 1950. From the late 1980s, the bar for the second half of each year
almost disappears, because by then the wells were read once a year, in March.

### Dates

Each map shows the aquifer on one date. The settings below the charts choose the dates:

- **Start Year** and **End Year** set the first and last map.
- **Month** sets the month. Each map falls on the 1st of that month.
- **Interval** sets the time between maps: **1 year**, **6 months** or **3 months**. With March and 6 months, you get a map each March and
  September.

The line under **Interval** tells you what you will get. For Escalante, it is 59 maps, one each March from 1941 to 1999.

#### The month

The best month is one when most wells were read. A map needs a value at every well on the same day, but wells are read on different days, so
the app takes each value from the curve through the well's readings. The closer the readings are to the map's date, the better that value
is.

At Escalante, most wells were read only in March from about 1985 on. A map for March 1 therefore falls next to a reading at most wells. A map
for September 1 would fall halfway between two March readings, where the curve knows nothing about the summer's pumping (see
[The Time Series Chart](../timeseries/chart.md#what-the-curve-can-tell-you)). It would miss the low levels of late summer.

The app starts with the month that has the most readings, and the note under the box gives its share of them. If the wells are read in two
seasons, start from the busier one and set the interval to 6 months to map both.

#### The years

Measurements start and stop at different times in different wells, so some years have many more wells to make a map from than others. At
Escalante, 114 of the 213 wells were being measured in 1960, but only 35 in 2020.

The app fills in **Start Year** and **End Year** to leave out the years with too few wells. It picks the first and last years when at
least one fifth of the wells were being measured, and never fewer than 10 wells. At Escalante, one fifth is 43 wells, which gives 1941 to
1999. You can type other years, but maps before or after the suggested ones are made from fewer wells.

### Which wells

A well needs enough readings, over enough years, for its curve to mean something. **Min Observations / Well** sets the fewest readings and
**Min Time Span / Well (years)** the fewest years they must cover. Both start at 5. The line below them counts the wells that qualify and
the wells left out.

Few wells were read over the whole period of the maps. The next setting, **Hold each well's first and last readings for up to**, keeps
using a well for some years beyond its record. Before its first reading, the maps use that first reading, and after its last reading,
they use the last one. For water levels it is checked and set to 10 years. If you uncheck it, a well is used only for maps from its first
reading to its last.

#### Why hold the readings

When a well leaves the maps, the water table can seem to rise or fall when it hasn't. In the example below, well B sits in a low spot in
the water table. It was last read in 1996, so with a 10-year hold it is on the 2006 map but not on the 2007 map. Without well B, the app
draws the 2007 water table straight across from well A to well C, and the low spot is gone. The maps show a rise there, though the water
level is the same at every well.

![Two cross sections: the 2006 map follows the low water level at well B, and the 2007 map, without well B, runs straight from well A to well C, a false rise](../../static/images/aquiferx/gap-map.png)

Without the hold, every well would leave the maps right after its last reading. The hold keeps it on longer, but the reading it uses gets out
of date. To see which is better, we hid the first or last 3, 5 or 10 years of the records of 4,596 wells in 50 aquifers, and made maps with
and without the hold. The maps with the hold came closer to the hidden readings about two times in three or better. They were still ahead
7 to 10 years past the last reading, so the default is 10 years.

The tests used only water levels. For water quality, the hold starts unchecked.

### Value at each date

The last setting, **Temporal Method**, sets how a well's value on a map date is taken from its readings:

- **PCHIP**, the default, takes the value from the smooth curve through the readings (see
  [The Time Series Chart](../timeseries/chart.md#the-curve-between-measurements)). Use it to map the levels on each date.
- **Moving Average** first averages each reading with the ones around it, over the number of months in **MA Window (months)**, 12 to start
  with (see [The Time Series Chart](../timeseries/chart.md#moving-average)). This evens out the seasons and single odd readings. Use it to
  map the longer-term change.

## Nested Wells

The second step appears only when some of the wells used are less than 20 m apart. Most of these are nested wells, drilled to
different depths at one place, and their levels can differ. A map can show only one value at a place, so this step keeps one well at each
(see [Nested Wells](places.md)). Escalante has four such places among its 213 wells.

## Spatial

The third step sets how the map is filled in between the wells.

![The Spatial step, with Kriging chosen](../../static/images/aquiferx/map-wizard-spatial.webp)

**Spatial Method** offers two ways to estimate the values between wells: **Kriging**, the default, and **IDW (Inverse Distance)**. Each has
its own box of options below. [Interpolation Methods](interpolation.md) explains both methods, what each option does, and how the
defaults were chosen.

**Resolution (columns)** sets how fine the map is. The app divides the aquifer into a grid of square cells, with this many columns from west
to east, and works out one value for each cell. It starts at 50, which gives cells about 900 m wide at Escalante. More columns show more
detail where wells are close together, and take longer to compute.

**General Options** work with either method:

- **Truncate Low** and **Truncate High** set a lowest and a highest value for the maps. Anything beyond them is set to that limit.
- **Log Interpolation** suits concentrations that range from very low to very high. It interpolates the logarithms of the values and
  converts the result back. You can't use it if any value is zero or below.

## Title and run

The last step names the set of maps and makes them.

![The Title & Run step](../../static/images/aquiferx/map-wizard-run.webp)

The **Title** becomes the name of the set in the tree. It starts as the name of the method, such as `kriging`, and you can use letters,
numbers, spaces, hyphens and underscores. Two sets of the same data type can't share a title. In the picture, Escalante already has a set
called `kriging`, so the app says *Name already exists*, and **Run Analysis** stays gray until you type a different title.

The **Options Summary** lists the settings you chose, so you can check them before you start.

When you are ready, click **Run Analysis**. A progress bar shows how far along it is, and **Cancel** stops the run without saving anything. When it finishes, the
wizard shows the number of maps and their first and last dates. If the Nested Wells step ran, it also says how many wells were left out.

Click **View Results** to open the maps. The next pages say more about [nested wells](places.md) and
[interpolation](interpolation.md), and then [Viewing the Maps](maps.md) shows how to use what you made.
