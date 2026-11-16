# Pilot notes: chapter 14, Risk-Based Allocation

The pilot is the grown version of the chapter: the family of risk-based rules
in one place, each tied back to the minimum-variance portfolio. It assumes the
order of `pilot/README.md`, in which the chapter stands behind backtesting
(25), rebalancing (23), the input chapters (6, 7, 8), constraints (12),
solvers (13), risk measures (10) and higher moments (11).

## 1. Old sections mapped to new ones

| Present chapter | Pilot |
|---|---|
| Opening (two paragraphs, citation in the third sentence, previews the package finding) | Opening: the question, Qian and Maillard et al. in the second sentence, strategic label, what the reader can do afterwards, visible packages, data. No result. |
| Theory · The decomposition that makes this precise | 1 Capital Shares and Risk Shares (plus a figure and the minimum-variance portfolio as second case) |
| Theory · Equal risk contribution | 2 Risk Budgets and the Equal-Risk Portfolio |
| Theory · The approximation that is nearly free | 2, last third (inverse volatility as the equal-correlation case) |
| Application · Budgets that are not equal | 2, first third (the general budget comes first, equal risk is its special case) |
| (not in the chapter) | 3 Minimum Correlation and Maximum Diversification |
| Application · Hierarchical risk parity (no code); chapter 15, box "hierarchical risk parity is a different hierarchy" (code) | 4 Hierarchical Risk Parity |
| (not in the chapter) | 5 The Assumptions Behind Each Rule |
| Implementation · The objective is right; The search does not find it; What the machinery does do | 6 Risk Budgets in PortfolioAnalytics, with one warning |
| Implementation · Auditing concentration; Application · The trade, in its own units | 7 The Seven Portfolios Side by Side |
| Application · the out-of-sample paragraph | 8 The Family Out of Sample |
| Application · The covariance is a regime variable | two sentences in the limits paragraph that closes section 8 |
| 8 takeaways, 4 exercises | 5 takeaways, 3 exercises |

## 2. Not in the pilot, and where it would go

- **The fixed-point iteration `erc()`** (weights rescaled by the inverse of
  their marginal risks). Replaced by coordinate descent on Spinu's program,
  see section 5 below. If it is kept anywhere, appendix D, as a warning.
- **The comparison of inverse volatility with equal risk by L1 distance and
  weight correlation**, and `tbl-14-comparison` (fixed point, inverse
  volatility, `DEoptim`). Dropped; the range of the risk shares carries the
  point.
- **Three of the five search attempts.** The pilot's table keeps `ROI`,
  `CVXR` and `DEoptim` with 20,000 evaluations. Measured for this pilot and
  meant for appendix D: `random` with 20,000 draws returns the starting
  weights (about 100 seconds), `GenSA` returns the starting weights (about 120
  seconds), `pso` returns another portfolio that is further from equal risk
  than the start (L1 distance 0.245 against 0.193). `DEoptim` with 200,000
  evaluations was not re-run.
- **"What the machinery does do"** (`max_prisk = 0.15` "delivers"). Not
  carried over, because it does not hold; see section 5.
- **`diversification()`**. It is one minus `HHI()`, so the table keeps
  `HHI()` only.
- **The leverage argument of Asness, Frazzini and Pedersen (2012)** and the
  mean excess return of each portfolio. Cut for length. It belongs in section
  7 after the concentration paragraph if the cap is raised.
- **The regime spectrum** (first principal component and effective directions
  outside the episodes and in the credit crisis). Chapter 7 already measures
  it and chapter 19 uses it; the pilot keeps two sentences and exercise 1.
- **The currency reading of the tree** (credit next to government of the same
  currency in four of five currencies). Left to chapter 15, whose hedging
  subsection needs it.
- **The class budget as a worked case** (40/30/20/10 by asset class). Written
  and run for the pilot, then moved into exercise 1 for length.
- **Old exercises.** Exercise 1 (equal risk from calm months applied to the
  credit crisis) survives inside new exercise 1; exercise 2 (inverse
  volatility with two near-identical series) is generalized in new exercise 2;
  exercise 3 (the search table with `max_prisk`) would now repeat the
  chapter's own table; exercise 4 (inverse Herfindahl as effective bets) is
  dropped. No solutions file exists for chapter 14 today, and none was written.

## 3. What is new

