# Notes on the pilot

## What this is

Two chapters of the draft, rebuilt in the step form that the third assessment proposed, each beside its present version. Chapter 9 is the long central chapter. Chapter 14 is a short one, grown here to the family of risk-based rules that the first reader asked for. Nothing in the book was changed: the chapters in `chapters/` are as they were, and no page of the site was rendered again.

The pilot tests three things at once, and they can be judged separately.

1. **The build.** A chapter is a sequence of steps. Each step is named for its object and runs as idea, code, output, reading. The headings Theory, Implementation and Application are gone, and so is every third-level heading.
2. **The length.** Chapter 9 has 6,369 words against 10,239 today. Chapter 14 has 5,008 against 3,211 and holds seven rules where the present chapter computes two.
3. **The language.** Every sentence was written again in the register of the two reference books: a paragraph opens with its subject, states one thing and gives the reason. The computations and the citations were kept.

Both chapters assume the order of stage one. Chapter 9 stands directly behind chapters 3 to 5 and in front of the backtest chapter. Chapter 14 stands behind backtesting, costs, the three input chapters, constraints, solvers and the two risk chapters. References to other chapters show the draft's present chapter numbers.

## How to read it

Read a pilot chapter below, then the present chapter, which is linked under each title. Chapter 14 is the shorter comparison and a good place to start. The tables in these notes give the same comparison in numbers: the two section sequences side by side, and the form as the checker measures it on both rendered pages.

Comment by selecting a passage. Three judgments are needed:

- whether steps read better than three acts;
- whether chapter 9, at six tenths of its length, still carries what the central chapter has to carry;
- whether this is the language the book should have.

## The form in brief

The full rules are in `pilot/README.md`. In short:

- Sections are steps, named for their object. No role headings, no third level.
- Inside a step: one paragraph on what it does and why it follows, the idea with its equation and attribution, one sentence naming what the code produces, the code, the output, one to three paragraphs that read it.
- A paragraph does one job in 40 to 120 words and carries at most five numbers. Every figure is announced before it appears and read after.
- The opening gives the question, the seminal citation and what the reader can do afterwards. It gives no result.
- The chapter's claim is stated once, where its evidence is read.
- Two kinds of callout: a warning at the line where the call is written, and a collapsed check that nothing later depends on.
- Five takeaways with at most one number each, three exercises that extend the chapter.
- Hidden assertions still guard every statement about an order, a sign or a count.

## Chapter 9, today and in the pilot

<!-- sections:09 -->

<!-- measure:09 -->

### Not in the pilot, and where it would go

| Piece of the present chapter | Destination |
|---|---|
| The constraint ladder with its table and figure | Chapter 12, as its opening picture |
| The out-of-sample subsection with its table and assertions | The backtest chapter, as its first reading |
| The three full demonstrations of silent failures (solver whitelist, exact budget, return target) | Appendix D and chapter 13; the pilot keeps one warning at the first solve and one demonstration line |
| The package's own charts, `chart.EfficientFrontier()` and `chart.EF.Weights()` | Appendix D or the coverage ledger; the pilot no longer calls them |
| The table of arithmetic against compounded means | Chapter 3, which owns the variance drag |
| The table of the two anchor portfolios | Replaced by the frame of plotted points and the Sharpe ratios in the text |
| The box "closed form against the solver" | Exercise 2; the numerical check of the identities could sit in the proofs appendix |
| The box "where each asset enters and leaves" | Dropped; the weights step says which series are held |
| The figure of two frontiers | Exercise 3; the figure of the sub-universes carries the argument |
| Two of the five exercises | The backtest chapter and chapter 10 |

### New in the pilot

- The correlation sweep of the two-asset case is a figure. The arithmetic stands in the running text as formulas with the sample numbers in them; the collapsed box holds only the check against the matrix formula.
- Three lines evaluate the closed form of the minimum-variance portfolio and show its short positions, between the formula and the quadratic program.
- The `maxSR` warning is written. The present chapter announces it three times and never gives it. Checked on the pinned build: without `maxSR = TRUE` the call returns the quadratic-utility portfolio at a risk aversion of one.
- The bootstrap is a figure, and the sub-universes are one table and one figure.
- A closing step says what a full-sample frontier cannot show, hands the three rules to the backtest chapter and names the chapters that vary what this one held fixed.
- The chapter's claim is stated in so many words, in the step where its second half is read.

### Choices made on the way

1. **The chapter ends with a hand-off and reads no register.** In the assumed order the register is built in the next chapter, on the three rules of this one.
2. **One return basis in every figure**, arithmetic means of excess returns. See "Found on the way".
3. **The tangency portfolio is requested with `maxSR = TRUE`** and checked against the frontier, in place of a scan of 200 frontier points. The bootstrap numbers move in the second decimal.
4. **Figure code is folded, not hidden**, so that the one data frame behind each figure can be opened.
5. **Quadratic-utility optima are labeled by γ**, the parameter chapter 3 gives units to.
6. **`solve_checked()` returns named weights**, not the optimization object.
7. **Step 4 is the longest step**, with two equations, the warning and the main figure. It could be cut in two.

### What other chapters would need

The three section ids of the present chapter are referenced 84 times from other chapters, and two table labels once each. The notes file `pilot/09-mean-variance.notes.md` lists each group with its new target. Some sentences elsewhere become wrong and need a rewrite: chapters 6, 8, 15 and 24 say that chapter 9 scans the frontier for the tangency portfolio, chapter 3 says it draws dominance on compounded total returns, and chapter 2 says it returns to the variance drag.

## Chapter 14, today and in the pilot

<!-- sections:14 -->

<!-- measure:14 -->

