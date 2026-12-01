# Contributing

Thanks for helping. This site is for everyone sitting the 6COSC020W Applied AI in-class test, so every fix helps the whole class.

## The quick way: open an issue (no coding)

- **A question is wrong or unclear:** open the question on the site, show its answer, and click **Report a problem with this question**. A GitHub issue opens with the question number filled in. Say what is wrong and, if you can, which lecture slide or textbook page shows it.
- **Anything else** (a missing topic, a new question, a site bug, an idea): [open an issue](https://github.com/Lasal0425/applied-ai-exam-prep/issues/new/choose).

## Changing questions yourself (pull request)

All questions are plain text in [`content/`](content), one file per week plus `mock.txt` for the mock paper. You can edit them right in the GitHub web editor.

```
@Q mcq 4 fig=romania          type (tf or mcq), marks, optional figure, optional t=w2 (mock only)
Question text…
@A first option
@B second option
@C third option
@D fourth option
@ANS B                        the correct letter (or True / False for tf)
@EXP Explanation: the theory and how to get the answer.
@WRONG A | Why A is wrong.    one line for every wrong option
@WRONG C | Why C is wrong.
@WRONG D | Why D is wrong.
@LINK Title | https://…       optional "learn more" links
```

Rules that keep the bank reliable:

1. **Stick to the module.** Every question should come from the lecture slides, tutorials or the set textbook (Russell & Norvig). Say where in the explanation.
2. **Explain every wrong option.** The build fails if any wrong option has no `@WRONG` line.
3. **Mock questions must be new.** `mock.txt` must not repeat a weekly question; the build checks this.
4. **Show the working** for anything calculated (A*, minimax, Gini, convolutions…). If you add a calculated question, please also add a check to `scripts/verify.py`.
5. Don't worry about option order: options are shuffled with a fixed seed when the data is built.

### Build and check locally

```bash
npm install
npm run data   # rebuilds src/data/bank.json and re-checks every calculated answer
npm run dev    # http://localhost:3000
```

Commit both your `content/` change and the regenerated `src/data/bank.json`, then open a pull request. When it is merged into `main`, Vercel redeploys the site automatically.

If you can't run Python or Node, just open the pull request with the `content/` change and say so; a maintainer will rebuild the data.
