# Applied AI exam prep

Practice site for the University of Westminster **6COSC020W Applied AI** in-class test.

- **346 weekly questions** (Weeks 1–11), each with the answer, the theory behind it, why every wrong option is wrong, and links to videos and reading.
- **A 40-question, 100-mark mock paper** with a 90-minute timer, flag-for-review, automatic marking and a per-week breakdown. None of its questions repeat the weekly sets.
- Diagram questions (game trees, the Romania map, search trees, convolution grids, perceptrons) are drawn as SVG.
- Left-hand menu for every week, a clickable question grid on every page, keyboard shortcuts (A–D or T/F to answer, ← → to move).
- **No backend and no database.** The site is a static export; each student's progress is saved in their own browser (localStorage).

Not official university material.

**Live site:** <https://applied-ai-exam-prep.vercel.app>

**Spotted a mistake or want to add something?** Use *Report a problem with this question* on the site, [open an issue](https://github.com/Lasal0425/applied-ai-exam-prep/issues/new/choose), or send a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Deploy to Vercel

1. Go to <https://vercel.com/new> and import this GitHub repository.
2. Leave every setting on its default (Vercel detects Next.js) and press **Deploy**.

That's it: there are no environment variables. The build runs `next build`, which writes a static site to `out/`.

## Run locally

```bash
npm install
npm run dev        # http://localhost:3000
```

## Editing questions

Questions live in plain text in `content/` (one file per week, `mock.txt` for the mock paper). After editing:

```bash
npm run data       # regenerates src/data/bank.json and re-checks every calculated answer
```

Commit the updated `src/data/bank.json`; Vercel does not run Python.

### Question format

```
@Q mcq 4 fig=romania          # type (tf|mcq), marks, optional figure, optional t=w2 topic (mock only)
Question text…
@A option   @B option   @C option   @D option
@ANS B
@EXP Explanation (theory).
@WRONG A | Why A is wrong.
@LINK Title | https://…
```

Options are shuffled with a fixed seed so correct answers are spread evenly over A–D.

### Checks

- `scripts/export.py` refuses to build if an answer key is missing, an option has no "why it's wrong" note, a figure is missing, or a mock question repeats a weekly question.
- `scripts/verify.py` independently recomputes every calculated answer (A*, greedy and UCS on the Romania map, BFS/DFS/IDS orders, minimax and alpha–beta pruning, expectiminimax, truth-table entailments, regression, Gini, k-means, precision/recall, perceptrons, parameter counts, convolutions, pooling, Q-learning) and confirms the keyed option matches.

## Project layout

```
content/          question source files
scripts/          export + verification (Python 3, no dependencies)
src/data/         generated bank.json
src/app/          Next.js pages (home, /week/[id], /mock)
src/components/   sidebar shell, question card, practice view, mock exam, question grid
```
