Load when: a figure shows an average over runs or samples, a distribution, or any axis choice (baseline, log, broken, shared, dual); and when auditing a figure for misleading design.

# Uncertainty, distributions and axes

`plotstyle.py` draws bands on lines and capped error bars on grouped bars from a `yerr` field; it draws no box or strip plots and has no log or broken-axis option. Everything else here is applied in matplotlib on the axes of a returned figure, or in a script of its own, and the caption states it. The script's own checks cover three things from this file: bars not starting at zero, a line axis that starts above zero and spans under 20% of its top value, and missing values drawn as gaps.

## Contents

- Error bars and what they must state
- Seeds and small samples
- Bands on curves
- Showing the individual values
- Box, violin, strip and bars
- Axis rules
- Misleading-chart errors

## Error bars and what they must state

An error bar means nothing until the legend says what it is. Pick the kind from the question.

| Bar | Shows | Use when | Caption must say |
|---|---|---|---|
| SD | spread of the individual values | the spread is the point | that it is SD, and n |
| SE (SD divided by the square root of n) | how far the mean would move on repetition | comparing means; n is not tiny | that it is SE, and n |
| 95% CI | range likely to contain the true mean | comparing means, reporting an effect | the method (t-based, bootstrap) and n |
| Min to max | extremes | a handful of runs | n |
| Interquartile range (box) | middle half | skewed data, outliers | the whisker rule |
| Bootstrap percentile interval | resampling spread, no normality assumed | small or skewed samples, a statistic such as a median | the number of resamples, what was resampled |

Rules from a 2007 error-bar primer for experimental biologists, kept because they transfer to run-to-run variation:

1. State the kind of bar in the caption.
2. State n, the number of independent units. In ML that is independently trained runs (seeds, splits), not test examples, epochs or evaluation repeats of one trained model. Repeated evaluation of one model is replication, not independent sampling.
3. Do not put error bars or p-values on replicates. A "representative run" has n = 1 and gets no bars.
4. For comparing means, inferential bars (SE or CI) suit better than SD. With n as small as 3, show the individual values instead.
5. With n of 10 or more, a 95% CI is about twice the SE bar; with n = 3 it is about four times.
6. Reading overlap for two independent groups with n of 10 or more: SE bars separated by a gap of one SE arm give p about 0.05, a gap of two arms about 0.01. For 95% CIs, overlapping by half an arm gives p about 0.05 and just touching about 0.01.
7. These overlap rules hold only for independent groups. For repeated measurements on the same units (the same seeds under two methods) the bars say nothing about the difference; analyse and plot the paired differences.

Further requirements:

- **Name the source of variation** (seed, data split, initialisation, hyper-parameter draw) and how the bar was computed (formula, library call, bootstrap), plus any normality assumption. A major ML venue's reproducibility checklist asks for exactly this.
- **Impossible values.** A symmetric bar that reaches a negative error rate or an accuracy above 100% is wrong; use an asymmetric or bootstrap interval, or a transformed scale.
- **Overlap of intervals is not a test.** A short article on error bars notes that both the meaning of bars and the significance read from their overlap are commonly misjudged. When significance matters, run and name the test.
- **Within-subject (paired) bars** that remove between-unit variation exist, but they are a different quantity from the plain SE; state which one.

## Seeds and small samples

- Report every seed. Plotting the best of N seeds without saying N is selection; variance across seeds in deep RL was shown to be large enough to reverse method rankings (2018).
- With 5 or fewer seeds, draw each seed as a point and add the mean as a marker or line; SD or SE from 3 values is a poor estimate. The number of seeds needed to detect a difference at a chosen error rate can be computed (a 2018 power analysis for RL), so state the count rather than defending it.
- One fixed data split and one initialisation understate variance. A 2021 benchmarking study found data sampling, initialisation and hyper-parameter choice each move results noticeably; name which sources the bars cover.
- Bootstrap intervals from only 3 runs per task are too narrow (2021 RL evaluation study); with so few runs, say "3 seeds" prominently and keep the individual values visible.
- Aggregates over many tasks: use the interquartile mean with a stratified-bootstrap interval and a score-distribution plot rather than a mean or median alone (see `chart-choice.md`).

## Bands on curves

- A band over a curve is the same bar, drawn for every x. Say whether it is SD, SE, a 95% interval or min to max, and the number of runs, in the caption.
- Fill with the line's hue at low opacity (about 0.15 to 0.25) and draw the mean line over it. Do not give the band its own legend entry.
- Bands are pointwise: a band that looks tight at each step does not bound a whole curve.
- When two bands overlap heavily, thin them, or drop the bands and draw the individual seeds faintly.
- With three or fewer curves per panel bands read well. Past that, switch to one panel per method or to faint seed lines.

## Showing the individual values

- A review of 703 papers in physiology journals found most continuous-data figures were bar or line graphs of mean with SE, many with very small groups, and recommended plotting the values themselves for small samples (2015). Different datasets can produce identical bars.
- A 2017 study built datasets with identical summary statistics and wildly different shapes; summary-only figures cannot tell them apart.
- Viewers judge a point inside a bar as more likely to belong to the data than one outside it, even when the bar is only a mean (a 2012 perception study). A bar for a mean therefore says something about the distribution that it should not.
- Jitter only along the category axis and by less than the spacing between categories, so each point still belongs to one category. Make points semi-transparent when they overlap. Use a different marker or an outline for the mean.

