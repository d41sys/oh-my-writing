Load when: picking the chart (or deciding on a table) for a result, checking that a draft figure uses the right chart type, or finding out whether `plotstyle.py` can draw it.

# Which chart answers which question

Start from the sentence the figure must support, with its numbers. Then take the chart whose main visual channel is easiest to read for that sentence. Graphical-perception experiments (a classic 1984 study, replicated on a crowdsourcing panel in 2010) rank the channels: position on a common scale, then length, then angle or slope, then area, then colour shade. So a dot, bar or line answers "how much" and "which is larger"; a pie slice, bubble or heat cell answers it less precisely and is for cases where position cannot be used.

## Contents

- What the script draws
- Question to chart
- Comparing methods and settings
- Training curves, scaling curves and trade-offs
- Classifier diagnostics
- Matrices and heatmaps
- Comparisons that need statistics
- When a table is better
- Before drawing

## What the script draws

`scripts/plotstyle.py` draws five chart types. Anything else in this file is written in matplotlib code and is not available through the JSON spec; say so when the user expects a one-command result.

| Chart | Helper | Spec `type` | Not covered by the helper |
|---|---|---|---|
| Lines, one panel per setting, numeric x | `method_lines` | `lines` | log axes, scatter-only series |
| Grouped bars, one panel per metric | `grouped_bars` | `grouped_bars` | horizontal bars, dots |
| Stacked bars | `stacked_bars` | `stacked_bars` | error bars, percent-normalised stacks |
| Confusion matrices side by side | `confusion_grid` | `confusion` | general heatmaps, other colour maps, diverging scales |
| Bubble matrix with size key | `bubble_matrix` | `bubbles` | any other bubble use |

Not drawn at all: scatter and Pareto plots, box, violin and strip plots, ROC and precision-recall curves, reliability diagrams, critical-difference diagrams, slope and paired plots, performance profiles, ranked dot plots, annotated heatmaps. Bands on lines and capped error bars on grouped bars come from `yerr` (see `spec-format.md`). A Python caller can add a log axis or other marks to the axes of the returned figure before `save`; the spec cannot.

## Question to chart

| Question | Chart | Script | Trap |
|---|---|---|---|
| Which method is best as rounds, clients or a parameter change? | Line panels, one per setting | yes | Zoomed y-range exaggerates gaps; more than about six lines tangle (see below) |
| Which method wins at each of a few settings or datasets? | Grouped bars, one panel per metric | yes | Zero baseline; labels only when the table is not beside the figure |
| Many methods, one metric | Dot plot or horizontal bars sorted by value | no | Sort by value unless the categories have a natural order |
| What makes up a total, and how does it change? | Stacked bars | yes | Only the bottom segment sits on the axis; negative parts cannot stack; a pie is harder to read than bars |
| How does a metric move over training? | Lines over steps, raw seeds faint plus a mean | partly | State the smoothing; the x-axis (steps, tokens, FLOPs, hours) is the one the claim is about |
| How do results spread over seeds? | Every seed as a point with a mean marker, or a box over points | no | Bars with SD over 3 seeds hide the seeds (see `uncertainty-and-axes.md`) |
| Does each ablation matter? | Table, or bars of the change against the full model | partly | Change from the full model, zero line drawn, one factor removed at a time |
| What do we trade for quality (cost, latency, size)? | Scatter of cost against quality with a frontier | no | Name the cost measure; draw the frontier through non-dominated points |
| How does a metric scale with size or compute? | Log-log scatter with a fitted line | no | Mark the extrapolated stretch; say what was fitted |
| Which classes get confused? | Confusion matrix per dataset | yes | Shade by share of the true class when class sizes differ |
| Is the model calibrated? | Reliability diagram with a histogram of confidences | no | Bin choice changes the picture |
| How does a detector behave across thresholds? | ROC curve; precision-recall curve when positives are rare | no | A fixed diagonal baseline for ROC, a prevalence baseline for PR |
| Are many methods different across many datasets? | Critical-difference diagram, or a table of average ranks | no | Needs the test, the correction and enough datasets |
| Do two systems differ on the same items or seeds? | Paired dots or slopes, or the difference with an interval | no | Two bars with error bars hide the pairing |
| Where is the data (per client, class, site)? | Bubble matrix, or stacked bars per group | yes | Area needs a size key; zero cells draw nothing |
| How do two measures relate? | Scatter | no | Overplotting; use transparency or hexagonal bins |
| What are the values in a grid (hyper-parameters, layers, similarity)? | Annotated heatmap | only confusion | Diverging colours only around a real midpoint |

## Comparing methods and settings

