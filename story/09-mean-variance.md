# Chapter 9 · Mean-Variance Optimization

Stages 2 and 3. **Proposed, not approved.** The lines are taken from the pilot
text of 16 November, one per paragraph, so this file shows what that text
does. Prose exists for every line and changes only where a line changes.

| | |
|---|---|
| Question | How should an investor divide wealth among assets that differ in expected return, in volatility and in the way they move together |
| Claim | On the sixteen classes the mean-variance frontier is well determined only at its minimum-variance end, and what that end delivers is set mostly by which assets are eligible, less by the weights chosen among them |
| Needs | The modeled market (2); the excess basis, dominance and quadratic utility (3); the precision of a mean against that of a variance (4); the equity factor (5) |
| Hands on | Minimum variance, tangency and equal weight to the backtest chapter; constraints to 12, the solver to 13, the risk measure to 10 and 11, the inputs to 6, 7 and 28 |
| Afterwards the reader can | compute a portfolio's variance, derive and solve both portfolios long only, trace the frontier, check a solution and measure how firmly a sample determines it |

## The steps

1. **The Sixteen Series in the Mean-Volatility Plane.** The inputs and the dominance among single series, before any optimizer runs.
2. **Portfolio Variance, and Two Assets by Hand.** Why a portfolio is not judged asset by asset: the covariance term, evaluated where every term is visible.
3. **The Minimum-Variance Portfolio.** The problem with N assets at its simplest point, in closed form and as a quadratic program.
4. **The Tangency Portfolio and the Frontier.** All other solutions, the one a riskless asset singles out, and the whole picture in one figure.
5. **The Frontier Through Its Weights.** What each frontier portfolio holds.
6. **Estimation Error at the Two Ends of the Frontier.** How far each end moves when the sample changes.
7. **The Source of the Volatility Reduction.** Whether the low volatility of minimum variance comes from the universe or from combining. The claim is stated here.
8. **The Limits of a Full-Sample Frontier.** What the chapter cannot show, and who takes it up.

## The paragraphs

### Opening

1. *question* · Markowitz: a portfolio has to be judged as a whole, because its risk depends on the covariances as much as on the variances. The chapter states that problem, solves it on the sixteen classes and examines the solutions.
2. *frame* · The allocation is strategic and every moment is estimated on the full sample, so the portfolios describe the sample and could not have been held through it. The backtest chapter repeats the exercise with past data only.
3. *abilities* · What the reader can do afterwards (the last row of the table above).
4. *code* `packages`, `data` · The sixteen class series in excess of the bill; every mean is arithmetic.

### 1 · The Sixteen Series in the Mean-Volatility Plane

1. *opens* · A mean-variance problem takes a mean and a volatility per asset and a correlation per pair. We look at them in the plane in which the rest of the chapter is drawn.
2. *code* `moments` · One table: mean, volatility, and for each series the number of series that dominate it.
3. *idea* · Dominance and efficiency, restated from chapter 3: a dominating asset lies to the northwest.
4. *figure* `fig-09-mu-sigma` · The sixteen series, dominated ones marked.
5. *reads* · The inputs differ widely: the highest volatility is several times the lowest and correlations are moderate, so there is risk to avoid and risk to diversify.
6. *reads* · Twelve of sixteen series are dominated. That says nothing about portfolios yet, because a dominated series can still lower a portfolio's risk through its covariances, and the plane shows none.

### 2 · Portfolio Variance, and Two Assets by Hand

