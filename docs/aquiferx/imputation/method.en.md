# How MC+LNN Works

MC+LNN estimates a well's missing water levels from other wells in the same aquifer. You can run Impute Gaps without knowing how it works,
but knowing the steps helps you judge the results. It fills one well at a time, in four steps:

![Four steps: find the neighbors of a well with a gap, fill the gaps in the neighbors' records, learn from the well's readings, and fill the well's gap](../../static/images/aquiferx/impute-steps.png)

The name comes from the methods in steps 2 and 3. **Matrix completion** (MC) fills the neighbors' gaps, and a **liquid neural network** (LNN)
learns how the well's water level is related to its neighbors'.

## Step 1: Find the neighbors

The app starts by looking for wells that behave like the well it is filling. These are the well's **neighbors**, the green lines in the
diagram. The app compares the well with every other well in the aquifer, using the months when both were read, and picks the 15 wells with the
strongest correlation. Distance doesn't matter. A well 20 km away that follows the well closely is a better neighbor than one next door that
doesn't.

## Step 2: Fill the neighbors' gaps

The neighbors have gaps of their own, and step 3 needs a level from every neighbor in every month. So the app fills their gaps first, shown as
the dotted parts of the green lines. The PCHIP curve fills gaps of up to two years, and matrix completion fills the rest.

Matrix completion puts the neighbors in a table with the 60 wells that have the most complete records, one row for each well and one column
for each month. Wells in one aquifer share a few patterns, such as a wet decade or a long decline. Matrix completion finds these patterns and
uses them to fill the empty cells.

## Step 3: Learn from the readings

Now the app learns how the well's water level is related to its neighbors'. It does this in two parts.

First, the neighbors' records go through a network that remembers, because a water level depends on the months before as well as on the month
itself. The records go in one month at a time, together with the season and a steady trend. The network is made of parts called **reservoirs**.
Some remember a few months and others several years. They run through the records both forward and backward, so a month inside a gap is
described by what came before it and what came after.

Then the app compares the network's output with the well's own readings, in the months when the well was read, and fits a regression between
them. The regression turns the output into water levels that follow the readings, the blue line in the diagram. It is the only part that is
fitted to the well, so each well takes only seconds. The same readings and settings always give the same result.

## Step 4: Fill the well's gap

The regression gives a water level for every month, including the months when the well wasn't read. In the diagram, the blue line now crosses
the gap, and it goes down and comes back up as the neighbors do.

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
