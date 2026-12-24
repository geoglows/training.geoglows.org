# The Time Series Chart

Clicking a well plots its measurements of the current data type in the chart panel, with a dot at each measurement and a line through
them (see [Exploring a Region](../start/exploring.md#the-chart-panel)). This page covers how that line is drawn, the lines the chart can
add, the ways to look closer, and how to export the measurements. To change or delete measurements, see
[Editing Measurements](../data/editing.md).

![The chart of (C-36-16)29daa- 1 in the Utah sample, 1945 to 2026](../../static/images/aquiferx/chart-plain.webp)

## The curve between measurements

With **PCHIP** checked, as it is by default, the line through the measurements is a PCHIP curve (piecewise cubic Hermite interpolating
polynomial). With it unchecked, straight lines join the measurements. A well with two measurements gets a straight line either way, and
a well with one gets a dot.

The usual smooth curve, a cubic spline, bends smoothly from one interval to the next. To do that, it swings past the measurements, and
the farther apart they are, the more it swings. PCHIP is less smooth but stays with the measurements. Between two neighboring
measurements it never goes above the higher one or below the lower one, and where the readings turn, at a peak or a low, it is flat.

![Ten readings of (C-35-16)29ccd- 1 joined by straight lines, a cubic spline and PCHIP](../../static/images/aquiferx/chart-curves.png)

Ten readings of (C-35-16)29ccd- 1 in the Utah sample show the difference. Between 1952 and 1957 the well was read lower in summer than
in late fall, and there is no reading at all from December 1953 to December 1955. In that gap a cubic spline rises 14 ft above the
highest reading. PCHIP stays between the readings on either side, close to the straight line.

### How PCHIP is computed

Take the measurements in date order, (*t*<sub>i</sub>, *y*<sub>i</sub>) for *i* = 1, …, *n*. Between each pair, the interval is
*h*<sub>i</sub> = *t*<sub>i+1</sub> − *t*<sub>i</sub> and the slope is *δ*<sub>i</sub> = (*y*<sub>i+1</sub> − *y*<sub>i</sub>) /
*h*<sub>i</sub>. On each interval, the curve is the cubic that passes through both measurements with slopes *d*<sub>i</sub> and
*d*<sub>i+1</sub> at them:

$$
y(t) = (2s^3 - 3s^2 + 1)\, y_i + (s^3 - 2s^2 + s)\, h_i d_i + (-2s^3 + 3s^2)\, y_{i+1} + (s^3 - s^2)\, h_i d_{i+1},
\qquad s = \frac{t - t_i}{h_i}
$$

The slopes at the measurements set the curve's shape. Where the readings turn, that is, where *δ*<sub>i−1</sub> and *δ*<sub>i</sub>
differ in sign or either is zero, *d*<sub>i</sub> = 0. Everywhere else, *d*<sub>i</sub> is a weighted harmonic mean of the slopes on
either side:

$$
d_i = \frac{w_1 + w_2}{w_1 / \delta_{i-1} + w_2 / \delta_i}, \qquad w_1 = 2h_i + h_{i-1}, \quad w_2 = h_i + 2h_{i-1}
$$

A harmonic mean leans toward the smaller of the two slopes, which keeps the curve from overshooting next to a steep step. At the first
measurement, the slope comes from the first two intervals:

$$
d_1 = \frac{(2h_1 + h_2)\, \delta_1 - h_1 \delta_2}{h_1 + h_2}
$$

It is set to zero if its sign differs from that of *δ*<sub>1</sub>, and to 3*δ*<sub>1</sub> if *δ*<sub>1</sub> and *δ*<sub>2</sub>
differ in sign and |*d*<sub>1</sub>| is larger than 3|*δ*<sub>1</sub>|. The last measurement is handled the same way, from the last two
intervals. These are the rules of Fritsch and Carlson (1980) and Fritsch and Butland (1984), as SciPy's `PchipInterpolator` applies
them, and the app's curve matches SciPy's.

### What the curve can tell you

Where measurements are close together, the curve is a fair guess at the water level between them. Across a gap of years it is only a
smooth join. A drought, a pumping season or a recovery inside the gap leaves no trace on it. In a well read twice a year, the curve
swings between the summer and winter levels, so a value read off the curve depends on the date as much as on the year. Spatial Analysis
reads each well's curve at the dates of its maps (see [Running a Spatial Analysis](../spatial/running.md#the-month)), and gap filling
replaces long gaps with a model of the well (see [Gaps in Well Records](../imputation/gaps.md)).

## Ground surface elevation

When the chart shows water table elevations, check **GSE** to add the well's ground surface elevation. It appears as a dashed brown line. The
distance from this line down to the water level is the depth to water.

![The chart of (C-36-16)29daa- 1 with GSE checked](../../static/images/aquiferx/chart-gse.webp)

In this example, the ground is at 5,233 ft. The depth to water grew from 87 ft in 1945 to 268 ft in 2026.

If you select several wells, each one gets its own line, labeled with the well's name. A well with no ground surface elevation doesn't get
a line.

## Moving average

In many wells the water level rises and falls every year, and these swings can hide the slower change from year to year. A moving average
smooths out the swings so you can see that change. Check **MAvg** to add it to the chart as a dashed orange line.

![A 24-month moving average of (B-14- 9) 9add- 1, 1981 to 2026](../../static/images/aquiferx/chart-mavg.webp)

This well is in Curlew Valley in the Utah sample. Its water level swings by 10 to 20 ft in most years, so it is hard to see the long-term
change in the measurements alone. The moving average shows it clearly: the water level rose until about 1987, fell until the early 2000s, and
then stayed fairly steady until the last few years.

Use the **months** box to set how much smoothing you want. With a small number, the line follows the measurements closely. With a larger one, it
is smoother. If the line still goes up and down every year, try 24 months or more.

### How the moving average is computed

The smoothed value at each measurement is a weighted average of the measurements around it. The closest measurements count the most, and
the weights fall off with time in a bell curve (Gaussian weights, also called Nadaraya–Watson kernel regression):

$$
\hat{y}_j = \frac{\sum_i w_{ij}\, y_i}{\sum_i w_{ij}}, \qquad w_{ij} = \exp\!\left(-\frac{(t_i - t_j)^2}{2\sigma^2}\right), \qquad
\sigma = \frac{W}{4}
$$

Here *W* is the number of months in the box. About 95% of the weight falls inside a window *W* wide, centered on the measurement, and
measurements more than *W* away are left out. A PCHIP curve through the smoothed values makes the line.

## Trend line

Check **Trend Line** to see how fast a well is rising or falling overall. It adds a dashed straight line, fitted to the well's
measurements by least squares.

![The chart of (C-36-16)29daa- 1 with Trend Line checked](../../static/images/aquiferx/chart-trend.webp)

In this example, the water level has fallen by an average of about 2.1 ft a year since 1945. For water levels, the color of the line shows
how fast the change is. Red is an Extreme Decline, a fall of more than 2 ft a year (see [Trends](trends.md#the-classes)). For other data
types, the line has the same color as the well.

The line uses all of the well's measurements, and runs from the first to the last. A well needs at least two years of measurements to get a
line.

Turning on **Analyze Trends** also checks **Trend Line**, and turning it off clears it. While it is on, the line uses only the measurements in
the trend window, and runs from the start of the window to today.

## Comparing wells

You can show more than one well on the chart to compare them. Hold **Shift** and click each well on the map (see
[Exploring a Region](../start/exploring.md#comparing-wells)). Each well gets its own color, and a legend under the chart shows which is which.
Point at the chart to see the date and the value of each well on that date.

The app uses eight colors, so with more than eight wells the colors repeat. With more than 25 wells, the chart always draws straight lines
between the measurements, even if **PCHIP** is checked, so that it stays fast.

## Looking closer

The chart has three ways to look at a record more closely.

- **Zoom:** drag across the chart to zoom to those dates, and click **Reset Zoom** at the top right to go back. The y axis keeps its
  range. Choosing other wells resets the zoom.
- **A larger window:** the arrows at the right of the chart's controls open the chart in a window that covers most of the screen. Drag
  its title bar to move it and its edges to resize it. Press Escape or click X to close it. It shows the same wells with the same
  settings.
- **One measurement:** click a dot to mark it with a gold ring. Right-click it for a menu that changes or deletes it (see
  [Editing Measurements](../data/editing.md#on-the-chart)).

## Other marks on the chart

Besides the measurements, the chart can show three other marks.

- A gray band marks the years of the **Measured** well filter while it is on (see
  [Exploring a Region](../start/exploring.md#labels-and-filters)).
- With a water table map open, a red dashed line marks the date of the map on screen (see [Viewing the Maps](../spatial/maps.md)).
- With a gap-filling model open and one well selected, the chart shows the model's series for that well instead (see
  [Reading the Results](../imputation/results.md)).

## Exporting the measurements

To save the measurements on the chart to a CSV file, click **Export CSV** in the chart panel. It saves the current data type for all the
selected wells. The file has a row for each
measurement, with the well's ID and name, the date, the value and the aquifer ID. You can open it in a spreadsheet, or import it into another
region.

If a gap-filling model is open for the well, the button saves the model's monthly values instead (see
[Reading the Results](../imputation/results.md#mclnns-estimate)).

## References

Fritsch, F. N., and Butland, J. (1984). A method for constructing local monotone piecewise cubic interpolants. *SIAM Journal on
Scientific and Statistical Computing*, 5(2), 300–304.

Fritsch, F. N., and Carlson, R. E. (1980). Monotone piecewise cubic interpolation. *SIAM Journal on Numerical Analysis*, 17(2), 238–246.