1. *opens* · The comparison of single assets ignores how they move together. We state the variance of a portfolio and evaluate it for two assets.
2. *idea* `eq-09-moments` · Notation; the mean and the variance of a portfolio.
3. *reads* · The mean is a weighted average and the variance is not: every covariance enters, and a small or negative one adds little or subtracts. A portfolio can have a lower volatility than each of its assets (Markowitz 1952, 1959).
4. *idea* `eq-09-two-asset` · With two assets the weight of lowest variance has a formula.
5. *code* `two-asset-inputs`, `two-asset-solution` · The three inputs for `US_equity` and `US_government`, and the solution.
6. *worked* · The formula with the sample numbers in it: covariance, weight, portfolio volatility.
7. *reads* · The mix has a lower volatility than the government series alone, although it adds an asset several times as volatile, because the correlation is negative.
8. *figure* `fig-09-two-asset` · Every long-only mix of the two series, at the sample correlation and at four hypothetical ones.
9. *reads* · At a correlation of one the mixes lie on a straight line; each lower correlation bends the curve to the left; at minus one the two combine into a riskless position.
10. *check* · The two-asset formula returns the same weight as the matrix formula of the next step.

**Parked:** S09-01 (true of no other portfolio characteristic), S09-04 (the formula shorts at a correlation of plus one).

### 3 · The Minimum-Variance Portfolio

1. *opens* `eq-09-problem` · With N assets the question is the same: for each target mean, the portfolio of least variance. We solve it first without the return constraint.
2. *idea* `eq-09-gmv` · The closed form. Expected returns do not appear in it, so this is the only portfolio of the chapter that needs no estimate of them.
3. *code* `closed-form` · The formula evaluated on the sample covariance matrix.
4. *reads* · The closed form sells several series short. Mandates forbid that, and under a sign constraint the problem is a quadratic program: no formula, but convex and solved numerically.
5. *method* · `PortfolioAnalytics` separates specification from solution. We wrap the solve in `solve_checked()`, which stops when no weights come back.
6. *code* `spec` · Specification and solve with `ROI`.
7. *warning* · `optimize.portfolio()` can return without weights and without an error: four cases, one demonstration line.
8. *code* `portfolio-stats` · Mean, volatility and Sharpe ratio of any weight vector, indexed by name.
9. *reads* · The solution holds few series and puts 82% into `US_government`: without short positions, minimizing variance means buying the least volatile series and adding what lowers the total further.
10. *reads* · Concentration is not a sign of bad inputs: a dominant common factor produces it with exact inputs (Green and Hollifield; Clarke, de Silva and Thorley), and chapter 5 found that factor.

**Parked:** P09-10 (the closed form against the solver in full, as the solution of exercise 2).

### 4 · The Tangency Portfolio and the Frontier

1. *opens* · Minimum variance solves the problem at one point. Every other target return gives the rest, and a riskless asset singles one of them out.
2. *idea* `eq-09-frontier` · The frontier in closed form (Merton): a hyperbola with minimum variance at its vertex; the branch above is the efficient frontier.
3. *idea* `eq-09-tangency` · A riskless asset separates the choice (Tobin): every investor holds the same risky portfolio, the one with the highest Sharpe ratio. Sharpe builds the CAPM on it; Roll: a test has to identify it.
4. *method* · Long only, neither closed form applies. `create.EfficientFrontier()` solves on a grid of target returns, and `maxSR = TRUE` returns the tangency portfolio.
5. *code* `tangency` · Frontier and tangency portfolio, with the assertion that the result has the best Sharpe ratio on the frontier.
6. *warning* · A mean and a volatility objective do not ask for the tangency portfolio: without `maxSR = TRUE` the call maximizes quadratic utility.
7. *code* `frontier-points` · What an investor might hold instead (equal weight, 60/40, utility optima at four risk aversions), all in one data frame.
8. *figure* `fig-09-frontier` · Frontier, single series, reference portfolios, capital allocation line.
9. *reads* · The tangency portfolio's weights and the four Sharpe ratios. Its ratio is the highest by construction, since the weights were chosen on the same data.
10. *reads* · The frontier is the upper left boundary of what a long-only investor can reach, and it ends in a single series. Every other series and both reference portfolios are dominated.
11. *reads* · The utility optima lie on the frontier and move left as risk aversion rises. The capital allocation line starts at the origin and touches the frontier at the tangency portfolio.

