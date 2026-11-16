# Chapter 9 in the step form: notes

Pilot file: `pilot/09-mean-variance.qmd`. Position assumed: after chapters 1 to
5, directly before the backtest chapter. The chapter in `chapters/` is
untouched.

## 1. The old sections and where their material is now

| Present chapter | Pilot |
|---|---|
| Opening (question, strategic label, roadmap paragraph, full-sample warning, data) | Opening. The roadmap paragraph is gone, a paragraph on what the reader can do afterwards is new, the packages are visible. |
| The Mean-Variance Problem: `eq-09-moments`, the dominance paragraph, `eq-09-problem` | Step 1 (dominance, restated in one paragraph), step 2 (`eq-09-moments`), step 3 (`eq-09-problem`) |
| Two anchors with closed forms: `eq-09-gmv`, the two-asset callout, Tobin, `eq-09-tangency`, Merton, `eq-09-frontier` | Step 2 (two assets, now in the running text with a figure), step 3 (`eq-09-gmv`), step 4 (Tobin, `eq-09-tangency`, Merton, `eq-09-frontier`) |
| Why the closed forms are not what we compute | Step 3 (one paragraph on the quadratic program) and step 6 (the estimation-error literature) |
| Implementation: Looking at the inputs first | Step 1 (moments, dominance count, `fig-09-mu-sigma`) |
| Specifying and solving the problem | Step 3 |
| The tangency portfolio, `tbl-09-anchors`, the `US_credit` paragraph | Step 4 (tangency, frontier) and step 5 (`US_credit`) |
| Worked: the closed form against the solver | Step 3 keeps three lines that evaluate `eq-09-gmv`; the rest became exercise 2 |
| Three ways this fails without an error | One warning at the first solve (step 3), one at the tangency call (step 4) |
| The package's own frontier chart | not in the pilot |
| What the Frontier Actually Buys: The frontier is a set of answers | Step 4 (one data frame of points, `fig-09-frontier`) |
| Worked: the same five portfolios, four ways of asking | An assertion (`frontier-claims`: every utility optimum lies on the frontier) and one sentence |
| Reading the frontier through its weights; Worked: where each asset enters and leaves | Step 5 (`fig-09-ef-weights`, the printed `held` table) |
| The left end is stable and the right end is not | Step 6, with a figure in place of the table |
| Diversification effort and payoff; Five hundred universes, one constant | Step 7, with one table and one figure |
| What each constraint costs | not in the pilot |
| And it does not survive contact with the future | not in the pilot; step 8 hands over to the backtest chapter |
| 6 takeaways, 5 exercises | 5 takeaways, 3 exercises |

The eight steps: (1) The Sixteen Series in the Mean-Volatility Plane, (2)
Portfolio Variance, and Two Assets by Hand, (3) The Minimum-Variance
Portfolio, (4) The Tangency Portfolio and the Frontier, (5) The Frontier
Through Its Weights, (6) Estimation Error at the Two Ends of the Frontier, (7)
The Source of the Volatility Reduction, (8) The Limits of a Full-Sample
Frontier.

## 2. What is not in the pilot, and where it would go

