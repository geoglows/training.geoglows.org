# Interpolation Methods

In the Spatial step of a [Spatial Analysis](running.md#spatial), you choose how the app estimates the values between the wells. There are two
methods: kriging and inverse distance weighting (IDW). This page explains how each one works, what its options do, and why the defaults
are what they are.

Both methods fill in a grid by interpolating from the values at the well locations. The grid covers the aquifer with square cells, and
**Resolution (columns)** sets how many columns it has. For each map date, every cell whose center is inside the aquifer's outline gets a
value interpolated from the wells' values on that date.

The figure shows this for three of the 59 maps of Escalante Valley-Beryl-Enterprise in the Utah sample, made with kriging. The top row has
the values at the wells on each date, and the bottom row has the map made from them. A well doesn't need a reading on that exact date,
because the app estimates its value from the readings it has (see [Value at each date](running.md#value-at-each-date)). The number of
wells changes from map to map, because wells start and stop being read at different times.

![The values at the wells on March 1 of 1941, 1942 and 1999, and below each the map made from them](../../static/images/aquiferx/map-dates.png)

## Kriging

Kriging estimates each cell's value as a weighted average of the values at the wells. It is based on the idea that places close together
are more alike than places far apart. The water levels in two wells 500 m apart are usually close, while two wells 50 km apart may have
little in common.

To set the weights, kriging uses a model of how the difference between two places grows with the distance between them, called the
variogram. It applies the model to two kinds of distance:

- **From the cell to each well.** A nearby well is more likely to agree with the cell than a distant one, so it gets more weight.
- **From each well to the others.** Wells close together tell us nearly the same thing, so they share their weight. Ten wells side by side
  to the west of a cell count about as much as a single well the same distance to the east.

The app uses ordinary kriging, the most common kind (Isaaks and Srivastava, 1989). It assumes that the values vary around a mean that is the
same across the whole aquifer, but it doesn't need to know what that mean is.

These are the options for kriging in the Spatial step, with their defaults:

![The Kriging Options box: Variogram Model is Exponential, Enable nugget is unchecked, and Range is Auto](../../static/images/aquiferx/map-wizard-kriging.webp)

**Variogram Model** and **Range** set the variogram, which the app uses to work out the weights. **Enable nugget** sets whether the map
has to match the value at every well.

### The variogram

The variogram says how different the values at two places are likely to be, given the distance between them. The figure draws it as a curve
for Escalante. At zero distance the two places are the same, so the curve starts at 0. It rises as the distance grows, up to a level called
the sill. Where it reaches the sill, the value at one place says nothing about the value at the other.

![Three curves that rise from 0 to the sill as the distance between two places grows: exponential, spherical and Gaussian, with the range at 19 km and the sill at 1,717 square feet](../../static/images/aquiferx/kriging-models.png)

**Variogram Model** sets the shape of the curve:

- **Exponential**, the default, rises quickly at first and then more and more slowly. Even distant places stay a little alike. It was a
  little more accurate than the others in our tests (see [Why exponential without a nugget](#why-exponential-without-a-nugget)).
- **Spherical** rises faster and reaches the sill at the range. Places farther apart than the range have nothing in common.
- **Gaussian** hardly rises at first, so wells near each other are expected to have almost the same value. This makes the smoothest maps,
  but they can be far off in parts of the aquifer with no wells nearby.

**Range** sets how quickly the curve rises. With a longer range, it rises more slowly, so distant places stay more alike. **Auto (1/3
diagonal)** takes a third of the diagonal of the rectangle around the wells. At Escalante the diagonal is 58 km, so the range is 19 km, as
in the figure. **Custom (meters)** takes a distance you type, and **Percentage** takes a share of the diagonal. The same curve is used for
every map in the set.

With exponential, leave the range on Auto. In our tests, halving or doubling it made almost no difference to the accuracy of the maps. With
spherical and Gaussian the range matters more, and a longer one was usually more accurate than Auto, most of all with Gaussian. To double
the range, choose Percentage and type 67.

The variogram *γ*(*h*) is half the average squared difference between the values at two places a distance *h* apart. The equation of the
curve is:

$$
\gamma(h) = \sigma^2\, g(h / a)
$$

Here *σ*² is the sill, *a* is the range, and *g* is the shape of the curve, which goes from 0 to 1:

| Variogram Model | *g*(*q*), where *q* = *h* / *a* |
|---|---|
| Exponential | 1 − e<sup>−*q*</sup> |
| Spherical | 1.5 *q* − 0.5 *q*<sup>3</sup> for *q* < 1, and 1 beyond the range |
| Gaussian | 1 − e<sup>−*q*²</sup> |

The app sets the sill to the variance of the wells' mean values, 1,717 ft² at Escalante. The sill has no effect on the map, because the
weights depend only on the shape of the curve.

### The weights

The app uses the variogram to work out how much each well counts at each cell. The figure shows one cell of the Escalante map for March 1,
1997, the wells around it, and the weight of each:

![One cell and the wells around it: A, 2.6 km away, gets 39%, B, 2.4 km, 37%, C, 2.9 km, 11%, D, 3.0 km, 3%, and E, 5.4 km, 10%](../../static/images/aquiferx/kriging-weights.png)

The weight of each well depends on two kinds of distance: how far the well is from the cell, and how far it is from the other wells. A and B
are nearest to the cell, and they get the most weight. D is almost as near as A, and if A weren't there, D would get 37%. But A and D are
only 0.5 km apart, so together they count as about one well, and nearly all of that weight goes to A, the nearer one. B and C, 0.8 km apart,
share their weight in the same way. E is about twice as far from the cell, but it is more than 5 km from the other four, so it doesn't share
with them, and it gets 10%.

This weighting gives a good surface even when the wells are spread unevenly, as they are in most aquifers. Each cell follows the wells
nearest to it. A cluster of wells doesn't bias the surface toward its own values, because its wells share their weight, and a well that
stands alone still counts in the area around it.

To find the weights, the app solves a set of equations, one for each of the *n* wells and one that makes the weights add up to 1:

$$
\sum_{j=1}^{n} \lambda_j\, \gamma(x_i - x_j) + \mu = \gamma(x_i - x_0), \quad i = 1, \dots, n, \qquad \sum_{j=1}^{n} \lambda_j = 1
$$

Here *λ*<sub>j</sub> is the weight of well *j*. The terms on the left, *γ*(*x*<sub>i</sub> − *x*<sub>j</sub>), are the variogram between
one well and another, and they make wells close together share their weight. The terms on the right, *γ*(*x*<sub>i</sub> −
*x*<sub>0</sub>), are the variogram between each well and the cell *x*<sub>0</sub>, and they give nearer wells more weight. The extra
unknown, *μ*, is a Lagrange multiplier, needed because there is one more equation than there are weights.

The cell's value is then the weighted average of the values at the wells, *z*<sub>i</sub>:

$$
\hat z(x_0) = \sum_{i=1}^{n} \lambda_i z_i
$$

The app does this for every cell, with all the wells on the map. Most of the weight goes to the few wells nearest the cell. Many wells
farther away get a negative weight, as in the figure. This lets the map rise above the highest well or fall below the lowest. With the
exponential model, these negative weights are small. Far from all the wells, the map levels off toward a weighted mean of them.

### The nugget

With the default settings, kriging gives each well's own value at the exact location of the well. But two wells close together can have
different values, because of measuring error or conditions too local to map, and the map then changes sharply between them.

**Enable nugget** smooths over such differences. The nugget, *c*<sub>0</sub>, is a small jump in the variogram as soon as two places are
apart, however close they are:

$$
\gamma(0) = 0, \qquad \gamma(h) = c_0 + (\sigma^2 - c_0)\, g(h / a) \quad \text{for } h > 0
$$

Wells close together are then no longer expected to agree exactly, and the map runs between their values. The app sets the nugget to 5% of
the sill. With it, kriging no longer gives each well's own value. For March 1, 1941 at Escalante, it is off by more than 1.4 ft at half of
the wells, and by 24 ft at one.

### Why exponential without a nugget

The default comes from a test of the three models, each with and without a nugget, with the range on Auto. The test used 46 aquifers in
seven regions: Utah, Oregon and Arizona, and four others in the Caribbean, the Middle East and West Africa. For each aquifer, it made a map
for January 1 of each year from the wells with at least 5 readings over at least 5 years, with their first and last readings held for up to
10 years. On each of the 3,207 maps with at least 10 wells, it left out each well in turn, made the map from the rest, and compared the map
with the value at the missing well (Dubrule, 1983). The table gives the error of each setting (RMSE, median over the aquifers), compared
with the default, and the number of aquifers where it was more accurate:

| Setting | Error compared with the default | More accurate than the default in |
|---|:-:|:-:|
| Exponential without nugget (the default) | 1.00 | – |
| Exponential with nugget | 1.01 | 18 of 46 aquifers |
| Spherical without nugget | 1.02 | 11 |
| Spherical with nugget | 1.02 | 17 |
| Gaussian with nugget | 1.03 | 22 |
| Gaussian without nugget | 1.53 | 3 |

Exponential without a nugget had the lowest error, though the first five settings are within 3% of each other. Only Gaussian without a
nugget did much worse.

With exponential, the nugget made almost no difference to the error. Without it, kriging keeps each well's own value. With it, the maps
missed the wells by a median of 3.7 ft in the aquifers measured in feet. That is why the default is exponential without a nugget. Turn the
nugget on where wells close together disagree by more than the map should show, for example where wells of slightly different depths stand
side by side.

## Inverse distance weighting

Inverse distance weighting (IDW) is the simpler of the two methods. Like kriging, it estimates each cell's value as a weighted average of
the values at the wells. But the weight of a well depends only on its distance from the cell: the nearer the well, the more it counts. There
is no variogram to choose and there are no equations to solve, so it is easy to see where each value comes from.

The drawback is that IDW ignores the distances between the wells, so wells close together don't share their weight. In the example under
[The weights](#the-weights), wells A and D are only 0.5 km apart. Kriging gives them 39% and 3%, and IDW gives them 27% and 17%. A cluster
of wells can therefore pull an IDW map toward its own values. IDW works best where the wells are spread fairly evenly, and it is a useful
second map to compare with the kriging one.

These are the options for IDW in the Spatial step, with their defaults:

![The IDW Options box: Exponent is 2, Nodal Function is Classic, and Neighbors is Nearest N, 12 wells](../../static/images/aquiferx/map-wizard-idw.webp)

**Exponent** sets how quickly a well's weight falls with distance. **Nodal Function** sets whether a well adds only its value, or also the
slope of the surface around it. **Neighbors** sets which wells are used for each cell.

The app uses Shepard's method with the weights of Franke and Nielson (1980):

$$
\hat z(x) = \frac{\sum_i w_i\, Q_i(x)}{\sum_i w_i}, \qquad w_i = \left( \frac{R - h_i}{R\, h_i} \right)^{p}
$$

Here *h*<sub>i</sub> is the distance from the cell to well *i*, *p* is the **Exponent** (2 to start with), and *R* is the distance to the
farthest well used for that cell. That farthest well, at *h* = *R*, gets no weight. The **Neighbors** buttons set which wells are used:
**Nearest N**, the default, uses the N wells nearest each cell (12 to start with), and **All Wells** uses every well on the map. A larger
exponent gives the nearest wells more of the weight and makes flat patches around them. A smaller one blends the wells more evenly.

*Q*<sub>i</sub>, the nodal function, is the value well *i* predicts at the cell:

- **Classic**: the well's value, *Q*<sub>i</sub> = *z*<sub>i</sub>. The map is then an average of the wells' values, so it stays
  between the lowest and highest well. With an exponent above 1 it flattens out at each well.
- **Gradient Plane**: a plane through the well, *Q*<sub>i</sub>(*x*, *y*) = *z*<sub>i</sub> + *a*<sub>i</sub>(*x* − *x*<sub>i</sub>) +
  *b*<sub>i</sub>(*y* − *y*<sub>i</sub>), so each well carries the slope of the water table around it.
- **Quadratic**: a quadratic surface through the well, adding (*x* − *x*<sub>i</sub>)², (*x* − *x*<sub>i</sub>)(*y* − *y*<sub>i</sub>)
  and (*y* − *y*<sub>i</sub>)² terms, so it carries the bending too. Where its fit fails, the well uses a plane instead.

The coefficients of each well's plane or quadratic are fitted by weighted least squares to the values of its nearest wells. The number
of wells is the one in **Nearest N**, 12 to start with, whichever Neighbors you choose, but at least 5 for a plane and 8 for a
quadratic. They are weighted by the same formula, with *R* the distance to the farthest of them. With Nearest N, a quadratic needs at
least 6 neighbors.

### Why Classic with the nearest wells

We tested the three nodal functions, each with the nearest 12 wells and with all the wells, on the same maps as the kriging settings (see
[Why exponential without a nugget](#why-exponential-without-a-nugget)). The table gives the error of each setting, compared with the
default, and the number of aquifers where it was more accurate. The last row is kriging, for comparison:

| Setting | Error compared with the default | More accurate than the default in |
|---|:-:|:-:|
| Classic, nearest 12 wells (the default) | 1.00 | – |
| Classic, all wells | 1.04 | 16 of 46 aquifers |
| Gradient Plane, all wells | 1.48 | 4 |
| Gradient Plane, nearest 12 wells | 1.53 | 4 |
| Quadratic, nearest 12 wells | 4.75 | 2 |
| Quadratic, all wells | 5.35 | 3 |
| *Kriging, with its defaults* | *0.95* | *38* |

Classic had the lowest error of the three nodal functions, and using the nearest 12 wells was slightly better than using all of them.
Planes and quadratics did much worse in most aquifers. They carry a slope on past the well, so the map can go far above the highest well or far below the lowest. If you
use one, check the map for values that are too high or too low.

Kriging had an error about 5% lower than IDW with its defaults, and it was more accurate in most of the aquifers.

## General options

The **General Options** box in the Spatial step works with either method:

- With **Log Interpolation**, the wells' values are replaced by their natural logarithms before interpolating, and each cell's result is
  converted back with the exponential. The box is disabled if any reading is zero or below, because those have no logarithm.
- **Truncate Low** and **Truncate High** then clip each cell to the values given.

The maps' statistics (see [Viewing the Maps](maps.md#raster-statistics)) come from the wells' values in the data's own units, with or
without the logarithm.

## References

Dubrule, O. (1983). Cross validation of kriging in a unique neighborhood. *Journal of the International Association for Mathematical
Geology*, 15(6), 687–699.

Franke, R., and Nielson, G. (1980). Smooth interpolation of large sets of scattered data. *International Journal for Numerical
Methods in Engineering*, 15(11), 1691–1704.

Isaaks, E. H., and Srivastava, R. M. (1989). *An Introduction to Applied Geostatistics*. Oxford University Press.

Shepard, D. (1968). A two-dimensional interpolation function for irregularly-spaced data. *Proceedings of the 1968 23rd ACM National
Conference*, 517–524.
