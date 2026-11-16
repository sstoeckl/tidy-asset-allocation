# Parked material

A chapter rebuilt in the step form keeps the core of the present chapter.
Everything else it had is listed here, so that it can be put back later and in
the right place. Nothing on this list is lost: every entry names the lines of
the chapter as it stood before the rebuild.

Baseline: `80e4060`

Every source below is `chapters/<file>` at that commit. To read an entry:

```bash
git show 80e4060:chapters/09-mean-variance.qmd | sed -n '1348,1478p'
```

**Status.** *parked*: no place decided. *assigned*: a destination is named and
nothing is written there yet. *replaced*: the rebuilt chapter makes the same
point in another way, and the old form is kept here in case it is wanted back.
*withdrawn*: it does not hold and must not return as written. *placed*: written
into its destination, with the commit.

**Not listed.** Sentences that only announce or repeat: roadmap paragraphs,
transitions, and a result stated a second time. Changes of method are not left
out material either (one return basis in every figure, `maxSR = TRUE` in place
of a frontier scan, coordinate descent in place of the fixed point); they are
in the notes file of the chapter under "Choices".

**The floor under this list.** `python tools/parked-check.py` compares each
rebuilt chapter with the baseline and fails if a figure, table or equation
label, a citation or a callout title has gone and is named nowhere below.
Arguments without a label are not seen by the script. They were found by
reading the present chapter paragraph by paragraph against the rebuilt one.

**Words** count the lines given, code included.

## Chapter 9 · Mean-Variance Optimization

File `09-mean-variance.qmd`, 10,239 words at the baseline, 6,369 in the pilot.

### Pieces

| ID | Piece | Lines | Words | Where it could go | Status |
|---|---|---|---|---|---|
| P09-01 | The constraint ladder: four frontiers under no short-sale limit, long only, a 25% cap and group limits. Chunk `constraint-ladder`, `tbl-09-ladder`, `fig-09-ladder`, two paragraphs, and the assertion that the group limits are bound by name | 1348–1478 | 822 | Chapter 12, as its opening picture; it has a `fig-12-ladder` of its own | assigned |
| P09-02 | The out-of-sample subsection: `tbl-09-oos`, the hidden block `oos-ranking` with its assertions over the nine cells of the register, three paragraphs on the share of the promised Sharpe ratio each rule keeps, the 120-month window, and the reading of DeMiguel, Garlappi and Uppal | 1480–1589 | 759 | The backtest chapter, as its first reading. The assertions move with the text | assigned |
| P09-03 | Callout `The solver most examples use is the wrong one`: `DEoptim` approximates a quadratic program and stops at two thirds to three quarters of the attainable Sharpe ratio | 648–661 | 117 | Chapter 13, which measures it. The pilot's warning keeps one sentence | assigned |
| P09-04 | The `CVXR` solver whitelist: the source lines of `optimize.portfolio()` that dispatch on the second element, chunks `cvxr-whitelist` and `silent-failure`, and `solve_checked()` with a `cli_abort()` message that names the valid solvers | 663–717 | 232 | Appendix D. The pilot keeps one demonstration line and a plain `stop()` | assigned |
| P09-05 | Callout `An exact budget constraint can be reported as infeasible`: two opposing inequality rows, `quadprog` reports infeasible, 30 of 312 rolling windows fail on the CRAN release | 719–732 | 119 | Appendix D beside the pull request, and the backtest chapter where it bites. The count is a CRAN measurement and cannot be recomputed on the pinned build | assigned |
| P09-06 | The return-target trap: chunk `target-trap`, four routes, and the finding that `CVXR` drops a target on the objective and maximizes quadratic utility at the default risk aversion | 734–784 | 273 | Appendix D, or chapter 12 where return targets sit among the constraints | assigned |
| P09-07 | The package's own charts: `chart.EfficientFrontier()` (`fig-09-native-frontier`) with its two defaults `rf = 0` and `match.col = "ES"`, and `chart.EF.Weights()` (`fig-09-ef-weights-native`) | 786–804, 1040–1047 | 197 | Appendix D or a collapsed check under the frontier figure. **The pilot no longer calls either function**, which touches the rule that the book uses most of the package | parked |
| P09-08 | Arithmetic against compounded means: `tbl-09-drag`, one paragraph, the columns `gap` and `half_var` of the moments table and the assertion on them | 328–331, 343–366 | 240 | Chapter 3, which owns the variance drag | assigned |
| P09-09 | `tbl-09-anchors`: minimum variance, tangency, 60/40 and equal weight with volatility, excess return, Sharpe ratio and positions held | 505–526 | 127 | The pilot prints the frame of plotted points and gives the four Sharpe ratios in the text. The column of positions held is gone | replaced |
| P09-10 | Callout `Worked: the closed form of @eq-09-gmv against the solver`: the constants of Merton evaluated, the closed-form weights of both portfolios, a table of closed form against long only, the vertex identity and the maximum Sharpe ratio against the square root of C, and what the long-only constraint costs at the tangency. Chunks `closed-form-gmv`, `closed-form-compare`, `closed-form-identities` | 573–642 | 354 | The solution of the pilot's exercise 2, which asks for exactly this comparison; the check of the two identities could sit in the proofs appendix. The pilot keeps three lines that evaluate the closed form | assigned |
| P09-11 | Callout `Worked: the same five portfolios, four different ways of asking`: quadratic-utility optima against the frontier return at the same volatility, with the gap as a diagnostic. Chunk `equivalences` | 950–983 | 167 | The pilot asserts that every utility optimum lies on the frontier and says so in one sentence | replaced |
| P09-12 | Callout `Worked: where each asset enters and leaves`: for every series the range of volatility over which the frontier holds it, and its peak weight. Chunk `entry-exit` | 1049–1080 | 194 | A collapsed check in the weights step. The pilot prints which series are held and says how many never are | parked |
| P09-13 | `fig-09-two-frontiers`: the frontier of the five equity classes on that of the sixteen, and the paragraph that the eleven other series add nothing above and a floor below | 1226–1275 | 286 | The solution of the pilot's exercise 3. The pilot's figure of the sub-universes carries the argument | assigned |
| P09-14 | `tbl-09-bootstrap`: mean, median and 95th percentile of the turnover under resampling | 1129–1141 | 83 | The pilot shows the two distributions as a figure. The median is no longer printed | replaced |
| P09-15 | Callout `Worked: two assets, by hand`, as a box. The arithmetic is now in the running text of step 2. Not carried over: the printed sweep over seven correlations (chunks `two-asset-rho`, `two-asset-weights`), which a figure replaces | 196–221 | 211 | Nothing to restore unless the printed table is wanted beside the figure | replaced |