### The roster and its source

*Lost in Translation?* was read in full from the reference library. Its diversification rules are the global minimum-variance portfolio, inverse volatility, maximum diversification and minimum correlation. All four are in the pilot, together with equal risk contribution and hierarchical risk parity, which the paper does not run, and equal weighting. The paper's other strategies use expected returns and are not risk-based.

A table states, for each of the seven rules, the belief about expected returns and the restriction on the covariance matrix under which the rule is the tangency portfolio. That table is the arc back to minimum variance: four rules are the minimum-variance portfolio for a restricted covariance matrix, three are the maximum-diversification portfolio for a restricted correlation matrix.

### Not in the pilot, and where it would go

| Piece of the present chapter | Destination |
|---|---|
| The fixed-point iteration for equal risk | Replaced by coordinate descent; see "Found on the way" |
| Three of the five search attempts | Appendix D; measured again for the pilot and recorded in the notes file |
| "What the machinery does do", the 15 percent cap | Not carried over, because it does not hold; see "Found on the way" |
| The regime spectrum of the covariance matrix | Two sentences in the limits paragraph; chapter 7 measures it and chapter 19 uses it |
| The leverage argument for risk parity | Cut for length |
| The class budget as a worked case | Exercise 1 |
| The currency reading of the estimated tree | Stays in chapter 15, whose hedging subsection needs it |

### New in the pilot

- Two figures, where the chapter had none: capital share against risk share, and the weights of the seven portfolios.
- A frame for the family: equal weighting equalizes weights, minimum variance equalizes marginal risks, equal risk equalizes their product.
- A solver for any risk budget, and one quadratic program that gives both minimum correlation and maximum diversification.
- Hierarchical risk parity as a step with code, moved in from the box in chapter 15.
- Four new rows of the out-of-sample register, computed in the chapter under the register's protocol. The run reproduces the three existing rows exactly, and the chunk asserts it. Every row has its standard error, every interval overlaps every other, and the text states no ranking.

### Choices made on the way

1. **Seven rules did not fit into 4,500 words.** The first complete draft had 6,289. The pilot stands at the cap of 5,000, of which about 1,800 are code.
2. **`quadprog` is called directly** for minimum correlation and maximum diversification, because `PortfolioAnalytics` has no objective for either. The helper is asserted equal to the package's minimum-variance solution.
3. **Hierarchical risk parity is in.** Chapter 15 would lose its box of about 500 words but still needs the function for its own table, which argues for moving the three helpers into `tidypm`.
4. **One search stands for the searches** in the package table.

### What other chapters would need

Eleven references point at the three old sections; the notes file `pilot/14-risk-based-allocation.notes.md` lists each with its new target. Two sentences become wrong: chapter 13 and appendix C say that every number in chapter 14 comes from a search. If the register is to grow by a row per chapter, the register script and the rank assertions of the backtest chapter have to learn the four new rules.

## Found on the way

Four defects of the present chapters came out while the code was rebuilt. They hold whatever is decided about the form, and none is fixed in `chapters/` yet.

1. **Chapter 9, the frontier figures mix two return bases.** The single series are plotted at their total-return means against a frontier computed from excess returns, so every gray point sits 2.2 percentage points too high and the series with the highest mean floats above the end of the frontier it should lie on. Confirmed in the source.
2. **Chapter 14, the equal-risk iteration fails out of sample.** It converges on the full sample and fails to converge in about 200 of the 252 rolling windows of the register, with negative weights in most of them. Confirmed by a separate run. The present chapter never runs it out of sample, so nothing printed there is wrong; a reader who takes the function into a backtest gets portfolios with negative weights and no message.
3. **Chapter 14, the risk cap does not "deliver".** With the 15 percent cap of the present chapter the search returns equal weights, whose largest risk share is 11.7 percent, so the cap holds because the starting point already met it. A 10 percent cap is returned violated.
4. **Chapter 14, the convex solvers answer a different question without a message.** Given a risk-budget objective, `ROI` and `CVXR` return the minimum-variance portfolio. Confirmed by a separate run: the two weight vectors are identical. The book's trap table says only that risk budgeting has no convex solver.

## What the pilot leaves open

- No solutions are written for the six exercises.
- The warnings point to demonstrations in appendix D that have not been moved there.
- The other chapters still point at the old sections, and the slides and code downloads follow the present chapters.
- The four new register rows exist only inside pilot chapter 14.
- Two attributions in chapter 14 rest on secondary reading: minimum correlation follows the attribution in *Lost in Translation?*, and the effective number of bets is computed from risk shares, where Meucci defines it on uncorrelated portfolios.
- The pilot covers the method chapter only. The measurement chapter and the derivation chapter, the other two templates of the third assessment, are untested.
- The checker counts. It does not judge the voice.

## What to decide

1. **Steps or three acts.** This is question 4 of the synthesis. If steps: the fixed headings go from the chapter contract, and the method chapters are rebuilt in the new order.
2. **The length.** Chapter 9 at about 6,400 words gives up the native charts, the drag table, the ladder and its own out-of-sample reading. Chapter 14 with the whole family needs 5,000, not 4,500.
3. **The scope of chapter 14.** The family with hierarchical risk parity, as here, or a chapter of session size with one comparison table and hierarchical risk parity left in chapter 15.
4. **The end of chapter 9.** A hand-off to the backtest chapter, as here, which fixes that the register is built there and grows by rows as the rules arrive. This settles questions 2 and 3 of the synthesis.
5. **The next pilot.** The backtest chapter is the natural one: it follows chapter 9 in the new order, it is a measurement chapter and so tests the second template, and it is where chapters 23 and 25 would be joined.
