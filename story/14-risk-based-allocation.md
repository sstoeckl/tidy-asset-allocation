# Chapter 14 · Risk-Based Allocation

Stages 2 and 3. **Proposed, not approved.** The lines are taken from the pilot
text of 16 November, one per paragraph, so this file shows what that text
does. Prose exists for every line and changes only where a line changes.

| | |
|---|---|
| Question | How can a portfolio be built from estimates of risk alone, without a forecast of expected returns |
| Claim | The risk-based rules are one family with two unrestricted members, minimum variance and maximum diversification; every other rule is one of the two with part of the covariance matrix assumed away, and each is the tangency portfolio only under beliefs the sample does not support |
| Needs | The tangency portfolio and minimum variance (9); the register and its protocol (25, 23); reverse optimization (6); the instability of the inverse (7); the price of an error in the means (8); the solver classes (13) |
| Hands on | The estimated tree to chapter 15, which replaces it by a specified hierarchy; the changing covariance matrix to chapter 19; four new rows to the register |
| Afterwards the reader can | decompose the risk of a portfolio by position, compute the portfolio that meets a risk budget, build the five rules and add them to the register |

The claim is not stated in one place in the pilot text. It is spread over
steps 5 and 7. If it is approved, it gets one paragraph in step 7.

## The steps

1. **Capital Shares and Risk Shares.** The share of risk in each position, for equal weights and for minimum variance: the two ends of the family.
2. **Risk Budgets and the Equal-Risk Portfolio.** Fix the risk shares and solve for the weights; equal risk and inverse volatility as cases.
3. **Minimum Correlation and Maximum Diversification.** Two rules that aim at low correlation, both from one quadratic program.
4. **Hierarchical Risk Parity.** Allocation along an estimated tree, without an inverse.
5. **The Assumptions Behind Each Rule.** The beliefs under which each rule would be the tangency portfolio.
6. **Risk Budgets in PortfolioAnalytics.** What the package's own objective returns for this problem.
7. **The Seven Portfolios Side by Side.** Weights, volatility and concentration on the full sample.
8. **The Family Out of Sample.** Four new rows of the register, and what they can and cannot show.

## The paragraphs

### Opening

1. *question* · A portfolio from estimates of risk alone: volatility splits exactly into one contribution per position (Qian), and a rule can equalize them (Maillard, Roncalli and Teiletche). Such rules use the covariance matrix only and leave out the means, whose error is the costliest.
2. *frame* · Minimum variance is the oldest member of the family and equal weighting its limiting case; five rules stand between. We build each and state the beliefs under which it would be the tangency portfolio.
3. *abilities* · The rules serve strategic allocation; what the reader can do afterwards.
4. *code* `packages`, `data` · The sixteen class series in excess of the bill.

### 1 · Capital Shares and Risk Shares

1. *opens* · A portfolio is described by its weights, the share of capital in each position. We measure the share of risk for two portfolios of earlier chapters.
2. *idea* `eq-14-euler` · Volatility is homogeneous of degree one, so it splits into one term per position: weight times marginal risk.
3. *idea* · The split is exact (Qian); dividing by the volatility gives risk shares that sum to one.
4. *code* `risk-share` · `risk_share()`, for equal weights and for minimum variance.
5. *figure* `fig-14-shares` · Capital share against risk share for every series, both portfolios.
6. *reads* · Under equal weights every series has the same capital, and the risk shares differ widely.
7. *reads* · Under minimum variance capital share and risk share coincide. That is its first-order condition: the marginal risks of all series held are equal.
8. *frame* · Equal weighting equalizes the weights, minimum variance the marginal risks. The next rule equalizes their product.

### 2 · Risk Budgets and the Equal-Risk Portfolio

1. *opens* · A risk budget fixes the risk shares and asks for the weights, as a mandate does when it limits the risk of a class.
2. *idea* `eq-14-budget` · The risk-budget portfolio.
3. *idea* `eq-14-erc` · Equal risk contribution is the equal budget; it exists and is unique long only (Maillard et al.), for any positive budget (Roncalli).
4. *idea* `eq-14-spinu` · No closed form, but convex: the budget condition is the first-order condition of Spinu's program.
5. *method* · The program is minimized one coordinate at a time; each coordinate solves a quadratic (Griveau-Billion et al.).
6. *code* `risk-budget` · `risk_budget()` for any budget; the five largest weights of the equal-risk portfolio.
7. *reads* · Every risk share is one sixteenth, and the least volatile series receives the largest weight.
8. *idea* `eq-14-inverse-vol` · With equal correlations the equal-risk portfolio is inverse volatility, which needs no iteration.
9. *code* `inverse-vol` · The package's `inverse.volatility.weight()`, and the range of its risk shares.
10. *reads* · With unequal correlations the rule is an approximation, and the single division by volatility closes most of the distance to equal risk.

**Parked:** S14-01 (the log barrier; the least-squares formulation of Bai et al.), S14-03 (a mandate written in risk survives a change in volatility), P14-10 (the class budget as a worked case).

### 3 · Minimum Correlation and Maximum Diversification

1. *opens* · Equal risk and inverse volatility spread risk. Two further rules aim at low correlation, and both are minimum-variance problems on a transformed matrix.
2. *idea* · Minimum correlation: the minimum-variance problem on the correlation matrix. It ignores how volatile a series is.
3. *idea* `eq-14-div-ratio` · Maximum diversification maximizes the ratio of average volatility to portfolio volatility (Choueifaty and Coignard).
4. *method* · A substitution turns the ratio into the minimum-correlation problem, so one quadratic program gives both; `min_quad()` is asserted against the package's minimum-variance weights.
5. *code* `min-corr-max-div` · Both portfolios, and four diversification ratios.
6. *reads* · Maximum diversification has the highest ratio. Both rules hold the same few series and almost no credit, which moves with government bonds of its currency.
7. *reads* · The two differ in the weight of `US_government`, where the division by volatility moves weight to the least volatile series.

