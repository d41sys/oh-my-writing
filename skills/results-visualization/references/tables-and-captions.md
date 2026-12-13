Load when: building or revising a results table, writing a figure or table caption, or writing the sentence in the text that cites them.

# Results tables and captions

The script draws figures only; tables are written in the paper's own format (LaTeX, a spreadsheet export). The numbers in a table, the figure of the same result and the sentence in the text must agree to the last decimal.

## Contents

- Table layout
- Best, ties and significance marks
- Numbers and alignment
- Fitting a table
- Figure captions
- The sentence in the text

## Table layout

- **Rules.** Horizontal rules only: a top rule, one rule under the header, a bottom rule, and a light mid-rule between groups (LaTeX `booktabs`). Its manual's two commandments: no vertical rules, no double rules. A table that seems to need a vertical divider is usually two tables.
- **Header row.** The top row says what every column is: metric, unit, and direction. Mark the direction with an arrow (higher is better, lower is better); this is a convention in ML papers, not a venue rule, so define it in the caption on first use. ICML's instructions ask for exactly this: row and column contents given in the topmost row.
- **Rows.** Group baselines by family, put the proposed method in a fixed position (last, or first) and keep the order identical across all tables of the paper. Separate groups with a mid-rule, not blank lines.
- **Averages.** An "Avg" column states how it is computed (mean over datasets, macro over classes) and is not bolded on its own authority when the per-dataset results disagree.
- **Copied versus re-run numbers.** Mark results taken from a baseline's paper (for example with a dagger) and say in the caption that they come from there, with different training budgets possible.
- **Missing cells.** An en dash with a caption explanation; never a blank and never a zero.
- **Caption position.** Above the table at NeurIPS, ICLR, ICML, CVPR and TMLR; below it at AAAI and ACL. Check the venue (`venue-specs.md`).

## Best, ties and significance marks

- **Bold the best value in each column** (per metric), judged in the direction of the arrow: the lowest for error or loss. Bold the proposed method only where it is the best.
- **Ties.** If two values are equal at the printed decimals, bold both. If a difference is smaller than the run-to-run spread, do not let bold imply a win: bold every method within the interval of the best, or say in the caption what "best" means.
- **Second best** is often underlined; define the convention in the caption. Do not use more than two highlight styles.
- **Significance marks** (stars, daggers) belong to one named test. Define each mark in the caption with the test, the significance level and the multiplicity correction; give exact p-values or intervals in an appendix when marks are used. A mark is not an uncertainty statement.
- **Plus-minus.** `a ± b` needs the caption to say whether b is SD, SE or half a 95% interval, over how many runs, and over what source of variation (seeds, splits). A major ML venue's reproducibility checklist asks for exactly this, and warns against symmetric bars that reach impossible values such as a negative error rate.
- With 3 or fewer seeds, say the seed count in the caption and prefer reporting every seed in an appendix over a plus-minus.

## Numbers and alignment

- **Decimals.** One number of decimals per column, the same for every method. Round to what the measurement supports: a test set of 1,000 items cannot support four decimals of accuracy. Giving the mean and its error to the same decimal place is the common practice. Keep the same unit and form (percent or fraction) in the table, the figures and the text.
- **Alignment.** Numbers right-aligned, or aligned on the decimal point (LaTeX `siunitx` `S` columns) so digits of equal place line up; text left-aligned; the header centred over a numeric column. Put the unit in the header, not in every cell.
- **Thousands.** Separators from 1,000 or from 10,000, one convention throughout.
- **Large and small values.** Use scientific notation or a unit change (k, M) in the header instead of long digit strings.
- **Do not compress with resizing.** Scaling a whole table down changes its text size in a way you cannot control (AAAI forbids `\resizebox`). Reduce decimals, shorten headers, abbreviate method names in a note, drop an uninformative column, or transpose. NeurIPS and ICLR allow `\small` (9 pt); AAAI allows 9-pt table text when 10 pt will not fit.

## Fitting a table

If a table has more than about 6 methods and 6 metrics, the main text carries a selected subset and the full table moves to an appendix. If a result is better seen than read, use a chart from `chart-choice.md`; if exact values matter more than the shape, keep the table.

## Figure captions

A caption is read before the body text by many readers, so it must stand alone. In order:

1. **What is plotted.** The quantity on each axis with units, the data set or model, and the setting that distinguishes panels: "Test accuracy (%) against number of clients on CIFAR-10, IID (a) and non-IID (b)".
2. **How to read the encoding** when the legend cannot say it: what a band or error bar is (SD, SE, 95% CI, min to max), the number of runs, what a bubble's area means, what the highlighted method is.
3. **What to notice.** One sentence with the finding, ideally with a number. NeurIPS' sample caption asks for what the figure shows plus a key take-away; most reviewers read figures before methods.
4. **Axis and scale notes** the reader needs: a zoomed y-range with its exact limits, a log axis, panels with different y-scales stating the exact y-axis range of each panel (not only a generic note that scales differ), and missing runs left as broken lines with a clear visual gap cue rather than interpolated.
5. **Panel letters** match the letters in the figure.

Rules:

- The caption is the figure's title; no title inside the figure (ICML says so explicitly; Nature and PLOS put titles and legends in the text, not the artwork).
- Place and case per venue: below figures; sentence case for NeurIPS and ICLR; "Figure 1: ..." form for ACL; 9 pt at ICML and CVPR, 10 pt at ACL and AAAI, so measure it against the style file.
- Refer to colours together with a second cue ("solid vermillion diamonds", not "vermillion"), because colour may be lost in print. Nature advises a coloured swatch with black text over coloured text in legends.
- State facts, not apologies, and keep saved caption files strictly reader-facing: zero `[ASK AUTHOR: …]`, `[VERIFY: …]` or `[UNTESTED]` markers and no hand-over or process `Notes:` block inside the caption file. Put missing metadata, open checks and questions for the author only in your chat reply. No new claims in the caption that the text does not support, and none the figure cannot show.
- Do not open with "This figure shows"; the figure number already says that.
- Alt text, where asked for (ICML's accessibility page), is separate: concise, plain language, naming what the figure shows and why it matters, not a copy of the caption.

## The sentence in the text

- Refer to the figure by number, state the finding with the numbers that support it, and claim no more than the figure shows: "With 50 clients the proposed method keeps 94.1% accuracy against 88.3% for the strongest baseline (Figure 3b)".
- On imbalanced confusion matrices and multi-panel diagnostics, overall accuracy hides small-class failures. State the rare-class recall, precision or error count with its exact small-sample denominator (such as "2 of 7") and name the dominant off-diagonal confusion.
- Numbers in the text equal those in the table and the figure data file; quote the same decimals.
- Say how many runs support a difference and, if a test was run, which. Do not write "significantly" for a gap that was not tested.
