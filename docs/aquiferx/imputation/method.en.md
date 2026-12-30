# How MC+LNN Works

MC+LNN estimates a well's missing water levels from other wells in the same aquifer. You can run Impute Gaps without knowing how it works,
but knowing the steps helps you judge the results. It fills one well at a time, in four steps:

![Four steps: find the neighbors of a well with a gap, fill the gaps in the neighbors' records, learn from the well's readings, and fill the well's gap](../../static/images/aquiferx/impute-steps.png)

The name comes from the methods in steps 2 and 3. **Matrix completion** (MC) fills the neighbors' gaps, and a **liquid neural network** (LNN)
helps learn how the well's water level is related to its neighbors'.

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

The neighbors have gaps of their own, and the next steps need a level from every neighbor in every month. So the app fills their gaps first, shown as
the dotted parts of the green lines in the diagram at the top of the page. The PCHIP curve fills gaps of up to two years, and matrix
completion fills the rest.

Matrix completion puts the neighbors in a table with the 60 wells that have the most complete records, one row for each well and one column
for each month. Wells in one aquifer share a few patterns, such as a wet decade or a long decline. Matrix completion finds these patterns and
uses them to fill the empty cells. Here is the table for well A, with only its 15 neighbors and with one cell for each year, to keep it
readable:

![The table of well A's 15 neighbors: on the left, many cells are empty, and on the right, matrix completion has filled them](../../static/images/aquiferx/mclnn-table.png)

On the left, the white cells are the years when a neighbor has no level. On the right, matrix completion has filled them.

## Step 3: Learn from the readings

In the months when the well was read, the app knows both the well's level and its neighbors' levels. It uses these months to work out a rule
that gives the well's level from the neighbors' levels. For well A, they are the months before the gap and after it, in blue here:

![Three neighbors above and well A below, with the years when well A was read marked: here the app learns the rule](../../static/images/aquiferx/mclnn-learn.png)

The lowest of the three green lines is well B. When its level rises 1 ft, well A's typically rises about 3 ft. The app's rule works in the same
way, but it uses all 15 neighbors together.

The rule also has to take time into account, because a water level depends on the months before as well as on the month itself. So the app
doesn't put the neighbors' levels straight into the rule. They first go through a network that remembers, the liquid neural network in the
method's name. This is how it works for well A, with the same three neighbors:

![The neighbors' records, the season and a steady trend go into the network, and the rule turns the network's output into levels that follow well A's readings](../../static/images/aquiferx/mclnn-network.png)

The neighbors' records go in one month at a time, together with the season and a steady trend. The network is made of parts called
**reservoirs**. Some remember a few months and others several years. In the diagram, the reservoir with the short memory goes up and down with
every season, and the one with the long memory changes slowly. The reservoirs run through the records both forward and backward, so a month
inside a gap is described by what came before it and what came after.

The rule is a regression that turns the network's output into the well's level. It is the only part that is fitted to the well, so each well
takes only seconds. The same readings and settings always give the same result.

## Step 4: Fill the well's gap

In the gap, the app knows only the neighbors' levels. It puts them through the same network and into the rule from step 3, and the rule gives
the well's level:

![The same wells with the gap from 1961 to 1984 marked: here the app uses the rule, and a blue line fills the gap in well A's record](../../static/images/aquiferx/mclnn-fill.png)

The blue line is the MC+LNN estimate. It rises over the years as the neighbors do. When the readings start again in 1984, the estimate is close
to them.

The app uses the estimate in gaps of 6 months or longer. In shorter gaps, it keeps the PCHIP curve.

## Beyond the record

The same steps give the estimate before a well's first reading and after its last, with one change. The app leaves out the steady trend that
goes into the network, because a trend that keeps going for years can end up far from the real water level. The estimate follows only the neighbors and the
season.

Even then, the estimate can go too far, mostly at wells with few readings. So the app uses the average of the estimate and the well's first
or last reading. In our tests, the average was closer to the real levels than the estimate alone or the reading alone.

The estimate also needs neighbors to follow. In a month when fewer than 5 of them have data, the app doesn't use the estimate and repeats the
last level it had. Well A shows both cases before its first reading in 1953:

![Well A before its first reading in 1953: the average of the MC+LNN estimate and the first reading back to 1944, and one level repeated back to 1943](../../static/images/aquiferx/mclnn-beyond.png)

Back to October 1944, enough of the neighbors have data, so the app uses the average, halfway between the estimate and the first reading. In
the months before that, it repeats the level of October 1944. It stops in 1943, 10 years before the first reading.

## Testing the estimates

In a gap, there are no readings to show how good the estimate is. So the app tests MC+LNN in years when the well was read. It sets some of the
readings aside, as if the well had never been read then, and estimates the levels without them. Then it compares the estimates with the
readings it set aside. The app does this in two tests, and you see the results of both above the well's chart (see
[Reading the Results](results.md#checking-one-well)).

### Hidden readings

The first test makes a gap in the middle of the record. The app hides five years of the well's readings and fills those years twice, with all
four steps of MC+LNN and with the PCHIP curve. Then it compares both with the **hidden readings**. This is the test at (C-23- 2)30bcc- 1, a well in
Central Sevier Valley that was read once a year:

![Five years of readings hidden at one well: the MC+LNN estimate rises and falls with them, and the PCHIP curve runs below them](../../static/images/aquiferx/mclnn-hidden.png)

The white dots are the hidden readings. They show a rise in 2012 that the app doesn't know about during the test. The MC+LNN estimate shows the
rise too, and it is typically 0.85 ft off the hidden readings. The PCHIP curve misses it and is typically 5.19 ft off.
In the other years, where the lines are dashed, the app has the readings, and both lines stay close to them.

A well can be tested this way only if it has enough readings around the middle of its record. At Escalante, 109 of the 213 wells could be
tested, and MC+LNN was closer than PCHIP at 87 of them. In three other aquifers in the Sample Data, it was closer at 67 to 80% of the wells
tested.

### R² and RMSE

The second test covers the whole record. The app leaves out one sixth of the readings, works out the rule of step 3 from the rest, and
estimates the ones it left out. It does this in six rounds, until every reading has been left out once. These are the rounds at a well that was
read once or twice a year:

![Six rounds on one well: in each round, a different sixth of its readings is left out and estimated from the rest](../../static/images/aquiferx/mclnn-sixths.png)

Two numbers sum up how close the estimates are to the readings that were left out. **RMSE** is the typical size of the error, in feet or
meters. **R²** tells you how well the estimates follow the ups and downs of the readings, and a value close to 1 is good.

In a real gap, the estimate can be further off than these two tests suggest. MC+LNN depends on the readings at the neighbors, and in the years
when a well wasn't read, its neighbors were often read less too.

## The equations

In **step 2**, the app fills the neighbors' gaps with a matrix completion method called SoftImpute (Mazumder et al., 2010). Each well's record
is a row of the matrix **X**, scaled to a mean of 0 and a standard deviation of 1. The empty cells start at 0 and are replaced again and again by

$$
\mathbf{Z} = \mathbf{U}\,\max(\mathbf{S} - \lambda, 0)\,\mathbf{V}^\mathsf{T}
$$

until they stop changing. Here **U S V**<sup>T</sup> is the singular value decomposition of **X**, and λ removes the weak patterns.

In **step 3**, the network turns the filled records into the inputs of the rule. Each of its reservoirs has 64 units with random weights that
never change. In month *t*, a reservoir combines the inputs **u**<sub>t</sub> with its own state from the month before, **h**<sub>t−1</sub>:

$$
\begin{aligned}
\mathbf{z}_t &= \tanh\left(\mathbf{W}_\text{in}\,\mathbf{u}_t + \mathbf{W}\,\mathbf{h}_{t-1} + \mathbf{b}\right) \\
\mathbf{g}_t &= \sigma\left(\mathbf{A}\,\mathbf{z}_t + \mathbf{c}\right) \\
\mathbf{h}_t &= \mathbf{g}_t \odot \mathbf{h}_{t-1} + (1 - \mathbf{g}_t) \odot \mathbf{z}_t
\end{aligned}
$$

The gate **g**<sub>t</sub> sets how much of the old state each unit keeps. The rule itself is a ridge regression. It is fitted to the readings,
**y**, from the states and the inputs in the months with readings, **F**. Each column of **F** is scaled to a mean of 0 and a standard
deviation of 1, and **y** is centered on its mean:

$$
\mathbf{w} = \left(\mathbf{F}^\mathsf{T}\mathbf{F} + \alpha \mathbf{I}\right)^{-1} \mathbf{F}^\mathsf{T}\mathbf{y}
$$

The penalty α is the one that best predicts the parts of the record left out of the fit.

In **step 4**, the app applies the weights **w** to the states and the inputs in the months of the gap. It does this with three networks that
have different random weights, and the estimate is their average.

## References

Mazumder, R., Hastie, T., and Tibshirani, R. (2010). Spectral regularization algorithms for learning large incomplete matrices.
*Journal of Machine Learning Research*, 11, 2287–2322.
