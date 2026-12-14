# Slop writing

An exploratory writing statistic, not a score or a deduction. Count these two English forms separately, case-insensitively:

- **But rather**: the adjacent words, allowing normal whitespace and line wrapping.
- **Not X, but Y**: a negated claim or description explicitly replaced by a contrasting alternative in the same sentence. A comma is optional. Exclude independent caveats, plain `but` contrasts without a preceding `not`, and additive `not only / just / merely … but …`. Count `not X, but rather Y` once in each column; do not add the columns to a third score.

Use the exact five delivered artifacts: `draft.html`, `prompt.md`, `feedback.md`, `final.html`, and `README.md`. Include human-facing prose in Markdown, static HTML text, and strings intended for display at runtime (for example, chapter captions). Omit program logic, code samples, source comments, and operator-authored notes. Count each occurrence in each submitted document, so repeated prose across draft and final is included twice. If a required artifact is missing, report the run as unmeasured instead of entering zero. This is a count of two forms, not proof of good or bad writing.

Run the candidate scanner with Python 3.10 or newer:

    python tools/slop_writing.py path/to/results-repository

The scanner never runs the HTML or JavaScript. Its structured output distinguishes Markdown, static HTML text, and leads in script source. Review the candidate context and the remaining appearances of `but` in the original files, including prose that wraps across script lines, manually before publishing a count. Script-source candidates can include code or comments; do not automatically count them. Add file/line references for nonzero or disputed hits in the operator's record.

## Backfill

Both runs were cross-checked by reviewing the occurrences of `but` in the five original files, including HTML captions. Neither contained either target form under this definition.

| Run | Files reviewed | But rather | Not X, but Y |
| --- | ---: | ---: | ---: |
| [DeepSeek V4.1 Flash 1017](https://github.com/2youg1/metropolis-bench-results-deepseek-v41-flash-20261207/tree/06e219e2ac3404f5317585b17a0de80159b91aef) | 5 | 0 | 0 |
| [DeepSeek V4.1 Flash 1214](https://github.com/2youg1/metropolis-bench-results-deepseek-v41-flash-20261214/tree/a7a7a84999309408253be8d9cfbde4556cf864d6) | 5 | 0 | 0 |

For example, 1017's feedback says that fullscreen exits but the opening screen does not return. That gives two observations about the control and does not replace a negated claim with an alternative. The 1214 README similarly contrasts inspired imagery with the absence of borrowed assets; that is an ordinary contrast.
