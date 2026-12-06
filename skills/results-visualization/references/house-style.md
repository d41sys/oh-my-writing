# House style

The default look for result figures. `scripts/plotstyle.py` applies it with `apply_style(preset)`. If the author has their own plotting template, match that instead and use this page only to fill gaps.

## Contents

1. Type
2. Presets
3. Colour and method encodings
4. Panels
5. Chart details
6. Export

## 1. Type

- Computer Modern **Sans** for words: axis titles, panel titles, legend and tick labels set in text. With a complete LaTeX install (latex, dvipng and the cm-super fonts), text is set by LaTeX (`text.usetex`) in its sans family, and tick numbers on line charts come out in Computer Modern maths digits. Otherwise, including a partial install such as BasicTeX, a sans fallback with Computer Modern maths.
- Axis titles and panel titles bold; tick labels and legend entries regular.
- Under LaTeX, bold needs `\textbf{…}` because the font-weight setting is ignored. `bold()` in the script handles both modes.
- Math in labels uses `$…$`, for example `Encryption ratio ($\rho$)`.
- Under LaTeX, `%`, `&`, `#`, `_`, `^`, `~`, `\`, unmatched `$` and `€` are escaped outside matched `$…$` spans, so inline math keeps its commands and subscripts. `€` uses the eurosym package when installed, because Computer Modern has no euro glyph.
- Vector PDF and PS outputs embed TrueType fonts as Type 42 (`pdf.fonttype = 42`, `ps.fonttype = 42`) rather than bitmap Type 3 fonts, matching publisher submission checks.

## 2. Presets

| Preset | Width | Ticks / labels / titles (pt) | Use |
|---|---|---|---|
| `paper-single` | 3.5 in | 8 / 9 / 9.5 | one column of a two-column paper |
| `paper-double` | 7.16 in | 9 / 10 / 11 | full page width, two or three panels |
| `notebook` | 12 in | 18 / 20 / 22 | large on-screen figures, scaled down later |
| `slide` | 10 in | 16 / 18 / 20 | talks and posters |

Pick the preset for where the figure is printed. A 12-inch figure shrunk to one column turns 18-pt labels into about 5 pt.

## 3. Colour and method encodings

- Default palette is the colourblind-safe Okabe-Ito set (`plotstyle.OKABE_ITO`): blue `#0072b2`, vermillion `#d55e00`, bluish green `#009e73`, reddish purple `#cc79a7`, sky blue `#56b4e9`, orange `#e69f00`, black `#000000`, grey `#7f7f7f`. Pass `palette="deep"` (spec `"palette": "deep"`) for the legacy soft palette in `plotstyle.DEEP`, or pass a custom list of hex colours.
- Baselines take the palette in order, skipping index 1 (reserved for the highlight): blue, bluish green, reddish purple, sky blue…
- The highlighted method, usually the proposed one, uses vermillion `#d55e00` (3.57:1 contrast on white), with diamond markers and a dashed line on line charts, drawn on top.
- Stacked parts take the palette in order, vermillion included.
- Bubbles cycle the active palette per row at 70% opacity on white, wrapping cleanly for any row count.
- On line charts each baseline also gets its own marker (square, circle, triangle…) and cycles all four line styles (`-`, `-.`, `:`, `--`), so the first three baselines stay distinct from the dashed highlight and a greyscale print or colour-blind reader can tell every method apart. Bars are plain fills with white edges; pass `hatch=True` (spec `"hatch": true`) on grouped or stacked bars when the figure may be printed in greyscale.
- `series_styles(names, highlight, palette="okabe-ito")` returns the mapping. Build it once per document from the full method list and pass the same list to every figure.

## 4. Panels

- Related settings sit side by side in one figure: (a) IID, (b) non-IID; or one confusion matrix per dataset.
- Panel titles carry the letter and the setting: `(a) IID`. The caption refers to the same letters.
- Panels that a reader compares across share the y-scale. When each panel's point is the order of methods within it and the gaps differ by orders of magnitude between settings, each panel gets its own range, and the caption names that once. A panel that shows only one flat line has failed.

## 5. Chart details

- **Lines:** light grid (alpha 0.3), numeric x-limits set to the data (categorical x stays in input order), legend inside the plot where it covers no data. A share such as accuracy stops at 1.0 instead of padding past it. Pass per-series `yerr` (or `band`) to shade uncertainty intervals around each mean line. Axes cut to less than 20% of their upper bound while starting above zero trigger a zoom check.
- **Bars:** zero baseline, white edges (or black edges when hatched), dashed horizontal grid only. Stacked bars keep the legend in stack order, support `hatch=True`, and reject negative parts because stacks cannot represent signed values. Grouped bars share one legend across panels, wrap legend columns to fit the preset width, draw capped error bars when `yerr` is provided, and draw a zero line when values go negative. Value labels in one panel share one number of decimals (none for whole numbers or values from 100 up). Value axes from 1,000 up use thousands separators, matching the value labels.
- **Confusion matrices:** purple-red sequential map (`PuRd`), the value in every cell (counts with thousands separators, shares or rates with two decimals), predicted on x and true on y with horizontal y-tick labels. Shading is by share of the true class, so a small class with errors is visible next to a large one. Use count shading only when classes are of similar size.
- **Bubble matrices:** one colour per row, area proportional to count, dash-dot grid, and a size key that shows what a bubble of each size means (keeping decimals when values are below 1).
- **Frame:** black axes, no top-right removal tricks unless the template does it.

## 6. Export

- `save(fig, "figures/name", dpi=300)` writes `name.pdf` (vector, for LaTeX `\includegraphics`) and `name.png` (300 dpi by default, for review and slides). Dotted stems such as `figures/fig1.2` keep their dots (`fig1.2.pdf`, `fig1.2.png`). The bounding box is tight.
- Keep the script or spec next to the figure so the figure can be rebuilt when results change.
