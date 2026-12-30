# How MC+LNN Works

MC+LNN estimates a well's missing water levels from other wells in the same aquifer. You can run Impute Gaps without knowing how it works,
but knowing the steps helps you judge the results. It fills one well at a time, in four steps:

![Four steps: find the neighbors of a well with a gap, fill the gaps in the neighbors' records, learn from the well's readings, and fill the well's gap](../../static/images/aquiferx/impute-steps.png)

The name comes from the methods in steps 2 and 3. **Matrix completion** (MC) fills the neighbors' gaps, and a **liquid neural network** (LNN)
learns how the well's water level is related to its neighbors'.

## Step 1: Find the neighbors

The app starts by looking for wells whose water levels are related to those of the well it is filling. These are the well's **neighbors**,
the green lines in the diagram at the top of the page. The app compares the well with every other well in the aquifer, using the months when
both were read, and picks the 15 wells with the strongest correlation. Distance doesn't matter, as this example from the East Shore Area in
the Sample Data shows:

![Well A rose about 50 ft from 1953 to 2020. Well B, 26 km away, rose too and is a neighbor. Well C, 1.4 km away, did not rise and is not a neighbor](../../static/images/aquiferx/mclnn-neighbors.png)

Well A wasn't read from 1961 to 1984. Well B is 26 km away, but its water level rose over the same years as well A's, so it is one of the
neighbors. Well C is only 1.4 km away, but its level didn't rise, so it isn't one.

A neighbor can also move the opposite way. At 7 of well A's 15 neighbors, the level went down as well A's went up. These wells are useful too,
because in step 3 the app learns how the neighbors are related to the well.

## Step 2: Fill the neighbors' gaps

The neighbors have gaps of their own, and step 3 needs a level from every neighbor in every month. So the app fills their gaps first, shown as
the dotted parts of the green lines in the diagram at the top of the page. The PCHIP curve fills gaps of up to two years, and matrix
completion fills the rest.

Matrix completion puts the neighbors in a table with the 60 wells that have the most complete records, one row for each well and one column
for each month. Wells in one aquifer share a few patterns, such as a wet decade or a long decline. Matrix completion finds these patterns and
uses them to fill the empty cells. Here is the table for well A, with only its 15 neighbors and with one cell for each year, to keep it
readable:

![The table of well A's 15 neighbors: on the left, many cells are empty, and on the right, matrix completion has filled them](../../static/images/aquiferx/mclnn-table.png)

On the left, the white cells are the years when a neighbor has no level. On the right, matrix completion has filled them.

## Step 3: Learn from the readings

Now the app learns how the well's water level is related to its neighbors'. It does this in two parts, a network and a regression. This is how
they work for well A, with three of its neighbors:

![The neighbors' records, the season and a steady trend go into the network, and the regression turns the network's output into levels that follow well A's readings](../../static/images/aquiferx/mclnn-network.png)

First, the neighbors' records go through a network that remembers, because a water level depends on the months before as well as on the month
itself. The records go in one month at a time, together with the season and a steady trend. The network is made of parts called **reservoirs**.
Some remember a few months and others several years. In the diagram, the reservoir with the short memory goes up and down with every season,
and the one with the long memory changes slowly. The reservoirs run through the records both forward and backward, so a month inside a gap is
described by what came before it and what came after.

Then the app compares the network's output with the well's own readings, in the months when the well was read, and fits a regression between
them. The regression turns the output into water levels that follow the readings, the blue line in the diagram. It is the only part that is
fitted to the well, so each well takes only seconds. The same readings and settings always give the same result.

## Step 4: Fill the well's gap

The regression was fitted in the months with readings, but it gives a water level for every month. So the blue line now continues across the
gap. This is the result for well A:

![Well A's readings, and the MC+LNN estimate rising across the gap from 1961 to 1984](../../static/images/aquiferx/mclnn-filled.png)

In the gap, the estimate rises over the years, as well B does, and it goes up and down with the seasons. When the readings start again in 1984,
the estimate is close to them.

The app uses this estimate only where the well needs it. Each month in the filled record is filled in one of three ways:

- **PCHIP** in gaps shorter than 6 months
- **MC+LNN** in longer gaps, and beyond the record, where it is averaged with the first or last reading
- **A held level** beyond the record, in months when MC+LNN isn't used

The estimate isn't moved to meet the readings on either side of a gap, so you may see a small jump there. At Escalante, the typical jump is
less than 1 ft.

## Beyond the record

The same steps give the estimate before a well's first reading and after its last, with one change. The app leaves the steady trend out of
step 3, because a trend that keeps going for years can end up far from the real water level. The estimate follows only the neighbors and the
season.

Even then, the estimate can go too far, mostly at wells with few readings. So the app uses the average of the estimate and the well's first
or last reading. In our tests, the average was closer to the real levels than the estimate alone or the reading alone.

The estimate also needs neighbors to follow. In a month when fewer than 5 of them have data, the app doesn't use the estimate and holds the
last level it had.

## The fit statistics

**R²** and **RMSE** tell you how closely the estimates match the well's own readings. RMSE is the typical size of the error, in feet or
meters. An R² close to 1 means the estimates follow the readings well.

To make the test fair, the app never compares a reading with an estimate that used it. It leaves out one sixth of the record at a time,
fits the regression of step 3 to the rest, and estimates the part it left out. Even so, the scores can look better than the filled gaps really are,
because the neighbors were often read in the same months as the well.

## The hidden-readings check

The check is a harder test, because it makes a real gap. For each well, the app hides five years of readings from the middle of the record
and goes through all four steps again without them. Then it compares the filled values with the hidden readings, and does the same with the PCHIP curve.
A well can be checked only if it has enough readings around the middle of its record.

This diagram compares the two tests at a well that was read about once a year. It shows which readings each test leaves out:

![Two tests on one well: a sixth of its readings left out at a time, six times, and five years in the middle hidden once](../../static/images/aquiferx/mclnn-tests.png)

At Escalante, 109 of the 213 wells could be checked, and MC+LNN was closer than PCHIP at 87 of them. In three other aquifers in the Sample
Data, it was closer at 67 to 80% of the wells checked.

## The equations

This section is for readers who want the math. Matrix completion, in step 2, uses SoftImpute (Mazumder et al., 2010). Each well's record is a row of
the matrix **X**, scaled to a mean of 0 and a standard deviation of 1. The empty cells start at 0 and are replaced again and again by

$$
\mathbf{Z} = \mathbf{U}\,\max(\mathbf{S} - \lambda, 0)\,\mathbf{V}^\mathsf{T}
$$

until they stop changing. Here **U S V**<sup>T</sup> is the singular value decomposition of **X**, and λ removes the weak patterns.

Each reservoir in step 3 has 64 units with random weights that never change. In month *t*, it combines the inputs **u**<sub>t</sub> with its own state
from the month before, **h**<sub>t−1</sub>:

$$
\begin{aligned}
\mathbf{z}_t &= \tanh\left(\mathbf{W}_\text{in}\,\mathbf{u}_t + \mathbf{W}\,\mathbf{h}_{t-1} + \mathbf{b}\right) \\
\mathbf{g}_t &= \sigma\left(\mathbf{A}\,\mathbf{z}_t + \mathbf{c}\right) \\
\mathbf{h}_t &= \mathbf{g}_t \odot \mathbf{h}_{t-1} + (1 - \mathbf{g}_t) \odot \mathbf{z}_t
\end{aligned}
$$

The gate **g**<sub>t</sub> sets how much of the old state each unit keeps. The regression at the end of step 3 is a ridge regression on the states and the inputs
in the months with readings, **F**, fitted to the readings, **y**, after both are centered on their means:

$$
\mathbf{w} = \left(\mathbf{F}^\mathsf{T}\mathbf{F} + \alpha \mathbf{I}\right)^{-1} \mathbf{F}^\mathsf{T}\mathbf{y}
$$

The penalty α is the one that best predicts the parts of the record left out of the fit. The estimate is the average of three networks with
different random weights.

## References

Mazumder, R., Hastie, T., and Tibshirani, R. (2010). Spectral regularization algorithms for learning large incomplete matrices.
*Journal of Machine Learning Research*, 11, 2287–2322.