- **The roster.** Source: *Lost in Translation?* (bib key `salcher2026`),
  read in full text from Zotero. Its "diversification rules" are the global
  minimum-variance portfolio, the equal-volatility portfolio (inverse
  volatility), maximum diversification and minimum correlation. All four are
  in the pilot, together with equal risk contribution and hierarchical risk
  parity, which the paper does not run, and equal weighting. Left out of the
  paper's list: the tangency and quadratic-utility portfolios, the two-fund
  and three-fund rules, and the return-sorted long-short portfolios. They use
  expected returns and are not risk-based.
- **Two figures** (the chapter had none): capital share against risk share
  for equal weights and minimum variance, and the weights of the seven
  portfolios.
- **Risk share equals capital share at minimum variance.** This first-order
  condition frames the family: equal weights equalize weights, minimum
  variance equalizes marginal risks, equal risk equalizes their product.
- **`risk_budget()`** for any budget, by coordinate descent
  (`griveaubillion2013`, new entry, DOI checked).
- **Minimum correlation and maximum diversification from one quadratic
  program** (`min_quad()`), with `kremer2018` as a new entry. The DOI I first
  wrote from memory did not resolve; the entry now carries the DOI Crossref
  returns for that title, and `check-bib.py` passes on both new entries.
- **Hierarchical risk parity as a step with code**, moved from chapter 15.
- **`tbl-14-assumptions`**, the beliefs under which each rule is the tangency
  portfolio, with `eq-14-implied` and a collapsed check of four rows.
- **Four new register rows** (equal risk, hierarchical risk parity, minimum
  correlation, maximum diversification), computed in the chapter with
  `pm_backtest()` under the register's protocol. The run reproduces the
  register's Sharpe ratios for equal weighting, inverse volatility and
  minimum variance exactly, and the chunk asserts it.

## 4. Labels and section ids

Kept: `eq-14-euler`, `eq-14-budget`, `eq-14-erc`, `eq-14-spinu`,
`eq-14-inverse-vol`, `tbl-14-searches`, `tbl-14-concentration`. New:
`eq-14-div-ratio`, `eq-14-implied`, `tbl-14-assumptions`, `tbl-14-oos`,
`fig-14-shares`, `fig-14-weights`. Gone: `tbl-14-comparison`, which nothing
referenced. Equation and table labels of chapter 14 are referenced only from
inside the chapter.

The three section ids `…-theory`, `…-implementation` and `…-application` no
longer exist. Inbound references and where each should point:

| From | Says | New target |
|---|---|---|
| ch. 8, line 126 | chapter 14 treats inverse volatility as a rule in its own right | `sec-14-risk-based-allocation-budgets` |
| ch. 10, line 271 | the contribution of each position is what chapter 14 budgets | `…-shares` |
| ch. 12, line 666 | `HHI()` and `diversification()` are used in chapter 14 | `…-family`; drop `diversification()` from the sentence |
| ch. 13, line 352 | the same | `…-family` |
| ch. 13, line 419 | "risk budgeting has no convex formulation in this package, so every number in that chapter comes from a search" | `…-package`; the sentence is wrong against the pilot, where every number comes from coordinate descent or a quadratic program |
| ch. 13, line 468 | risk budgeting "as the package poses it" | `…-package` |
| appendix C (92), line 249 | "every result in chapter 14 … comes from a search" | `…-package`; rewrite as above |
| appendix D (93), line 131 | issue #43, parallelisation in rolling optimization | nothing in the pilot or in the present chapter covers it; point to chapter 25 |
| ch. 15, line 323 | hierarchical risk parity "was raised" in chapter 14 | moves with the box |
| ch. 19, line 24 | "in chapter 14 the effective number of bets fell in the same months" | the measurement is no longer in chapter 14; point to chapter 7 |
| ch. 23, line 282 | inverse volatility is "the risk-based portfolio of" chapter 14 | `…-oos` |

In the pilot's order chapters 8, 10, 12, 13 and 23 stand before chapter 14, so
their references become forward navigation.

**Chapter 15** would lose the box "hierarchical risk parity is a different
hierarchy" (chunks `hrp` and `hrp-summary`, about 500 words). It still uses
`w_hrp` in its in-sample table and in one takeaway, so it needs `hrp()` from
somewhere. Chapters do not share objects, which argues for moving `hrp()`,
`risk_budget()` and `min_quad()` into `tidypm`. Chapter 15 keeps the reading
of the tree by currency.

**The register.** The four new rows exist only inside the chapter. If the
register is to grow by a row per chapter, `R/oos-sweep.R` or
`pm_book_strategies()` has to learn the four rules, and chapter 25's
assertions on the ranks of five rules have to follow.