### Single statements

| ID | Statement | Lines | Where it could go | Status |
|---|---|---|---|---|
| S09-01 | A volatility below that of every constituent is true of no other portfolio characteristic the book uses | 73–74 | Step 2, after the variance formula | parked |
| S09-02 | The lower branch of the frontier is attainable and never chosen, because the upper branch offers more return at the same volatility | 100–104 | Step 4, where the efficient frontier is defined | parked |
| S09-03 | The riskless combinations at a correlation of plus or minus one are the two-asset case of `eq-07-riskless`: a singular covariance matrix has a combination of zero estimated variance, and an optimizer finds it | 222–225 | Chapter 7, which owns that equation, as a backward reference to step 2 | assigned |
| S09-04 | The two-asset formula needs no positivity and shorts at a correlation of plus one, as the closed form does on sixteen assets | 225–228 | Step 2 or step 3. The pilot's figure draws long-only combinations only | parked |
| S09-05 | The frontier is a parabola in mean-variance space; its vertex has variance 1/A, and the highest attainable Sharpe ratio is the square root of C | 276–279 | With P09-10 | assigned |
| S09-06 | The mechanism of Best and Grauer: the inverse of the covariance matrix multiplies the means, so the effect of an error in a mean grows as the matrix nears singularity | 296–299 | Chapter 8. The pilot says only that one mean can move every weight | assigned |
| S09-07 | The skewness of `US_credit` is the work of a single month, and a tail measure estimated from the historical returns does not see one month either; only the moment-based estimate does | 563–571 | Chapter 10 or 11, which the old text pointed to | assigned |
| S09-08 | No single problem has the frontier as its solution: it is where the answers of many quadratic programs landed. The capital allocation line is not a function the package offers | 808–819 | Step 4 | parked |
| S09-09 | Plotting total returns moves the intercept of the capital allocation line to the bill's return and changes which frontier point is tangent | 939–943 | Step 4, possibly as the warning of the figure. The present chapter's own figures made this mistake (review log, 16 November) | parked |
| S09-10 | The guard in `turnover()`: given `NULL` the unguarded arithmetic returns zero, so a failed solve would count as a portfolio that did not move | 1106–1113 | Not needed while every solve passes through `solve_checked()`, which stops first. Belongs with the backtest chapter's treatment of failed periods | parked |
| S09-11 | The unstable end is not free: chapter 23 prices its turnover, and the result motivates the shrinkage of chapter 15 and the robust formulations of Part VIII | 1151–1158 | The closing step names other chapters; the claim itself belongs to chapters 23 and 8 | assigned |
| S09-12 | Lowest volatility, average correlation and the size of the universe together explain the level of minimum variance (the third regression) | 1335–1337 | Step 7 | parked |
| S09-13 | The claim that diversification is the only free lunch is usually offered as though the combining did the work; this is the book's first argument for effort on the eligible universe, and chapter 15 returns to it | 1339–1346 | Step 7. The pilot states the claim without the forward reference | parked |