| Piece of the present chapter | Destination |
|---|---|
| The constraint ladder: `constraint-ladder`, `tbl-09-ladder`, `fig-09-ladder`, two paragraphs | Chapter 12, as its opening picture (it has a `fig-12-ladder` of its own) |
| The out-of-sample subsection: `tbl-09-oos`, the hidden `oos-ranking` block with its nine-cell assertions, three paragraphs | The backtest chapter, as its first reading. The assertions (minimum variance first in all nine cells, the tangency portfolio keeps the smallest share) should move with the text. |
| Callout "The solver most examples use is the wrong one" | Chapter 13, which measures it; the pilot's warning keeps one sentence |
| The `CVXR` solver whitelist (`cvxr-whitelist`, `silent-failure`) | Appendix D (package notes); appendix C already describes it in prose. The pilot keeps one demonstration line. |
| Callout "An exact budget constraint can be reported as infeasible" with the count of 30 failing windows of 312 | Appendix D, beside pull request #55, and the backtest chapter where it bites. The pilot's warning names the failure without the count, which is a CRAN-release measurement that cannot be recomputed on the pinned build. |
| The return-target trap (`target-trap`, four routes) | Appendix D, or chapter 12 where return targets sit among the constraints |
| `chart.EfficientFrontier()` and `chart.EF.Weights()` with their two defaults (`rf = 0`, `match.col = "ES"`) | Appendix D or the coverage ledger. **The pilot no longer calls these two functions**, which matters for the rule that the book uses most of the package. |
| `tbl-09-drag` and the paragraph on arithmetic against compounded means | Chapter 3, which owns the variance drag (`eq-03-drag`) |
| `tbl-09-anchors` | Replaced by the printed frame of plotted points and the Sharpe ratios in the text |
| Worked: the closed form against the solver (Merton's constants evaluated, the vertex identity, the Sharpe ratio that the long-only constraint costs) | Exercise 2 asks for the comparison; the proofs appendix could carry the numerical check of the identities |
| Worked: where each asset enters and leaves (the entry and exit table) | Dropped; the `held` table and step 5 say which series are held |
| `fig-09-two-frontiers` (the frontier of five equity classes on that of sixteen classes) | Exercise 3; `fig-09-universes` carries the argument |
| The single-month detail on `US_credit` (skewness without its worst month) and the two sentences on what chapters 10 and 11 do about it | Chapter 4 or chapter 10 |
| The paragraph on trading costs of the unstable end and on shrinkage | The limits paragraph names the chapters; the claim itself belongs to chapters 23 and 8 |
| Old exercises 2 (verify `eq-09-gmv`), 3 (block lengths), 4 (rolling windows with a relaxed budget), 5 (`US_credit` argument) | 2 is partly in the text now; 3 finished a check the chapter left open; 4 belongs to the backtest chapter; 5 to chapter 10 |

## 3. What is new

- `fig-09-two-asset`: the correlation sweep as curves in the mean-volatility
  plane, in place of a printed matrix. The two-asset arithmetic is in the
  running text, as formulas with the sample numbers in them; the collapsed box
  holds only the check against the matrix formula.
- Three lines that evaluate `eq-09-gmv` and show its short positions, between
  the formula and the quadratic program.
- The `maxSR` warning that the present chapter announces three times and never
  gives. Verified on the pinned build: with a mean and a `StdDev` objective
  and no `maxSR`, `optimize.portfolio()` returns exactly the quadratic-utility
  portfolio at `risk_aversion = 1` (turnover 0 between the two); with
  `maxSR = TRUE` it returns the tangency portfolio (turnover 0.0014 from the
  best point of a 200-point frontier).
- `fig-09-bootstrap` (histograms) in place of `tbl-09-bootstrap`.
- `tbl-09-universes` and `fig-09-universes`: 520 random subsets with the two
  named universes marked, in place of three printed vectors and
  `fig-09-two-frontiers`.
- A closing step that states what a full-sample frontier cannot show, hands
  the three rules to the backtest chapter, and names the chapters that vary
  what this one held fixed.
- The chapter's claim, stated in step 7 where its second half is read.

## 4. Labels other chapters point at

Still defined: `eq-09-moments`, `eq-09-problem`, `eq-09-gmv`, `eq-09-two-asset`,
`eq-09-tangency`, `eq-09-frontier`, `fig-09-mu-sigma`, `fig-09-frontier`,
`fig-09-ef-weights`.

No longer defined:

| Label | Inbound | Should point to |
|---|---|---|
| `tbl-09-oos` | 1 (chapter 6) | the register table of the backtest chapter |
| `tbl-09-drag` | 1 (chapter 24) | `eq-03-drag` in chapter 3 |
| `sec-09-mean-variance-theory` | 28 | by what is meant: the problem and its closed forms → `sec-09-mean-variance-minimum-variance` (chapters 3, 7, 8, 14, 15) or `-tangency` (chapters 2, 19, 24, 28); the notation and the excess basis (chapters 6, 10, 11, 17, 26) → `-two-assets` or the opening; "the frontier that chapter 9 derives" (chapter 3) → `-tangency`; the full-sample warning (chapters 3, 24) → `-limits` |
| `sec-09-mean-variance-implementation` | 32 | the specification and `solve_checked()` (chapters 1, 13, 15, 22, appendix C) → `-minimum-variance`; the tangency portfolio and how it is found (chapters 3, 6, 8, 10, 11, 15, 24) → `-tangency`; the two anchor portfolios (chapters 12, 16, 24) → `-minimum-variance` and `-tangency`; the inputs and the indexing rule (chapters 1, 2, 3, 22, appendix H) → `-plane` and `-minimum-variance` |
| `sec-09-mean-variance-application` | 24 | the block bootstrap (chapters 8, 11, 14, 18, 28) → `-stability`; `US_credit` and variance (chapters 10, 11) → `-weights`; the universe argument (chapter 22) → `-universe`; the frontier picture (chapters 27, 28) → `-tangency`; the out-of-sample result (chapter 23, the solutions of 3 and 21) → the backtest chapter |

Sentences elsewhere that the pilot makes wrong and that need a rewrite, not a
new target:

- Chapter 3 says chapter 9 draws the dominance picture on compounded total
  returns. The pilot draws it on the arithmetic excess basis, as chapter 3
  does.
- Chapters 6, 8, 15 and 24 say that chapter 9 finds the tangency portfolio by
  scanning the frontier and does not rely on `maxSR`. The pilot calls
  `maxSR = TRUE` and checks the result against the frontier.
- Chapter 2 says chapter 9 returns to the variance drag. It no longer does.
- Appendix C and chapters 13 and 22 cite chapter 9 for the `full_investment`
  degeneracy and the solver whitelist; those demonstrations would live in
  appendix D.
- Appendix D lists pull request #57 as biting in chapter 9's application.

## 5. Choices made, and doubts

1. **One return basis for every figure.** The present `fig-09-frontier`,
   `fig-09-ladder` and `fig-09-two-frontiers` plot the single series at their
   total-return means (`apply(R, 2, mean) * 12`) against a frontier computed
   from excess returns, so every gray point sits 2.2 percentage points (the
   mean bill rate) too high, and `EU_equity` floats above the end of the
   frontier it should be on. This is a defect of the present chapter, found
   while rebuilding the figure. The pilot uses arithmetic means of excess
   returns everywhere, and an assertion keeps every series on or below the
   frontier. The present `fig-09-mu-sigma` used compounded total returns; the
   dominance count is the same on both bases (12 of 16, the same four
   efficient series).
2. **The tangency portfolio is requested with `maxSR = TRUE`** and checked
   against the frontier, instead of being read off a 200-point frontier. It is
   one call, it is exact, other chapters already do it, and it cuts the
   bootstrap from a frontier per draw to one solve per draw (about 70 seconds
   for 200 draws). The bootstrap numbers move a little as a result: the
   tangency portfolio's mean turnover is 0.210 (present chapter 0.212), its
   95th percentile 0.549 (0.530), the largest move of the minimum-variance
   portfolio 0.153 (0.16).
3. **`solve_checked()` returns the weights by name**, not the
   `optimize.portfolio` object, and stops with a plain `stop()`. Every use in
   the chapter wants the weights; a later chapter that needs the object would
   have to change it back.
4. **Figure code is folded, computation code is shown.** Each figure chunk
   carries `code-fold: true`, so the page shows the figure and the reader
   opens the code. The alternative, `echo: false` as in the present chapter,
   hides how the figure is built from one data frame, which Sebastian asked to
   have shown.
5. **Quadratic-utility optima are labeled by γ** (2, 4, 10, 30), the parameter
   chapter 3 gives units to, with `risk_aversion = γ / 2`. The present chapter
   labels them by the package's λ.
6. **No table of the anchor portfolios and no native charts.** Both were cut
   for length. If the coverage of `PortfolioAnalytics` functions matters more
   than the word budget, `chart.EfficientFrontier()` is the one to bring back,
   as a one-line check of `fig-09-frontier` in a collapsed box.
7. **Step 4 is the longest step** (two equations, three code chunks, a
   warning, the main figure). It could be split into "The Tangency Portfolio"
   and "The Frontier in One Picture"; it was kept whole because the target
   outline has it whole.
8. **The warning at the first solve says that appendix D demonstrates each
   case.** That is true only once the demonstrations of section 2 have moved
   there.
9. **Label placement in two figures is by hand** (five series in
   `fig-09-mu-sigma` and four in `fig-09-frontier` whose labels would run into
   a neighbor), because `ggrepel` is not in the project library and nothing is
   installed for a pilot.
10. **Doubt.** The opening names no result, as the rules ask, so the reader
    learns only in step 6 that the two ends of the frontier differ in how well
    they are determined. The phrase "measure how firmly a sample determines
    it" in the opening is the only signpost.
11. **Doubt.** The closing step cites DeMiguel, Garlappi and Uppal and
    Jagannathan and Ma for what such a test finds in the literature. It does
    not read the register, but it does tell the reader what to expect of the
    next chapter.

## 6. Size and form

`wc -w pilot/09-mean-variance.qmd`: **6,337** (target 6,500, cap 7,000; the
present chapter has 10,239). `tools/run-chapter.R` runs all 31 chunks in about
two minutes; a standalone render takes three to four.

`python tools/pilot-check.py`, pilot against the present chapter as rendered
on 11 November:

| | Present chapter | Pilot |
|---|---|---|
| Words of running text | 4,038 | 3,167 |
| Paragraphs; median and longest, in words | 70; 48 and 189 | 59; 49 and 119 |
| Paragraphs over 120 words | 5 | 0 |
| Paragraphs with more than five numbers | 3 | 0 |
| Second-level sections before the takeaways | 3 | 8 |
| Third-level headings | 14 | 0 |
| Headings naming a role | 1 | 0 |
| Figures; not announced before; not read after | 7; 6; 3 | 6; 0; 0 |
| Tables; never referenced | 5; 2 | 1; 0 |
| Callouts; collapsed; words inside | 6; 4; 1,703 | 3; 1; 331 |
| Code blocks shown; lines | 32; 451 | 22; 250 |
| Takeaways; with more than one number | 6; 0 | 5; 0 |
| Exercises | 5 | 3 |
| Wordings the rules exclude | not counted here | 0 |

The checker lists four sentences of six words or fewer. Each opens a paragraph
and names its subject ("The inputs differ widely.", "We measure the effect by
resampling.", "Two sources are possible.", "We start with two universes.");
none closes an argument.

Twenty-one distinct citations, all already in the bibliography; no entry was
added. Solutions for the three exercises are not written.