- **Lines for a trend, bars for a few discrete settings.** Lines imply the x values are ordered and the gaps between them meaningful. Rounds, clients and a ratio qualify; datasets do not.
- **Method count.** A qualitative colour set works for three to five categories; matching colours to a legend gets hard at eight to ten (a practitioner's guide to data visualization). Past about six lines, keep the proposed method, the strongest baselines and one reference, and put the rest in a table or label lines directly.
- **Panels.** Settings the reader compares go side by side with the same y-scale and the same method encodings. Metrics on different units get separate panels, not a second y-axis.
- **Bars with a single series** add little over a three-row table.
- **Line markers on sparse data.** With a few points, keep the markers; they show where data exists. With dense curves, drop markers or thin them (`markevery`).
- **Value labels** on grouped bars: leave them off when the paper has the table; with more than two bars per group they turn upright and crowd.

## Training curves, scaling curves and trade-offs

- **Training curves.** Plot against the quantity the claim is about and keep it identical across methods. Show the per-seed curves faintly under the mean, or a band whose meaning is stated. If a running average or exponential smoothing is applied, say so with its window and keep the unsmoothed curve visible; smoothing hides spikes and instability. Use a log y-axis when loss spans decades. Mark the checkpoint that early stopping picked.
- **Equal tuning budget.** A comparison is only fair at equal search effort. Reporting the expected best validation score as a function of the number of tuning trials or compute spent (an NLP reporting proposal, 2019) shows when the ranking of two models flips with budget.
- **Scaling curves.** Put parameters, data or compute on a log x-axis and the loss or error on a log y-axis; a power law is then a straight line. Draw the fit as a line distinct from the measured points, say what form was fitted and on which range, and mark any extrapolation (dashed, shaded, labelled). For compute-optimal-size curves, one curve per compute budget with the minimum marked is the established layout.
- **Metric choice changes the shape.** A 2023 analysis showed that sharp "emergent" jumps often come from all-or-nothing metrics (exact match, accuracy) and vanish with a smooth metric on the same outputs. When the claim is about a transition, plot a continuous metric next to the discrete one.
- **Trade-off (Pareto) plots.** Put cost on x (lower is better, log when it spans more than about 10x) and quality on y; say which way is better on the axes. Draw the frontier as a step line through the non-dominated points, mute dominated points, and label each point. Define the cost: dollars per task, FLOPs, latency on named hardware, parameters, or memory. These cost measures do not track each other, so report the one the claim is about and say how it was measured. An agent-benchmark study (2024) argued that quality and cost should be plotted jointly rather than accuracy alone.

## Classifier diagnostics

- **ROC and precision-recall.** ROC has a fixed chance diagonal. The precision-recall chance level equals the positive share of the data, so draw it as a horizontal line and state the share. With rare positives, ROC curves can look good while precision is poor; a 2015 comparison found the precision-recall plot more informative there. Do not join precision-recall points with straight lines; interpolation there is not linear. Give both axes the same range and a square plot area for ROC. Mark the operating threshold.
- **Reliability (calibration) diagram.** Predicted probability or top-label confidence on x, observed frequency on y, diagonal for perfect calibration, with a histogram of how many predictions fall in each bin. Equal-width bins are sensitive to the bin count (a 2019 study of calibration measures), so state the number or use the isotonic-regression diagram, which needs no bin choice and supports resampled bands (a 2021 proposal). Put the calibration number in the caption with its definition and bin count. For multi-class models state whether top-label or all-class.
- **Confusion matrix.** Predicted on x, true on y, counts or rates written in the cells, same label order on both axes, cells square. Shade by share of the true class when classes differ in size, and by count only when they are similar. Past about 20 classes, drop cell numbers and order classes so errors cluster.

## Matrices and heatmaps

- Sequential colours for magnitude; diverging only when the midpoint means something (zero change, chance level) and is set explicitly; never a rainbow map (see `house-style.md`).
- Use one colour scale and one range across panels that are compared; label the colour bar with units.
- Write values in cells when the grid is no larger than about 10 by 10. Order rows and columns by something meaningful (value, cluster, size).
- Give missing cells their own neutral colour; never let them default to the low end of the scale.
- A bubble matrix encodes area; scale area, not radius, and always show a size key.

## Comparisons that need statistics

- **Many methods over many datasets.** Run a Friedman test on ranks, then draw the critical-difference diagram: methods on a rank axis, a bar joining methods that are not significantly different. The classic procedure (2006) uses the mean-rank post-hoc test; a 2016 analysis showed its verdict for a pair depends on which other methods are in the pool, and recommended pairwise Wilcoxon signed-rank (or sign) tests with a family-wise correction such as Holm. Draw the cliques from the test used, and state the test, the correction and the significance level. The Friedman chi-square approximation is stated for more than 10 datasets and more than 5 methods; below that, use exact tables.
- **Few runs per task, many tasks (RL, benchmarks).** Point estimates of mean or median over 3 to 5 runs are dominated by noise. A 2021 study recommends plotting the full distribution of normalised scores (a performance profile), reporting the interquartile mean with a stratified-bootstrap interval, and adding the optimality gap or the probability of improvement. It also found that bootstrap intervals from only 3 runs per task are too narrow.
- **Paired comparisons.** When the same seeds, items or users appear in both conditions, plot each pair (slope lines or paired dots) or plot the per-pair difference with an interval. Bars with separate error bars treat the groups as independent and tell the reader nothing about consistency. For test-set comparisons of two systems, a paired bootstrap over items answers "is the gain stable"; show the interval of the difference, not two intervals.
- **Significance marks** are a statement about one named test. Put the test, the multiplicity handling and the exact p-values (or the interval) in the caption or text; stars alone are not uncertainty.

## When a table is better

- Fewer than about six numbers in total.
- The reader needs the exact value more than the shape.
- Every series is flat and the differences sit in the third decimal.
- Many metrics, each with its own unit, per method.
- The comparison is an ablation grid with more than three factors.

For table formatting see `tables-and-captions.md`.

## Before drawing

1. Write the finding as one sentence, with its numbers.
2. Name the comparison that sentence needs: across methods, across settings, over time, across seeds, or across thresholds.
3. Put the compared items next to each other on a shared axis. Things far apart or on different scales are hard to compare.
4. Decide what the reader should see first: the highlighted series or the first panel.
5. Check that the chart is in the script's coverage table above; if not, write it in matplotlib with `apply_style`, `series_styles` and `save` so it still matches the rest of the document.