## Box, violin, strip and bars

Group-size thresholds in this table are judgement, not published cut-offs.

| Plot | Use when | Watch for |
|---|---|---|
| Strip or dot plot with a mean or median marker | up to about 15 values per group | jitter size; overlapping points |
| Box plot | tens of values, comparing medians and spread | state the whisker rule (extremes, or 1.5 times the IQR); a box hides bimodality |
| Box plus points | 10 to 50 values | point size so the box stays visible |
| Violin | many values (hundreds), the shape matters | the density depends on a smoothing choice and can suggest data where none exists |
| Half-violin, points and box together ("raincloud") | one figure that shows shape, quartiles and raw values | width of the cloud; needs room |
| Empirical CDF or histogram | one or two distributions, exact comparison | bin width and edges stated |
| Bar of the mean | almost never for a continuous measure | hides the distribution, invites the within-the-bar misreading |

## Axis rules

| Rule | Detail |
|---|---|
| Zero baseline for bars and areas | Length is the code, so the baseline must be 0. Five experiments (2021) found truncated bars inflate perceived difference; an explanatory warning reduced the effect without removing it, and the effect persisted a day later and for PhD students in quantitative fields. A 2020 study across chart types found the effect survives designs that mark the truncation explicitly. |
| Points and lines may use a narrower range | Position is the code, so a non-zero range is allowed. Choose it from the comparison, show enough context, and state the range in the caption. The script warns when a line axis starts above zero and spans under 20% of its top value. |
| Do not zoom to show a small gain | Plot the change against a baseline with a zero line, or the relative gain, instead of truncating. |
| Axes do not stretch past the data | Empty range squeezes the data; stop at the data (and at 1.0 for a share). |
| Log scale for ratios and wide spans | Equal steps are equal ratios, so use it for ratios and for data spanning more than about two orders of magnitude. Ticks at powers of ten, the base stated when it is not 10, the 1 as natural midpoint for ratios. Zero and negatives cannot appear: say how they were handled. |
| No bars on a log axis | A bar's length from an arbitrary baseline carries no meaning there; use dots or lines. |
| Symmetric log | For signed data across zero; state the linear region. |
| Broken axes | Avoid on bars. If one is unavoidable, draw an explicit gap or slash marks, label both parts, never join a line across the break, and mention it in the caption. A 2011 experiment on charts that show two scales found the cut-out layout (a focus view beside the whole range) best and advised against overlaying the two views. Prefer a log axis, an inset or two panels. |
| Shared axes | Panels the reader compares share the y-range, ticks and units; share the colour range for heatmaps. When ranges differ (gaps of different magnitude), give each its own range and state the exact y-axis limits of each panel once in the caption rather than only noting that scales differ. |
| Equal units, equal spacing | If x and y measure the same quantity on one scale (ROC, calibration, confusion), give both axes the same range and a square plot area. |
| Dual y-axes | Avoid. Each axis can be stretched independently, which makes unrelated series look related; the 2011 experiment on two-scale charts advised against overlaid views. Use two stacked panels with a shared x-axis. If unavoidable, label each axis, colour-match its label to its series, add markers, and do not pick limits to make the curves cross. |
| Category order | Sort by value for rankings; keep a natural order (time, size, rounds) when one exists; keep the same order across panels. |
| Labels | Words with units on every axis, the same decimals and the same units across panels, thousands separators from 1,000. |

## Misleading-chart errors

Each row is an error with documented effects or a documented fix. Check a draft against the whole list.

| Error | Effect | Fix |
|---|---|---|
| Bars starting above zero | exaggerates the gap; a warning does not remove it | start at 0, or switch to dots or a difference plot |
| Mean-only bars | hide spread and the pairing; invite the within-the-bar bias | points, box or paired plot |
| Unstated error bars (SD, SE or CI unnamed; n unknown) | the reader cannot size the uncertainty | state kind and n |
| Error bars over replicates or evaluation repeats | false precision | bars over independent runs only |
| Best-of-N seeds, or a lucky single run | selection bias | all seeds, or the mean with N stated |
| Point estimates of mean or median with few runs | noise reads as progress | interval estimates, score distributions |
| Different y-ranges across compared panels | a flat panel looks different from a steep one by scale alone | shared range, or the difference named in the caption |
| Dual y-axes with free limits | manufactures correlation | stacked panels |
| 3D bars, pies or surfaces | projection distorts length and angle | 2D position |
| Area or volume scaled by radius or diameter | exaggerates by the square or cube | scale the area, show a key |
| Rainbow colour scale on ordered data | false boundaries, unreadable for colour-vision deficiency | a perceptually uniform sequential map |
| Smoothing without a statement | hides noise and spikes | state the window; show raw faintly |
| Line drawn through missing points | invents data | gap, or marked interpolation |
| Mismatched x between methods (steps against tokens, different budgets) | an unfair comparison reads as a win | the same axis and equal budget |
| Selected window, cropped x-range or dropped baselines | cherry-picking | the full range, baselines included |
| Log axis not labelled as log | readers misread ratios as differences | label, ticks at powers of ten |
| Colour doing too many jobs (more than about eight categories) | legend matching fails | direct labels, panels or markers |
| Decorative 3D, shadows, gradients | ink that carries no data | remove |
| A different encoding for the same method between figures | the reader relearns the mapping | one fixed mapping per document |
| A key finding that only exists in colour | lost in greyscale or for colour-blind readers | add markers, line styles or labels |
