# Results visualization: pass/fail checks

Run these on every finished figure. A failed check is fixed or, where it is a judgement call, stated in the caption.

## Data

1. Every plotted value can be traced to a named source file, table or log, and the hand-over lists that source per series.
2. Spot-check at least three values per figure against the source, including the largest and the smallest; all match.
3. No value is invented, interpolated or smoothed without saying so. Missing runs stay broken lines with an obvious visual gap cue and are stated in the caption (or `[ASK AUTHOR: …]` in your chat reply when the cause is unknown).
4. Units in axis labels match the data as stored (minutes stay minutes; MB is not labelled GB).

## Honesty

5. Bars and stacked areas start at zero.
6. A zoomed axis (a narrow band such as 0.997–1.000) is stated in the caption with its exact limits.
7. Every panel shows the comparison it is there for: no panel collapses into one indistinguishable line. Panels whose values the reader compares across share a scale; when they do not, the caption states the exact y-axis limits of each panel once.
8. If several runs exist, the spread is shown and the caption says what it is and how many runs. If the run count or another experimental detail is missing, tag it with the literal `[ASK AUTHOR: …]` marker strictly in your chat reply (not untagged prose alone, and never in the caption or saved caption file).
9. Every warning printed by `plotstyle.py` is fixed or stated in the caption.

## Style

10. When the author gave a template, fonts, colours, markers and layout match it, and every deliberate change is listed.
11. Each method keeps the same colour, marker and line style in every panel and figure; the proposed method stands out (solid and slightly bolder on top) while baselines stay quieter with distinct non-solid styles and markers.
12. On line charts, methods can be told apart without colour (marker or line style differs), and multi-panel figures use one shared legend that does not overlap curves or panel titles. Bar charts that may be printed in greyscale use hatches.
13. Text is readable at the printed size: tick labels at least about 7 pt at final width.
14. Axis titles are words with units, not variable names; method names match the text.
15. Panel letters match the caption.

## Words

16. The caption says what is plotted, the setting the reader needs (dataset, runs, what bands mean, when known), and what to notice. Saved reader-facing files (caption files, titles, legends, captions) contain zero `[ASK AUTHOR: …]`, `[VERIFY: …]` or `[UNTESTED]` markers, no apologies for missing data, and no appended hand-over `Notes:` block.
17. The body sentence states the finding with supporting numbers and claims nothing the figure does not show; for imbalanced confusion matrices and multi-panel diagnostics, it goes beyond overall accuracy to report rare-class recall or error counts with exact small-sample denominators and names the dominant off-diagonal confusion.

## Reproducible

18. A script or spec that rebuilds the figure sits next to it, running it reproduces the files, and the hand-over explicitly names every saved figure path and the generating script or spec path.
19. The figure is saved as vector PDF and 300-dpi PNG.
