# The book

Stage 1. **Proposed, not approved.** The order is stage one of the three
assessments, the order the pilot assumed. Chapter numbers are those of the
present draft.

## The claim

What an allocation rule is worth is what it delivers on months it has not
seen, after costs. On one modeled market and under one test, that depends
more on the inputs, the constraints and the eligible universe than on the
optimizer.

## The story in nine lines

1. Every computation runs on four objects and on one modeled market that any reader can reproduce.
2. The investor trades mean against variance in stated units, and of the moments this market offers only volatility can be estimated with confidence.
3. Mean-variance optimization gives the textbook answer. On a full sample its minimum-variance end is well determined, its tangency end is not, and the level of the first is set by the universe.
4. A rule has to be tested on months it has not seen and charged for its trades. One protocol does this for every rule of the book, and its record is the register.
5. The distance between what a rule promises and what it delivers comes from its inputs. A mean cannot be pinned down by any history, a covariance matrix can, and the error has a price.
6. The mandate and the machinery decide what is held: constraints correct the estimator, convexity decides whether a solver's answer is the answer, and other risk measures and moments change little on sixteen classes. The rules that leave out the mean form one family around minimum variance.
7. Structure and conditioning information come next: a hierarchy has a measurable cost, few forecasts survive real time, a view enters blended with a prior, a policy can replace the moments, and regimes help mostly with hindsight.
8. Inside a sleeve everything is measured against a benchmark: selection reaches the total scaled by its budget, a bond portfolio is a set of exposures, and a sustainability rule is a constraint with a price.
9. The last part is the research frontier: the cost of a forecast error in the optimizer's own metric, forecasts trained on that cost, and robustness as shrinkage toward minimum variance.

## The order, with the reason for every position

| Pos. | Chapter today | Its question | Why here |
|---|---|---|---|
| | **The investor and the market** | | |
| 1 | 1 Setting up | What must be installed, and in what shape must a return series arrive | Needs nothing. Fixes the two data shapes and the guarded crossing that every later chunk uses |
| 2 | 2 Notation and data | What do the symbols mean and where do the numbers come from | Fixes the four objects, the excess basis and the modeled market. Every later number starts here |
| 3 | 3 Return, risk and the investor | What does an investor want, and in which units | Gives the objective, the risk aversion and the dominance vocabulary that the first portfolio problem uses |
| 4 | 4 Descriptive analysis | Which regularities hold on this market, and which numbers can be estimated at all | Shows that means are imprecise and volatility is not, before any chapter optimizes on them |
| 5 | 5 Factor models | What do the sixteen series have in common | Supplies the equity factor that explains concentrated portfolios, and the betas of the sleeve chapters |
| | **Portfolio choice, in and out of sample** | | |
| 6 | 9 Mean-variance optimization | How should wealth be divided among assets | The first portfolio problem, as soon as its inputs are described. Needs sample moments only. Hands three rules to the test |
| 7 | 25 Backtesting | How is a rule tested on months it has not seen | Directly after the first rules exist. Builds the register on the three rules of chapter 9; every later chapter adds its row |
| 8 | 23 Rebalancing and costs | What is free monthly rebalancing worth, and to which rule | Completes the protocol with costs, before any chapter compares rules by what they deliver |
| | **The inputs** | | |
| 9 | 6 Expected returns | How precisely can a mean be known | The reader has just seen the mean-based rule deliver least of its promise and now has a reason to ask |
| 10 | 7 The covariance matrix | What replaces a sample covariance matrix that cannot be inverted | The second input, the one minimum variance rests on |
| 11 | 8 Estimation error | How much is a better input worth, in Sharpe ratio | Prices the errors of chapters 6 and 7 and closes the block |
| | **Constraints, solvers and risk** | | |
| 12 | 12 Constraints | How does a policy statement become something a solver can read | With estimated inputs in hand, a binding constraint can be read as a correction of the estimator. Takes the constraint ladder from chapter 9 |
| 13 | 13 Solvers | Which routine returns the answer, and which honors its constraints | Needs the constraint types of chapter 12. Takes the failure demonstrations from chapter 9 |
| 14 | 10 Risk measures | What changes when variance is replaced by a tail measure | Needs the linear program and the solver classes of chapter 13 |
| 15 | 11 Higher moments | What is lost by describing a class with two moments | Extends chapter 10 from a tail measure to moments and needs the searches of chapter 13 |
| 16 | 14 Risk-based allocation | How is a portfolio built from estimates of risk alone | Needs the register, the price of estimation error and the solver classes. Closes the block with the family around minimum variance |
| | **Structure and conditioning information** | | |
| 17 | 15 Hierarchical allocation | How is an allocation organized in layers, and what does that cost | Follows the estimated hierarchy of chapter 14 with one the investor specifies |
| 18 | 16 Signals and forecasts | Can a class return be forecast in real time | The first tactical chapter. Needs the historical mean of chapter 6 as its benchmark and the test of chapter 25 |
| 19 | 17 Expressing views | How does an opinion become a weight | Needs the equilibrium prior of chapter 6 and the forecasts of chapter 16 |
| 20 | 18 Parametric policies | Can the weight be written directly as a function of characteristics | Replaces the moments whose error chapter 8 priced |
| 21 | 19 Regimes | What if the right portfolio depends on the state | Takes up the changing covariance matrix that chapters 7 and 14 leave open |
| | **Inside the sleeves** | | |
| 22 | 24 Benchmarks and active risk | Did the portfolio beat its benchmark, and was that skill | The vocabulary of a mandate, before the three chapters that work inside one |
| 23 | 21 The equity sleeve | Which stocks fill a sleeve whose budget is fixed from above | Needs active risk and the hierarchy of chapter 15 |
| 24 | 22 The fixed-income sleeve | What changes when the asset has a duration | Needs the exposure constraint of chapter 12 and active risk |
| 25 | 20 Sustainability | What does an exclusion or a rating floor cost | A constraint on a sleeve, priced in tracking error, so it follows both |
| | **Advanced topics** | | |
| 26 | 26 The cost of forecast error | In which units should a forecast error be priced | Returns to chapter 8 with the optimizer's own metric |
| 27 | 27 Decision-aware forecasting | Should a forecaster be trained on squared error | Needs the cost of chapter 26 |
| 28 | 28 Robustness | What if the doubt is about the model | Ends on shrinkage toward minimum variance, the portfolio of chapter 9 |

## Open at this level

1. **The order.** As above, or the learner's order of the first assessment, which also splits chapter 3 in two, puts views before signals and moves the hierarchy into the sleeve part.
2. **Backtesting and costs.** One chapter or two.
3. **The names of the blocks.** Those in the table are proposals; the present part names follow granularity.
4. **Where the register grows.** Built in the backtest chapter on the three rules of chapter 9 and extended by one row per later chapter, as the pilot of chapter 14 does.
5. **Chapter 14.** The whole family with hierarchical risk parity, as in the pilot, or session size.
