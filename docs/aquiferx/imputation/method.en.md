# How MC+LNN Works

Impute Gaps fills each well using the wells around it. For each well, it picks the 15 wells whose readings rise and fall most like its
own. It fills the gaps in those wells' records, together with the aquifer's most complete wells. Then it feeds them, month by month,
through fixed networks of random units, called reservoirs, that keep a fading memory of what they have seen. A ridge regression, fitted
to the well's own readings, turns the reservoirs' states into a water level for every month. Only that regression is fitted, so each
well takes seconds. MC+LNN is named for its two parts: matrix completion (MC) and a liquid neural network (LNN), the kind of reservoir
used here.

The app's MC+LNN is a TypeScript copy of a Python implementation and gives the same values, to rounding. The Python version can also
use climate series (soil moisture and drought indices). The app leaves them out, and the fills came just as close to hidden readings
without them (see [Gaps in Well Records](gaps.md#how-close-the-filled-values-come)).

## The monthly records

A model has one value per month, from the month of the aquifer's first reading to the month of its last. A well's readings in one
calendar month are averaged, which gives each well a row of monthly levels, with blanks where it was not read. Every well in the aquifer
with readings in at least 10 months goes into this monthly matrix, whether or not it is one of the wells to fill, because any of them
can be another well's neighbor.

A well needs readings in at least 12 months to be filled by MC+LNN, because its regression is tested on six blocks of them (see
[The readout](#the-readout)). A well with fewer, or with no neighbors, keeps the PCHIP curve through its readings, with its first and
last readings held (see [The saved series](#the-saved-series)).

## Neighbors

For a well *i*, every other well *j* in the matrix is scored by the correlation of their monthly levels over the months both were read:

$$
r_{ij} = \frac{\sum_t (x_{it} - \bar x_i)(x_{jt} - \bar x_j)}{\sqrt{\sum_t (x_{it} - \bar x_i)^2 \sum_t (x_{jt} - \bar x_j)^2}}
$$

The sums and means are over those shared months. A well needs at least 8 shared months to be scored. The 15 wells with the largest
|*r*| are the neighbors. The sign doesn't matter, because the regression can turn a neighbor that falls when the well rises into a
rise. Distance doesn't count: a well 20 km away that tracks the well closely ranks above one next door that doesn't.

## Completing the neighbors' records

The neighbors have gaps of their own. Before they can describe every month of the well, those gaps are filled by matrix completion,
which estimates a missing value from the pattern the wells share.

First, each neighbor's gaps of up to 24 months are filled with PCHIP through its monthly levels. Longer gaps, and the months before its
first reading and after its last, stay empty. The 60 most complete other wells in the aquifer, called anchors, are prepared the same way
and added, because they were often read in months the neighbors missed. Each row is standardized by its own mean and standard deviation,
so a deep well and a shallow one count the same. The result is a matrix **X** of at most 75 wells by the model's months. The well being
filled is never one of its rows.

SoftImpute (Mazumder et al., 2010) fills the empty entries with a low-rank matrix, one in which each well's standardized record is a
mix of a few patterns shared across the aquifer. It starts with zeros in the empty entries and repeats:

$$
\mathbf{Z} = \mathbf{U}\,\max(\mathbf{S} - \lambda, 0)\,\mathbf{V}^\mathsf{T},
\qquad x_{jt} \leftarrow z_{jt} \text{ where } x_{jt} \text{ is empty}
$$

Here **U S V**<sup>T</sup> is the singular value decomposition of the current matrix, and λ is one fiftieth of the largest singular
value of the first matrix. Lowering every singular value by λ, and dropping those below it, keeps the strong shared patterns and leaves
out the weak ones. It stops when the empty entries change by less than 0.1% from one pass to the next, or after 100 passes. The anchors
are then set aside, and the 15 completed neighbor records, *c*<sub>1</sub>(*t*) … *c*<sub>15</sub>(*t*), go on to the next steps.

## The inputs of a month

Each month *t*, the reservoirs get an input vector **u**<sub>t</sub>:

- sin(2π*m*/12) and cos(2π*m*/12), where *m* is the calendar month from 1 to 12, so the seasons go around a circle
- a trend τ that runs in a straight line from −1 in the model's first month to 1 in its last
- the 15 completed neighbor records, standardized

That makes 18 inputs, or fewer if a well has fewer than 15 neighbors. A second set without the trend, with 17 inputs, is used for the
months before the well's first reading and after its last (see [Beyond the record](#beyond-the-record)).

## The reservoirs

Each month's inputs go to 18 reservoirs. Their states and the inputs then feed a ridge regression, which gives the well's level for the
month (see [The readout](#the-readout)).

![The reservoirs: a month's inputs drive 18 fixed reservoirs, whose states and the inputs feed a fitted ridge regression](../../static/images/aquiferx/impute-network.png)

A reservoir is a network of 64 units whose weights are drawn at random once and never trained. Each month it takes the inputs and its
own state from the month before:

$$
\begin{aligned}
\mathbf{z}_t &= \tanh\left(\mathbf{W}_\text{in}\,\mathbf{u}_t + \mathbf{W}\,\mathbf{h}_{t-1} + \mathbf{b}\right) \\
\mathbf{g}_t &= \sigma\left(\mathbf{A}\,\mathbf{z}_t + \mathbf{c}\right) \\
\mathbf{h}_t &= \mathbf{g}_t \odot \mathbf{h}_{t-1} + (1 - \mathbf{g}_t) \odot \mathbf{z}_t
\end{aligned}
$$

Here **h**<sub>0</sub> = 0, σ is the logistic function, and ⊙ multiplies element by element. **z**<sub>t</sub> is the units' response
to this month. The gate **g**<sub>t</sub> decides, unit by unit, how much of its old state each unit keeps. Because the gate depends on
the input, so does how long the reservoir remembers, and that is what makes it "liquid". The weights are drawn as follows:

- **W**<sub>in</sub>, 64 × the number of inputs, uniform on [−0.5, 0.5];
- **W**, 64 × 64, standard normal, scaled so that its largest eigenvalue has size ρ;
- **b**, uniform on [−0.2, 0.2];
- **A**, 64 × 64, normal with standard deviation 1/8;
- **c**, logit(ρ) plus a number uniform on [−0.5, 0.5].

A unit's gate is centered on about ρ, so ρ sets roughly how much of its state a unit keeps from one month to the next. The app uses three
settings, ρ = 0.5, 0.9 and 0.99, for memories of a few months, about a year and several years. Each one runs forward through the months,
and also, with its own weights, backward from the last month to the first. That way a month in a gap is described by what comes after
it as well as by what came before. Three settings, two directions and three draws of the weights make 18 reservoirs.

The weights come from fixed random seeds, so they are the same in every run, and the same readings and settings always give the same
model.

## The readout

For each of the three draws, the states of its six reservoirs and the inputs themselves are put side by side: 6 × 64 + 18 = 402 numbers
for a month, the features **f**<sub>t</sub>. A ridge regression maps them to the well's monthly level. It is fitted on the months the
well was read. Each feature is standardized over those months, and the levels *y*<sub>t</sub> are centered on their mean *ȳ*:

$$
\hat y_t = \bar y + \tilde{\mathbf{f}}_t^\mathsf{T}\mathbf{w}, \qquad
\mathbf{w} = \left(\tilde{\mathbf{F}}^\mathsf{T}\tilde{\mathbf{F}} + \alpha \mathbf{I}\right)^{-1} \tilde{\mathbf{F}}^\mathsf{T}(\mathbf{y} - \bar y)
$$

Here **F̃** stacks the standardized features of the months with readings. The penalty α is chosen from 1, 10, 100, 1,000 and 10,000 by
cross-fitting. The months with readings are split, in time order, into six blocks of nearly equal size. Each block is predicted by a
regression fitted on the other five, and the α whose predictions miss the readings least (in mean squared error over all six blocks) is
kept. The regression is then fitted on all the months with readings, with that α, and gives a value for every month. The well's MC+LNN
estimate is the average of the three draws' values:

$$
e(t) = \tfrac{1}{3}\left(\hat y^{(1)}_t + \hat y^{(2)}_t + \hat y^{(3)}_t\right)
$$

The predictions made while choosing α are also kept. For each month with readings, that is the value predicted with that month's block
left out, averaged over the three draws in the same way. These test values, *ẽ*(*t*), show how the regression does on readings it was
not fitted to, and the fit statistics come from them.

## Beyond the record

The trend input lets the regression follow a steady rise or fall inside the record. But carried decades past the readings, a fitted
trend just keeps going. So the months before a well's first reading and after its last use a second readout, fitted the same way on
inputs without the trend: only the season and the neighbors. Past the record the neighbors carry the well, and a neighbor that wasn't
read then either is carried by the completion.

How far MC+LNN reaches depends on how much the well was read. A well with readings in 60 months or more is filled as far as the
**Fill beyond each record** limit allows. A well with fewer is filled by MC+LNN for 12 months beyond its record, and its first or last
reading is held for the rest of the limit.

## The saved series

Each month of a well's saved series takes one of three values:

- **PCHIP**, the curve through the readings (the one the chart draws, see
  [The Time Series Chart](../timeseries/chart.md#how-pchip-is-computed)), on the first of the month. It is used in every month inside the
  record that has a reading or lies in a gap of less than 6 months (183 days) between two readings.
- **MC+LNN**, the estimate *e*(*t*), in the months inside a gap of 6 months or more, and before and after the record as far as MC+LNN
  reaches.
- **The held reading**, the first reading before the record and the last one after it, where MC+LNN doesn't reach.

The series runs from the limit before the first reading to the limit after the last, within the model's months. Outside that, the well
has no value. A well MC+LNN can't fill has PCHIP inside its record and held readings outside it.

MC+LNN fills a long gap right up to the readings on either side, and its estimate is not shifted to meet them, so the series can jump
where it hands over to PCHIP. At the 6,857 such places in the Escalante model, the series changes by 0.76 ft at the median and by more
than 3.3 ft at one in ten. Elsewhere, from one month to the next, it changes by 0.27 ft at the median and by more than 1.7 ft at one in
ten. A well read once a year has two such places a year, one on each side of the month with the reading.

The estimate follows the completed neighbor records month by month, so a single reading at a neighbor can show up in it. In the 1961 to
1971 gap of (C-36-16) 3ddc- 1 in Escalante (see the figure in [Gaps in Well Records](gaps.md#what-impute-gaps-does)), the estimate dips
by about 4 ft in July 1962. That is the month of the only 1962 reading of a neighbor, (C-35-16)33bdc- 2, whose next reading came in 1978.

For each well, the model file keeps the saved series, how each month was filled, MC+LNN's estimate *e*(*t*) for every month, and its
test values *ẽ*(*t*), so the chart can show them separately (see [Reading the Results](results.md)).

## The fit statistics

Each well's R² and RMSE compare MC+LNN's test values with the monthly levels, over the months the well was read:

$$
R^2 = 1 - \frac{\sum_t \left(y_t - \tilde e(t)\right)^2}{\sum_t \left(y_t - \bar y\right)^2}, \qquad
\text{RMSE} = \sqrt{\frac{1}{n} \sum_t \left(y_t - \tilde e(t)\right)^2}
$$

They are in the region's length unit. Each test value was predicted with its sixth of the record left out, so the statistics score the
regression on readings it was not fitted to. The first and last sixths are predicted from the rest of the record only, so a well whose
level changed direction early or late in its record can score poorly. But the neighbors were often read in those months too, and in a
long gap they may not have been. The hidden-readings check tests the gaps more directly.

## The hidden-readings check

With **Check** ticked in the wizard, each run also tests every well it can on readings it hides:

1. The hidden stretch is five years centered on the well's middle reading (the median of its reading dates).
2. A well is checked if it has at least 5 readings before the stretch and 2 after it, at least 3 readings inside it, and MC+LNN can
   fill it.
3. The months with hidden readings are blanked in the well's record, and MC+LNN fills the well again. The other wells' records don't
   change, and the neighbors are chosen again from the readings that are left.
4. Each hidden reading is compared with the new MC+LNN estimate in its month, and with the PCHIP curve through the other readings,
   which crosses the stretch.

For the *k* hidden readings *w*<sub>i</sub>, at times *t*<sub>i</sub>:

$$
\text{RMSE}_\text{MC+LNN} = \sqrt{\frac{1}{k}\sum_{i=1}^{k}\left(e'(t_i) - w_i\right)^2}, \qquad
\text{RMSE}_\text{PCHIP} = \sqrt{\frac{1}{k}\sum_{i=1}^{k}\left(p'(t_i) - w_i\right)^2}
$$

Here *e*′ and *p*′ are made without the hidden readings. Both RMSEs are saved with the well. Get Info gives, for the aquifer, how many
wells were checked, at how many MC+LNN came closer, and the median of each RMSE. Models of four aquifers, built with the default
settings, gave:

| Aquifer | Wells filled | By MC+LNN | Wells checked | MC+LNN closer | Median RMSE, MC+LNN | Median RMSE, PCHIP |
|---|--:|--:|--:|--:|--:|--:|
| Escalante Valley-Beryl-Enterprise | 213 | 155 | 109 | 87 | 1.47 ft | 2.39 ft |
| East Shore Area | 152 | 135 | 91 | 70 | 2.05 ft | 3.59 ft |
| Central Sevier Valley | 45 | 43 | 21 | 14 | 1.26 ft | 1.78 ft |
| Williamson | 21 | 20 | 15 | 12 | 1.52 ft | 2.29 ft |

The check covers a long gap in the middle of a record. For how MC+LNN does before a well's first reading and after its last, compared
with holding the reading, see the test in [Gaps in Well Records](gaps.md#how-close-the-filled-values-come). The check roughly doubles the
time a run takes. Leave it unticked to save the model without it.

## References

Mazumder, R., Hastie, T., and Tibshirani, R. (2010). Spectral regularization algorithms for learning large incomplete matrices.
*Journal of Machine Learning Research*, 11, 2287–2322.
