# The story files

The book is rebuilt from the top down, and no prose is written before the
lines above it are approved. Set by Sebastian on 16 November 2026, after the
pilot of the step form: the chapters had been written as prose straight away,
and the reverse outline then found 71 sections with no stated reason for
their place. A correction costs one line here and a chapter in prose.

## Five stages

| Stage | What is fixed | File | Approved by |
|---|---|---|---|
| 1 Book | The claim of the book, its story in a few lines, the order of the chapters with a reason for every position | `BOOK.md` | Sebastian |
| 2 Chapter | One question, one claim, what the chapter needs and hands on, and the steps that lead to the claim | head of `NN-slug.md` | Sebastian |
| 3 Paragraph | One line per paragraph: what it says and why it stands there. Read alone, the lines must already give the argument | body of `NN-slug.md` | Sebastian |
| 4 Prose | Each paragraph written against its line, in the step form of `pilot/README.md` | the chapter | read by a second agent against the lines |
| 5 Cut and check | A pass that only deletes, then the measured rules (`tools/pilot-check.py`) | the chapter | Sebastian reads the result |

Stages 1 to 3 stop for approval. Stage 4 starts for a chapter only when its
paragraph lines are approved. Whoever writes a chapter does not check it.

## A chapter file

The head gives question, claim, needs and hands on. Then the steps, one line
each. Then, per step, the paragraphs in order. Every line starts with its
kind:

- *question*, *frame*, *abilities*: the three paragraphs of a chapter's opening
- *opens*: what the step does and why it follows the last one
- *idea*: the concept, with its equation and its source
- *method*: how it is computed here
- *code*, *figure*, *table*: the object, by its label, and what it produces
- *worked*: a formula with the sample numbers in it
- *reads*: what the output shows; one statement per line
- *warning*, *check*: the two kinds of callout
- *claim*: the chapter's claim, stated once
- *limit*, *hands on*: what the chapter does not show, and who takes it up

A line is a statement, not a topic. "The frontier" is a topic. "The frontier
ends in a single asset, because the highest return under a budget and a sign
constraint is that of one series" is a line.

Under a step, **Parked** lists entries of `PARKED.md` that could return there.
Core substance comes first. A parked entry returns by becoming a line, and
only then prose.

## Changing a file

Edit the line, or comment on it on the page. A line that changes after its
prose exists marks that paragraph for rewriting; nothing else moves.

```bash
python tools/build-story.py     # story/index.html, the page published for comments
```