### 4 · Hierarchical Risk Parity

1. *opens* · The three quadratic programs rest on the inverse of an estimated matrix, the least stable part of the estimate (chapter 7). Hierarchical risk parity allocates without inverting (López de Prado).
2. *idea* · Three stages: correlations become distances and a tree; the series are ordered along the tree; the budget is split by recursive bisection in inverse proportion to the variances of the halves.
3. *method* · The linkage decides the tree (Raffinot); we use single linkage. `tree_order()` and `hrp()`.
4. *code* `hrp` · The weights in the order of the tree.
5. *reads* · The tree separates equities and the commodity from fixed income, and the weights follow the variances. Correlations enter only through the order; with a diagonal matrix the rule is inverse variance.

**Parked:** S14-04 (defined for a singular matrix), S14-05 (the claim of more stability out of sample), S14-06 (the package does not implement it).

### 5 · The Assumptions Behind Each Rule

1. *opens* · No rule uses expected returns, yet each solves the mean-variance problem for some beliefs. Stating them puts the seven rules on one scale.
2. *idea* `eq-14-implied` · A portfolio is the tangency portfolio when expected returns are proportional to its marginal risks.
3. *idea* · This is reverse optimization applied to a rule. Minimum variance asks for equal expected returns, maximum diversification for equal Sharpe ratios.
4. *table* `tbl-14-assumptions` · For each rule, the belief about expected returns and the restriction on the covariance matrix.
5. *check* · Four rows of the table, computed.
6. *reads* · Two beliefs organize the table. The family has two unrestricted members, and every other rule is one of them with part of the covariance matrix assumed away.
7. *reads* · For any covariance matrix the volatility of equal risk lies between those of minimum variance and equal weighting (Maillard et al.); the three numbers.
8. *limit* · Neither belief holds on the modeled market. Each rule is optimal for beliefs the sample does not support, and its case rests on what it avoids: an estimate of expected returns.

### 6 · Risk Budgets in PortfolioAnalytics

1. *opens* · The package has an objective for risk budgets. The problem is convex, so a convex solver should handle it, and we check which solver does.
2. *code* `spec` · The package's own objective value for three known portfolios.
3. *reads* · The objective is zero at the equal-risk portfolio and ranks inverse volatility ahead of equal weights, so the specification describes the right problem.
4. *code* `searches`, *table* `tbl-14-searches` · Three solvers on the equal-risk objective, and a search on a 10% cap.
5. *reads* · No solver returns the equal-risk portfolio. `ROI` and `CVXR` return minimum variance without a message, `DEoptim` returns its starting weights, and the cap is not met.
6. *warning* · A risk-budget objective is accepted and not solved. Compute the portfolio directly and assert its risk shares.

**Parked:** P14-03 (the other searches, for appendix D).

### 7 · The Seven Portfolios Side by Side

1. *opens* · Seven portfolios from one covariance matrix, compared by weights, volatility and concentration.
2. *code* `family`, *figure* `fig-14-weights` · The seven weight vectors, ordered from the highest portfolio volatility to the lowest.
3. *reads* · Three groups: equal weighting, inverse volatility and equal risk hold all sixteen series; the three quadratic programs hold few; hierarchical risk parity holds all and still gives the least volatile series a large weight.
4. *code* `concentration`, *table* `tbl-14-concentration` · Volatility, Herfindahl index, diversification ratio and effective number of bets (Meucci) for each rule.
5. *reads* · One family between equal weighting and minimum variance: every volatility lies between theirs, and it falls as the weight of `US_government` rises, minimum correlation excepted.
6. *reads* · The rules differ most in how they concentrate risk, from sixteen effective bets under equal risk to very few under minimum variance.

**Parked:** S14-02 (the trade stated in its own units), P14-07 (the leverage argument of Asness, Frazzini and Pedersen), P14-06 (`diversification()`), E14-02 (another measure of effective bets). If the claim is approved, its paragraph stands here.

### 8 · The Family Out of Sample

1. *opens* · Full-sample weights describe what a rule holds; the backtest measures what it would have earned. The register holds three of the seven rules, and we add the other four under its protocol.
2. *method* · `pm_strategy()` takes a weighting rule in place of an optimizer; `as_strategy()` wraps a function of the covariance matrix; the run is asserted to reproduce the register's three rows.
3. *code* `oos-run`, *table* `tbl-14-oos` · Sharpe ratio with its standard error, and turnover, for the seven rules.
4. *reads* · The run reproduces the register. The standard errors are large against the differences between neighboring rules and every 95% interval overlaps every other, so the table does not rank the rules.
5. *reads* · Turnover carries no sampling error: lowest for equal weighting, highest for hierarchical risk parity, whose tree is estimated again every month. The rows show that every rule runs without a failed period and what it costs to run.
6. *limit* · Every rule but equal weighting depends on an estimated covariance matrix. Salcher, Stöckl and Hanke measure four of them beside rules that use forecasts; the matrix changes over the sample (chapters 7 and 19); the tree is itself an estimate, which chapter 15 replaces by a specified hierarchy.

**Parked:** P14-08 (inverse volatility against the tangency portfolio), P14-09 (the covariance matrix inside and outside the credit crisis).

### Takeaways and exercises

Five takeaways: the exact split and the first-order condition of minimum variance; the risk budget as a convex problem; the three further rules as restricted or transformed minimum-variance problems, each a tangency portfolio under a stated belief; the package's objective is accepted and not solved; out of sample only turnover separates the rules. Three exercises: a class budget and what it means for a mandate; a seventeenth series that copies one; other linkages for the tree.