### Takeaways and exercises

| ID | Item | Lines | Where it could go | Status |
|---|---|---|---|---|
| T09-01 | Takeaway: concentration is not automatically a symptom of bad estimates | 1599–1601 | The text of step 3 keeps the argument with both citations; it is no longer a takeaway | replaced |
| T09-02 | Takeaway: out of sample the tangency portfolio keeps the smallest share of what it promised | 1609–1613 | With P09-02 | assigned |
| E09-01 | Old exercise 2: verify the closed form of the minimum-variance portfolio against the solver | 1621–1625 | Partly in the text of step 3; the rest is the pilot's exercise 2 | replaced |
| E09-02 | Old exercise 3: repeat the bootstrap with blocks of 1, 3 and 24 months | 1626–1628 | The stability step; it finishes a check the chapter leaves open | parked |
| E09-03 | Old exercise 4: relax the budget to 0.99–1.01 on every rolling window and count the failed solves | 1629–1632 | The backtest chapter, with P09-05 | assigned |
| E09-04 | Old exercise 5: argue whether a loss-averse investor would hold `US_credit` | 1633–1637 | Chapter 10 | assigned |

### Left out as repeats of another chapter

The three reasons for the excess-return basis (lines 39–45; chapter 3 gives
them). The comparison of how far the rolling mean and the rolling volatility
wander (lines 1085–1088; chapter 4 measures it, and the pilot cites it without
the two numbers).

## Chapter 14 · Risk-Based Allocation

File `14-risk-based-allocation.qmd`, 3,211 words at the baseline, 5,008 in the
pilot. The pilot grew: it adds four rules. What it left out is below.

### Pieces

| ID | Piece | Lines | Words | Where it could go | Status |
|---|---|---|---|---|---|
| P14-01 | The fixed-point iteration `erc()`, six lines, with its weights and the remark that it converges in milliseconds | 104–131 | 117 | Nowhere as a method: it fails to converge in about 200 of the 252 rolling windows of the register. If kept, appendix D, as a warning | withdrawn |
| P14-02 | Inverse volatility measured against equal risk by L1 distance and weight correlation, and the remark that `inverse.volatility.weight()` is exported and rarely used | 157–178 | 128 | The pilot compares the ranges of the risk shares | replaced |
| P14-03 | Four of the five search attempts: `DEoptim` with 200,000 evaluations, `random`, `pso`, `GenSA`, and the reading that a tenfold budget changes nothing | 232–270 | 190 | Appendix D. `random`, `pso` and `GenSA` were measured again for the pilot; the numbers are in `pilot/14-risk-based-allocation.notes.md` | assigned |
| P14-04 | `tbl-14-comparison`: fixed point, inverse volatility and `DEoptim` side by side, and the paragraph that the one-line approximation is closer than the search | 272–297 | 164 | The pilot scores the three portfolios with the package's objective, which makes the same point | replaced |
| P14-05 | "What the machinery does do": a 15% cap on every risk share is said to be delivered, and a search is said to satisfy a cap by rejection. Chunk `max-prisk`; repeated in lines 481–483 and in a takeaway | 299–318 | 112 | Nowhere: the cap held because equal weights already met it, and a 10% cap is returned violated | withdrawn |
| P14-06 | `diversification()` in the concentration table, and the sentence that any portfolio can be audited in one line, including one from a solver that ignored its constraint | 320–325, 341–342 | 50 | The function is one minus `HHI()`. A sentence in the family step if the coverage of package functions matters | parked |
| P14-07 | The leverage argument of `@asness2012`: investors averse to leverage overpay for high-beta assets, and a levered equal-risk portfolio harvests the difference | 380–382 | 37 | The family step, after the concentration paragraph, with the mean excess return of each rule beside it | parked |
| P14-08 | Inverse volatility against the tangency portfolio out of sample: the Sharpe ratios of four register rows, a quarter of the turnover, "competitive, cheaper, and easier to explain", and the assertion on the order | 387–414 | 165 | The out-of-sample step compares the seven risk-based rules and leaves the tangency portfolio out. The comparison belongs to the backtest chapter or chapter 23 | assigned |
| P14-09 | The covariance as a regime variable: chunk `regime-spectrum`, the share of the first principal component and the number of independent directions outside the episodes and in the credit crisis, and the conclusion for a portfolio of sixteen equal risk shares | 416–459 | 281 | Chapter 7 measures it and chapter 19 uses it. The pilot keeps two sentences and exercise 1 | assigned |
| P14-10 | The class budget as a worked case (equities 40% of the risk, government 30%, credit 20%, commodity 10%). Written and run for the pilot, then cut for length; the code was not kept | not in the baseline | — | The solution of the pilot's exercise 1 | assigned |

