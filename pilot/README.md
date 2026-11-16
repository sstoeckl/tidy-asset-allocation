# The pilot: two chapters in the step form

Two chapters rebuilt to test a different build of a chapter before anything in
the book is changed: `09-mean-variance.qmd` and `14-risk-based-allocation.qmd`.
The chapters in `chapters/` are untouched and stay the authority until the
pilot is decided. Nothing here is part of the book render.

```bash
# from the project root; lands beside the source as pilot/<slug>.html
quarto render pilot/09-mean-variance.qmd --execute-dir .
python tools/pilot-check.py pilot/09-mean-variance.html     # the form, measured
python tools/build-pilot.py                                 # the reading page
```

A pilot file renders standalone, so nothing of `_quarto.yml` reaches it;
`_pilot.yml` repeats what the chapters rely on, and `tools/pilot-refs.lua`
turns a reference to another chapter into "Chapter N", linked to the live
draft, with the draft's present chapter numbers.

## The order the pilot assumes

1–2 · 3, 4, 5, **9** · 25, 23 · 6, 7, 8 · 12, 13, 10, 11, **14** · 15–19 · 24, 21, 22, 20 · 26–28

- **Chapter 9** has chapters 1 to 5 behind it and nothing else. The backtest
  chapter follows it directly. It may not treat expected-return estimation,
  covariance estimation, estimation error, constraints or solvers as read.
- **Chapter 14** has the backtest protocol and its register, costs, the three
  input chapters, constraints, solvers, risk measures and higher moments
  behind it.

A later chapter is named only as navigation (where a topic is taken up), never
as something the reader knows.

## The unit is the step

A chapter is a sequence of steps. Each second-level section is one step and is
named for its object ("The tangency portfolio"), never for a role (theory,
implementation, application), a claim or a question. There are no third-level
headings.

Inside a step, in this order:

1. one paragraph on what the step does and why it follows the last one;
2. the idea, with its equation and its attribution;
3. one sentence that names what the code produces ("@fig-… plots …");
4. the code;
5. the output;
6. one to three paragraphs that read the output, interpretation first.

## The chapter (a method chapter)

1. **Opening**, 250 to 350 words. The question, with the seminal citation
   inside the first two sentences; whether the chapter is strategic or
   tactical; what the reader can do afterwards. No result and no roadmap
   paragraph. Then the packages, visibly, and the data: the first data chunk
   loads and does nothing else.
2. **The problem and the data in one picture.** The object the method acts
   on, measured on the sixteen series, before any method.
3. **The step sections.**
4. **What it buys.** The method's value on the modeled market, picture first,
   against the natural comparison. The chapter's claim is stated here, in so
   many words, for the first time.
5. **Out of sample**, for a chapter that constructs a rule and stands behind
   the backtest chapter: the rule's rows of the register with their standard
   errors, and one sentence on what they do and do not show.
6. **A limits paragraph** with the forward references, closing the last
   section.
7. **Key Takeaways**: four or five, one per step of the argument in the
   chapter's order, claims in words, at most one number each.
8. **Exercises**: three, each extending the chapter. None finishes a check
   the chapter left open.

Length, by `wc -w` on the source, code included: chapter 9 about 6,500 words
and no more than 7,000; chapter 14 about 4,500 and no more than 5,000.

## Paragraphs and sentences

- A paragraph does one job in 40 to 120 words and opens with its subject, not
  with a pointer back ("That last column…").
- A display equation opens or closes a paragraph and gets a one-line "where"
  clause for every new symbol.
- At most five numbers in a paragraph, all inline R. The interpretation comes
  before further numbers; a paragraph is not a second copy of its table.
- Every figure is announced in the text before its chunk and read after it.
  A caption says what is plotted, not what was found.
- No verdict sentences ("Nothing changed except the sample."), no "not X; it
  is Y" as the way to make a point, no sentence about how to take the next
  sentence ("says three things at once"), no rhetorical questions, no second
  person, no dashes used as parentheses.
- The house rules stand: first person plural, American spelling, *dominated*
  and *efficient* (never "beaten"), *lower volatility* (never "quiet"),
  functions in code font with `()`, the model calendar, and the downstream
  teaching simulation is never named.
- A worked example shows the formula with the sample numbers substituted in,
  in the running text; the code that checks it sits in a collapsed box.

## Callouts

Two kinds only.

- A **warning** at the line where the reader would write the call: the rule
  in two or three sentences, at most one short demonstration. The full
  demonstration belongs in the package notes (appendix D) and is listed in
  the chapter's notes file as moved.
- A collapsed **worked example or check** that nothing downstream depends on.
  No object defined in a collapsed box is used outside it, and no result of
  the chapter is stated only inside a callout.

## Code

- A hidden `setup` chunk sources `R/_common.R`; a visible chunk then lists
  the packages the chapter uses.
- Hidden assertion chunks (`*-facts`, `*-claims`) guard every statement about
  an order, a sign or a count, so that a sentence cannot drift from its
  number. `stopifnot()` wherever two objects must line up; index by name.
- One tidy data frame per figure.
- `PortfolioAnalytics` first, `tidypm` for what it cannot do.

## What each pilot file comes with

`<slug>.notes.md` beside it: the old sections mapped to the new ones, every
piece of the present chapter that is not in the pilot with the place it would
move to, what was added, and the choices that were made on the way.

## Where prose comes from

Since 16 November 2026 a chapter is not written in this form straight away.
Its question, claim and steps are fixed first, then one line per paragraph
(`story/README.md`), and prose follows the approved lines. The two pilot
chapters were written before that rule; their lines in `story/` were taken
from the finished text. What a rebuilt chapter leaves out goes on
`PARKED.md`.