**Parked:** S09-02 (the lower branch), S09-08 (the frontier is many problems, not one), S09-09 (total returns move the tangent), P09-07 (the package's own charts).

### 5 · The Frontier Through Its Weights

1. *opens* · The plane shows where a frontier portfolio lies and hides what it holds.
2. *code* `frontier-weights` · The weights of all frontier portfolios in long form, and the series held at least once.
3. *figure* `fig-09-ef-weights` · Weights against the volatility of the portfolio.
4. *reads* · Three series carry the frontier: `US_government` on the left, `US_equity` in the middle, the series with the highest mean alone at the end. Several series are never held.
5. *reads* · `US_credit` enters at the tangency portfolio and grows to its right, although its skewness is the most negative of the sixteen: a problem in two moments has no term for asymmetry.

**Parked:** P09-12 (where each series enters and leaves, as a table), S09-07 (the skewness is one month).

### 6 · Estimation Error at the Two Ends of the Frontier

1. *opens* · Every portfolio so far is a function of the sample moments. We measure how far the two portfolios move when the sample changes.
2. *idea* · The two ends use the sample differently: minimum variance needs the covariance matrix only, everything to its right also needs the means, which a sample estimates far less precisely (Merton; Jobson and Korkie; Best and Grauer; Chopra and Ziemba; Michaud).
3. *method* · A block bootstrap in twelve-month blocks; for each resampled history, the turnover from the full-sample portfolio.
4. *code* `bootstrap` · Two hundred histories, both portfolios solved on each.
5. *figure* `fig-09-bootstrap` · The two distributions of turnover.
6. *reads* · Minimum variance stays close to its full-sample weights in every history. The tangency portfolio moves several times as far.
7. *reads* · Only the sample differs, so both spreads are estimation error. The sample determines the minimum-variance end and leaves the tangency end open, and holding less of the tangency portfolio does not repair that.

**Parked:** S09-06 (why the inverse amplifies an error), S09-11 (the unstable end is not free), E09-02 (other block lengths).

### 7 · The Source of the Volatility Reduction

1. *opens* · Minimum variance is the well-determined end, so it matters what produces its low volatility: a low-volatility asset in the universe, or the combination of imperfectly correlated ones.
2. *table* `tbl-09-universes` · Two universes, sixteen mixed classes and five equity classes: average correlation, minimum-variance volatility, lowest single volatility, effective positions, discount.
3. *reads* · The equity universe spreads over more effective positions, and the two discounts are of similar size. More positions did not buy a larger reduction.
4. *code* `subuniverses` · Forty random subsets of each size from three to fifteen.
5. *figure* `fig-09-universes` · Minimum-variance volatility against the lowest single volatility, one point per subset.
6. *reads* · Every point lies below the line, and the distance to it is what combining contributes: the median discount and its range.
7. *reads* · The level comes from the least volatile member: it explains most of the variation across subsets, the average correlation little.
8. *claim* · The frontier is well determined only at its minimum-variance end, and what that end delivers is set mostly by which assets are eligible.

**Parked:** S09-12 (the third regression), S09-13 (the free lunch, and the forward reference to chapter 15), P09-13 (the two frontiers in one figure, as the solution of exercise 3).

### 8 · The Limits of a Full-Sample Frontier

1. *limit* · The tangency portfolio's Sharpe ratio was measured on the months that chose its weights. A test an investor could have run estimates on the past and scores on what follows (DeMiguel, Garlappi and Uppal; Jagannathan and Ma); the backtest chapter builds it on the three rules of this chapter.
2. *hands on* · What the chapter held fixed and which chapter varies it: the constraints, the risk measure, the inputs, the solver.

### Takeaways and exercises

Five takeaways: the covariance term; minimum variance as a quadratic program that needs no means; the tangency portfolio and `maxSR`; the two ends under resampling; the universe. Three exercises: add the money-market series; allow short positions and compare both ends; add the frontier of the five equity classes.
