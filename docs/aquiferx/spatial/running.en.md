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

Each map shows the aquifer on one date. The settings below the charts choose the dates.

**Start Year** and **End Year** set the first and last map. Measurements start and stop at different times in different wells, so some
years have many more wells to make a map from than others. At Escalante, 114 of the 213 wells were being measured in 1960, but only 35 in
2020. The app fills in the first and last years when at least one fifth of the wells were being measured, and never fewer than 10 wells.
At Escalante, one fifth is 43 wells, which gives 1941 to 1999. You can type other years, but maps before or after the suggested ones are
made from fewer wells.

**Month** sets the time of year. Each map falls on the 1st of that month. The best month is one when most wells were read. A map needs a
value at every well on the same day, but wells are read on different days, so the app takes each value from the curve through the well's
readings. The closer the readings are to the map's date, the better that value is. The app fills in the month with the most readings,
which is March at Escalante. From about 1985 on, most wells there were read only in March. A map for September 1 would fall halfway
between two March readings, and it would miss the low levels at the end of the summer's pumping (see
[The Time Series Chart](../timeseries/chart.md#what-the-curve-can-tell-you)).

**Interval** sets the time between maps: **1 year**, **6 months** or **3 months**. With March and 6 months, you get a map each March and
September, which suits wells that are read in both seasons. The line under the box tells you how many maps you will get. At Escalante, it
is 59 maps, one each March from 1941 to 1999.

### Which wells

A well needs enough readings, over enough years, for its curve to mean something. **Min Observations / Well** sets the fewest readings and
**Min Time Span / Well (years)** the fewest years they must cover. Both start at 5. The line below them counts the wells that qualify and
the wells left out.

Few wells were read over the whole period of the maps. The next setting, **Hold each well's first and last readings for up to**, keeps
using a well for some years beyond its record. Before its first reading, the maps use that first reading, and after its last reading,
they use the last one. For water levels it starts checked, at 10 years. You can change the number of
years or uncheck the box. When it is unchecked, a well is used only for maps from its first reading to its last.

We use a 10-year hold because our tests showed that it makes the maps more accurate. We took 4,596 wells in 50 aquifers, hid up to 10 years
of readings at the start or end of each well's record, and made maps with and without the hold. The maps with the hold were closer to the
hidden readings about seven times in ten, and they were still ahead near the end of the 10 years. The tests used only water levels, so for
water quality the hold starts unchecked.

The example below shows why the hold helps. Well B sits in a low spot in the water table, and it was last read in 1996. With the hold, the
map for 1997 still uses that reading, and the low spot stays on the map. Without the hold, well B is left out, and the app draws the water
table straight from well A to well C. The low spot disappears, and the water table seems to have risen there. Well B's last reading is a
better guide to the water level at that spot than the wells around it.

![Two cross sections of the 1997 map: with the hold, the water table dips to well B's 1996 reading, and without it, the water table runs straight from well A to well C, a false rise](../../static/images/aquiferx/gap-map.png)

### Value at each date

The last setting, **Temporal Method**, sets how a well's value on a map date is taken from its readings:

- **PCHIP**, the default, takes the value from the smooth curve through the readings (see
  [The Time Series Chart](../timeseries/chart.md#the-curve-between-measurements)). Use it to map the levels on each date.
- **Moving Average** first averages each reading with the ones around it, over the number of months in **MA Window (months)**, 12 to start
  with (see [The Time Series Chart](../timeseries/chart.md#moving-average)). This evens out the seasons and single odd readings. Use it to
  map the longer-term change.

## Nested Wells

The second step deals with wells that are almost at the same spot. Most of these are nested wells, drilled to different depths at one
place, and their readings can differ. A map can show only one value at a place, so the app keeps one well at each place and leaves the
others out of the maps. The step appears only when some of the wells used are less than 20 m apart.

![The Nested Wells step for Escalante, with four places and two wells at each](../../static/images/aquiferx/map-wizard-nested.webp)

Escalante has four of these places, with two wells at each. The app has already selected the well to keep at each one, and the line above
the wells says why. To keep the other well, click it.

The buttons under **Keep at each place** change how the app chooses:

- **Agrees best with nearby wells**, the default, keeps the well whose readings are closest to those of the wells around it. It skips a
  well with a much shorter record than the other. At Place 1, the first well was read only from 1952 to 1962, so the app kept the second,
  which has been read since 1976.
- **Longest record** and **Most readings** keep the well with the most data.
- **Shallowest well** and **Deepest well** go by the [depth](../data/wells.md#well-depth) of the wells.

To map wells at different depths separately, make each depth its own aquifer (see
[Regions and Aquifers](../data/regions-aquifers.md#aquifers-at-different-depths)).

## Spatial

On each map date, the app now has a value at each well, but nothing in between. The third step sets how it estimates the values
everywhere else in the aquifer.

The app does this separately for each date. It takes the values at the wells on March 1, 1941, estimates the values between them, and gets
the map for that date. Then it does the same for March 1, 1942, and so on. At Escalante, it makes 59 maps this way, up to March 1, 1999.
The number of wells changes along the way, because a well is used only on dates when it has a value.

![The values at the wells on March 1 of 1941, 1942 and 1999, and below each the map made from them](../../static/images/aquiferx/map-dates.png)

The settings in this step apply to every map in the set.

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

The app saves all the maps from a run together, as one set. In the last step, you give the set a title, check your settings and start the
run.

![The Title & Run step, with the title kriging_yearly](../../static/images/aquiferx/map-wizard-run.webp)

The set's name has two parts: the data type and the **Title** you type here. For water levels the data type is `wte`, short for water table
elevation, so the title `kriging_yearly` gives a set called `wte_kriging_yearly` in the region tree. The gray line under the box shows the
file the app will save it in.

The app suggests the name of the method as the title, such as `kriging`. If you plan to make more than one set for an aquifer, use titles
that tell them apart. If the name is already taken, the app says *Name already exists*, and you need to change the title.

The **Options Summary** lists the settings from the earlier steps. Click **Back** if you want to change one.

Click **Run Analysis** to make the maps. A progress bar shows how far along it is, and **Cancel** stops the run without saving anything.
When all the maps are made, click **View Results** to open them. [Viewing the Maps](maps.md) shows how to use them.
