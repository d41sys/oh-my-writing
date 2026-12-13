Load when: rendering a chart from a JSON or CSV spec with `plotstyle.py render`, or writing or debugging that spec.

# JSON chart spec

## Contents

- CLI options and common fields
- Lines
- Grouped bars
- Stacked bars
- Confusion matrices
- Bubble matrix

## CLI options and common fields

Render a figure without writing Python:

```bash
uv run --with matplotlib --with numpy python scripts/plotstyle.py render spec.json --out figures/accuracy
```

The command writes `figures/accuracy.pdf` and `figures/accuracy.png` (a dotted stem such as `figures/fig1.2` gives `fig1.2.pdf` and `fig1.2.png`) and prints each warning as `check: …`; fix it or state it in the caption. The exit code is 0 once the files are written, even with checks printed, and 2 when the spec is wrong or cannot be read (a missing or unreadable spec or CSV file, invalid JSON, a missing field, empty `panels`, an unknown `type`, preset or palette, a field of the wrong kind such as a number where a list belongs, an infinite value, a negative count or error, a missing or non-numeric CSV column). `--strict` exits 1 when checks were printed, for pipelines that must stop on them. `--preset` picks the size (`paper-single`, `paper-double`, `notebook`, `slide`); given on the command line it wins over a `"preset"` field in the spec, and with neither the size is `paper-double`. `--no-tex` skips LaTeX text.

Top-level optional fields across chart types: `"preset"`, `"palette"` (`"okabe-ito"` default, `"deep"`, or a list of hex colours), and `"dpi"` (default `300`). Paths to CSV files are relative to the spec file.

A missing value is `null` inline, or an empty cell or `NA`, `N/A`, `NaN`, `null` or `None` (any case) in a CSV. Lines and grouped bars draw a gap there and print a `check:` line, so the caption can say which run is missing. Stacked bars refuse a missing or negative part, because the stack total would be wrong.

The spec has no field for a log axis, a figure width, or any chart type other than the five below; those need the Python route (draw on the returned axes before `save`) or are out of reach. Bands and error bars are covered by `yerr` on lines and grouped bars. `chart-choice.md` says what to do instead, `uncertainty-and-axes.md` how the extra marks should look, and `venue-specs.md` why the width matters.

## Lines

```json
{
  "type": "lines",
  "highlight": "Proposed",
  "panels": [
    {"title": "IID", "xlabel": "Number of clients", "ylabel": "Accuracy",
     "x": [10, 20, 30],
     "series": {"Baseline A": [0.91, 0.90, 0.88], "Proposed": [0.95, 0.95, 0.94]},
     "yerr": {"Baseline A": [0.02, 0.02, 0.03], "Proposed": [0.01, 0.01, 0.01]}},
    {"title": "Non-IID", "xlabel": "Number of clients", "ylabel": "Accuracy",
     "csv": "noniid.csv", "x": "clients", "series": ["Baseline A", "Proposed"],
     "yerr": {"Baseline A": "Baseline A_std", "Proposed": "Proposed_std"},
     "ylim": [0.5, 1.0]}
  ]
}
```

A panel takes inline `x` and `series`, or a `csv` file with `x` naming a column and `series` listing columns. Numeric `x` values set the axis limits; text values are drawn in the order given. A lines panel also takes optional `xlim` and `ylim`; grouped and stacked panels do not read `ylim`. With more than one panel, the letters (a), (b) are added to the titles. Optional top-level `"legend"` controls placement (`"top"` by default for multi-panel figures, `"best"` for a single panel, or any matplotlib location string), and optional `"mark_gaps"` (default `true`) adds a light vertical dotted cue labelled `NA` at missing x positions while keeping the line broken.

Optional `yerr` (or `band`, not both) shades an interval around each named series. Inline, it maps a series name to half-widths, one per point, or to two rows `[[below...], [above...]]` for an uneven interval. With a CSV it maps a series name to a column name; leave it out and any `<series>_err` column is picked up. The caption still says what the interval is (SD, SE, 95% interval) and how many runs.

## Grouped bars

```json
{
  "type": "grouped_bars",
  "highlight": "Proposed",
  "value_labels": false,
  "panels": [
    {"title": "Error", "ylabel": "MAE (kWh/h)", "csv": "error.csv", "x": "window", "series": ["Baseline", "Proposed"]},
    {"title": "Cost", "ylabel": "Cost (k€)", "categories": ["W1", "W2"],
     "series": {"Baseline": [2.9, 1.4], "Proposed": [2.5, 1.5]}}
  ]
}
```

Methods sit side by side in each category. A panel takes `categories` and `series` inline, or a `csv` with `x` naming the category column. Optional `yerr` draws capped error bars using the same inline or CSV rules as `lines`. Set `"hatch": true` for greyscale-safe patterns.

## Stacked bars

```json
{
  "type": "stacked_bars",
  "hatch": false,
  "panels": [
    {"title": "Computation time", "xlabel": "Encryption ratio ($\\rho$)", "ylabel": "Time (s per round)",
     "categories": [1.0, 0.5, 0.2],
     "parts": {"Decryption": [2.0, 1.1, 0.5], "Aggregation": [8.0, 4.2, 1.6]}}
  ]
}
```

One part gives plain bars. Set `"hatch": true` for greyscale-safe patterns. Negative parts are rejected; use `grouped_bars` for signed values. A panel can also read a `csv`: `x` names the category column and `series` lists the part columns.

## Confusion matrices

```json
{
  "type": "confusion",
  "color_by": "row-share",
  "matrices": [
    {"title": "Dataset A", "labels": ["Normal", "Attack"], "matrix": [[950, 3], [7, 40]]}
  ]
}
```

`color_by` is `row-share` (default) or `count`.

## Bubble matrix

```json
{
  "type": "bubbles",
  "rows": ["Class 1", "Class 2"],
  "cols": [0, 1, 2],
  "counts": [[500, 20, 0], [40, 300, 90]],
  "xlabel": "Client",
  "ylabel": "Class"
}
```

`counts` has one row per entry in `rows`.