### Single statements

| ID | Statement | Lines | Where it could go | Status |
|---|---|---|---|---|
| S14-01 | The log barrier of Spinu's program keeps every weight positive and any convex solver handles it; `@bai2016` give a least-squares formulation with the same property | 99–102 | Step 2 | parked |
| S14-02 | The trade in its own units: equal risk has several times the effective bets of minimum variance for a stated percentage more volatility; whether to take it depends on how far the covariance matrix can be trusted, and chapter 9 found the minimum-variance portfolio stable under resampling | 363–378 | The family step. The pilot gives both numbers in the table and does not state the trade | parked |
| S14-03 | A policy statement rarely fixes a capital share of credit; it limits the share of risk credit may consume, and only the second survives a change in volatility | 478–481 | Step 2, which now says this in half a sentence | parked |
| S14-04 | Hierarchical risk parity is defined when the covariance matrix is singular, the normal case at instrument level (`eq-07-rank`) | 495–497 | Step 4 | parked |
| S14-05 | The claim made for hierarchical risk parity: more stable out of sample, because a clustering is coarser than an inverse | 497–499 | Step 4, or the out-of-sample step, where the pilot measures its turnover as the highest of the seven | parked |
| S14-06 | Hierarchical risk parity is the one widely used technique of this area that `PortfolioAnalytics` does not implement | 504–506 | Step 4 or the package step | parked |
| S14-07 | The effective number of bets is a property of the covariance matrix and not of the portfolio | 418–421 | With P14-09 | assigned |
| S14-08 | From the box of chapter 15 that moved into step 4: the tree orders the series by currency, credit beside government of the same currency in four of five currencies (`15-hierarchical-allocation.qmd`, lines 370–376) | ch. 15 | Stays in chapter 15, whose hedging subsection needs it | assigned |

### Takeaways and exercises

| ID | Item | Lines | Where it could go | Status |
|---|---|---|---|---|
| T14-01 | Takeaway: of five solvers most hand back the start, and inverse volatility is closer than a search | 522–525 | With P14-03 and P14-04 | replaced |
| T14-02 | Takeaway: use the risk-budget objective for caps and budgets | 526–527 | With P14-05 | withdrawn |
| T14-03 | Takeaway: what risk parity buys in effective bets and costs in volatility | 528–533 | With S14-02 | parked |
| T14-04 | Takeaway: the effective number of bets falls by more than half going into the credit crisis | 534–535 | With P14-09 | assigned |
| E14-01 | Old exercise 3: repeat the search table with a `max_prisk` objective | 546–548 | The pilot's own table now does this | replaced |
| E14-02 | Old exercise 4: the inverse Herfindahl of the risk shares in place of the entropy measure | 549–551 | The family step | parked |

Old exercises 1 and 2 live on inside the pilot's exercises 1 and 2.