## 5. Choices, findings and doubts

**Findings that change the present chapter, whatever is decided about the form.**

1. *The fixed point fails out of sample.* The present chapter's `erc()`
   converges on the full sample. On the 252 rolling 60-month windows of the
   register it fails to converge in 198 and returns negative weights in 171;
   a backtest built on it showed 55% volatility. Coordinate descent solves
   every window (smallest weight 1.7%, risk shares equal to 3e-14).
2. *`max_prisk` does not deliver.* With the 15% cap of the present chapter
   `DEoptim` returns equal weights, whose largest risk share is 11.7%, so the
   cap holds because the starting point already met it. With a 10% cap, which
   binds on the start, the search returns the same equal weights in
   violation, under an exact and under a relaxed budget constraint (0.99 to
   1.01); an 8% cap under the relaxed budget gives the same. `ROI` returns
   the minimum-variance portfolio for the capped objective as well.
3. *The convex solvers answer a different question without a message.* Given
   a `risk_budget` objective, `ROI` and `CVXR` return the minimum-variance
   portfolio (82% in one series). The trap table of `CLAUDE.md` says "risk
   budgeting has no convex solver at all"; the behavior is quieter than that
   and may deserve an upstream issue.

**Choices.**

- *Length.* The outline's 4,500 words were not reachable with seven rules,
  two figures, guarded prose and an out-of-sample run; about 1,800 of the
  words are code. The first complete draft had 6,289 words. What was cut to
  get under 5,000 is listed in section 2.
- *`quadprog` called directly.* `PortfolioAnalytics` has no objective for
  minimum correlation or the diversification ratio, and in rolling windows
  its exact budget constraint on the quadratic path is the encoding that
  `tidypm` has to relax. `min_quad()` is asserted equal to the package's
  minimum-variance solution on the full sample.
- *One search in the table.* `DEoptim` stands for the searches; the others
  are recorded above. The warning says so.
- *The out-of-sample table reports standard errors and turnover, and asserts
  that every 95% interval overlaps every other.* No ranking is stated.
- *Figure code is folded*, with the data frame inside the fold.

**Doubts.**

- The effective number of bets is attributed to Meucci (2009), whose measure
  is defined on uncorrelated principal portfolios; the text says it is
  computed here from the risk shares.
- Kremer, Talmaciu and Paterlini (2018) was not read. The attribution of
  minimum correlation follows *Lost in Translation?*, which also credits
  maximum diversification to Clarke, de Silva and Thorley (2013) where the
  pilot credits Choueifaty and Coignard (2008).
- The table of assumptions states sufficient conditions. Four rows are checked
  in the collapsed box; the rows for maximum diversification and equal weight
  were checked while writing (tangency weights for expected returns
  proportional to volatility equal the maximum-diversification weights, also
  under the long-only constraint) and are not in the page.
- "Volatility falls as the weight of `US_government` rises, with minimum
  correlation as the exception" is asserted and true on this sample; it is a
  description, not a law.
- A reference to an equation of another chapter renders as "Chapter N" in the
  pilot ("the standard error of Chapter 25").
- `HHI()` is the only package helper left from the concentration audit.

**For the shared pilot files.** None needs a change for this chapter. One
observation: every R start in this session printed renv's "dependency
discovery took 30 seconds". If the new `pilot/` folder is the cause, adding it
to `.renvignore` would stop it; I did not touch renv.

## 6. Numbers

- `wc -w pilot/14-risk-based-allocation.qmd`: 4,982 (cap 5,000; target 4,500).
  Code is about 1,800 of these words, running text 2,580.
- `tools/pilot-check.py` on the rendered page: 8 sections before the
  takeaways, 53 paragraphs with a median of 46 words and a longest of 95;
  no paragraph over 120 words or with more than five numbers; both figures
  announced before and read after; all four tables referenced; no third-level
  heading, no role heading, no excluded wording, no sentence of six words or
  fewer; 2 callouts (one warning, one collapsed check); 5 takeaways, none
  with more than one number; 3 exercises.
- 17 distinct citations, two of them new bibliography entries.
- The present chapter, same checker on the rendered book page: 3 sections,
  36 paragraphs, 11 third-level headings, no figure, 3 short verdict
  sentences, 3 antithesis constructions, 8 takeaways, 4 exercises; 3,211
  words in the source.
- Render: about two minutes (`DEoptim` twice, one backtest of seven rules).
