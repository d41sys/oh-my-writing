Load when: styling a figure (type, sizes, colours, markers, panels, export), applying the bundled style, or checking that a figure looks the same as the rest of the document.

# House style

The default look for result figures. `scripts/plotstyle.py` applies it with `apply_style(preset)`. If the author has a plotting template, match that instead and use this file to fill gaps. A venue's own figure rule (size, font, format) outranks this file; the numbers are in `venue-specs.md`.

## Contents

- Type and sizes
- Presets and printed size
- Colour
- Redundant encodings
- Panels
- Chart details
- Export

## Type and sizes

- Computer Modern **Sans** for words (axis titles, panel titles, legend, text tick labels). With a complete LaTeX install (latex, dvipng, cm-super fonts) the script sets text through LaTeX (`text.usetex`) in its sans family, and line-chart tick numbers come out in Computer Modern maths digits. Otherwise, including a partial install such as BasicTeX, it falls back to a sans font with Computer Modern maths.
- Axis and panel titles bold; tick labels and legend entries regular. Under LaTeX, bold needs `\textbf{...}` because the font-weight setting is ignored; `bold()` in the script handles both modes.
- Math in labels uses `$...$`, for example `Encryption ratio ($\rho$)`. Under LaTeX, `%`, `&`, `#`, `_`, `^`, `~`, `\`, `{`, `}`, a lone `$` (as in `Cost ($)`) and the euro sign are escaped outside matched `$...$` spans only, so subscripts and maths commands survive; the euro uses the eurosym package when installed.
- One family and a short size ladder (ticks, then labels, then titles) per document. Words in figures sit at or near the body-text size of the paper, not far below it: several venues ask for exactly that (see `venue-specs.md`).
- **Smallest size.** Take the venue's number when there is one (it ranges from 5 pt at the low end of Nature's band to 9 pt in AAAI and JMLR figures). With no venue rule, tick labels at least 7 pt at final printed width and legend text no smaller than the ticks.
- No title inside the figure: the caption is the title (stated in ICML's instructions, the norm elsewhere). Panel titles such as `(a) IID` are fine. For a single-panel figure leave the spec's `title` out.
- Line weight at final size: at least 0.5 pt (ICML), within 0.25 to 1 pt for Nature artwork. The script's 1.4 to 2.0 pt lines and 0.9 pt axes stay in range after the scaling in the next section.
- Do not put text on a grey background, and do not colour legend text; use a coloured swatch with black text.

## Presets and printed size

| Preset | Width | Ticks / labels / titles (pt) | Use |
|---|---|---|---|
| `paper-single` | 3.5 in | 8 / 9 / 9.5 | one column of a two-column paper |
| `paper-double` | 7.16 in | 9 / 10 / 11 | full page width, two or three panels |
| `notebook` | 12 in | 18 / 20 / 22 | large on-screen figures, scaled down later |
| `slide` | 10 in | 16 / 18 / 20 | talks and posters |

- The CLI default is `paper-double`. The widths are the IEEE column widths. Include the PDF at the venue's column width and the text scales by column width divided by preset width (the tight bounding box shifts the saved width a little, so treat the result as approximate). A 12-inch figure shrunk to one column turns 18-pt labels into about 5 pt.
- `venue-specs.md` lists the effective tick and label sizes for each venue width. Where it falls short of the venue's minimum, raise the sizes in `plt.rcParams` after `apply_style` and before the helper call (`confusion_grid` and the grouped-bar value labels read their sizes from the preset directly), or draw the figure at the venue's width in your own script.
- The JSON spec has no width field; only the four presets exist. A venue width that no preset matches (for example a 5.5 in text width) needs the Python route.

## Colour

**Script palette.** Okabe-Ito by default (`plotstyle.OKABE_ITO`): blue `#0072b2`, vermillion `#d55e00`, bluish green `#009e73`, reddish purple `#cc79a7`, sky blue `#56b4e9`, orange `#e69f00`, black, grey. The older soft "deep" set is still in `plotstyle.DEEP`; pick it with `palette="deep"` (spec `"palette": "deep"`), or pass a list of hex colours.

- Baselines take the palette in order, skipping its second entry: blue, bluish green, reddish purple, sky blue...
- The highlighted method (usually the proposed one) is vermillion `#d55e00` (about 3.9:1 against white) with diamond markers and a solid, slightly bolder line (2.0 pt vs 1.4 pt for baselines), drawn on top.
- Stacked parts take the palette in order, second entry included.
- Bubbles take the palette in order, one colour per row (wrapping past its length), at 70% opacity on white.
- Confusion matrices use the sequential `PuRd` map.
- `series_styles(names, highlight, palette="okabe-ito")` returns the mapping. Build it once per document from the full method list and pass the same list and palette to every figure. A custom list loses any entry equal to the highlight colour instead of its second entry.

**Known limits of that palette.** Sky blue and orange (the fourth and fifth baseline colours) sit near 2.3:1 against white, under the 3:1 that web accessibility rules ask for graphical objects; the first three baselines and the highlight clear it. Vermillion, bluish green, grey and reddish purple are close in lightness, so on a greyscale print the highlight is told apart by its solid bolder stroke and diamonds, not its shade. The deep set is weaker: its green and red sit close in lightness and several entries are under 3:1. If the paper is printed in greyscale, keep the markers and line styles, or switch to the Tol high-contrast set (below).

**Colour-blind-safe sets (use when the author has no palette).**

| Set | Colours | Notes |
|---|---|---|
| Okabe-Ito (8) | `#E69F00` orange, `#56B4E9` sky blue, `#009E73` bluish green, `#F0E442` yellow, `#0072B2` blue, `#D55E00` vermillion, `#CC79A7` reddish purple, `#000000` black | the most used published set; yellow and sky blue are faint on white, use them for filled areas or with dark outlines |
| Tol bright (7) | `#4477AA` `#EE6677` `#228833` `#CCBB44` `#66CCEE` `#AA3377` `#BBBBBB` | colour-blind safe and print-friendly, but its colours do not separate in greyscale |
| Tol high-contrast (3) | `#004488` `#DDAA33` `#BB5566` | the one set designed to survive greyscale printing |
| Tol medium-contrast (6) | `#6699CC` `#004488` `#EECC66` `#994455` `#997700` `#EE99AA` | meant for colour pairs; separates in a monochrome print, with smaller differences than high-contrast |
| Tol muted (9) | `#CC6677` rose, `#332288` indigo, `#DDCC77` sand, `#117733` green, `#88CCEE` cyan, `#882255` wine, `#44AA99` teal, `#999933` olive, `#AA4499` purple | more categories, softer; check lightness for lines |

Keep the order fixed per document. Do not interpolate a qualitative set to get more colours; past about eight categories use direct labels, panels or markers instead.

**Choose the colour type by the data.**

| Data | Map | Rules |
|---|---|---|
| Unordered categories | qualitative set above | three to five categories work best; hue only, no implied order |
| Ordered magnitude | sequential, lightness changes steadily (viridis family, cividis, ColorBrewer sequential) | a perceptually uniform map weights equal data steps equally |
| Deviation around a meaningful midpoint | diverging, neutral centre | centre set explicitly (zero, chance); otherwise use sequential |
| Periodic (phase, angle) | cyclic | ends meet |

- **No rainbow or jet.** A 2020 analysis showed they put false boundaries into data and cannot be read in colour-vision deficiency; even Google's improved Turbo map is not uniform in lightness. Avoid red and green of similar lightness together. About 8% of men and 0.5% of women have a colour-vision deficiency.
- **Greyscale and print.** Convert the PDF to greyscale and look. Series that merge need markers, dashes or hatches. Most multi-colour qualitative sets do not stay separable in grey; only the Tol high-contrast set is designed to.
- **Contrast.** For web delivery the 3:1 rule for graphical objects applies to what is needed to understand the chart (a normative web standard, not a print-venue rule). For print, thin pale lines vanish: use dark hues for lines and light ones for fills.
- One mapping from method to colour for the whole document; an accent colour for the proposed method with quieter baselines is common practice, and the script does it.
- A colour bar is an axis: label it with units and give it the same care as a position axis.

## Redundant encodings

- Never let colour be the only cue. Several venues state this outright (ICML, ACL, CVPR, NeurIPS, ICLR ask that figures read in black-and-white or for colour-blind readers).
- Lines: the highlighted method gets a solid, slightly bolder line (2.0 pt) with diamond markers; each baseline has a quieter line (1.4 pt), its own marker (square, circle, triangle...) and steps through dashed, dash-dot, dotted and solid, so the first three baselines never share the highlight's solid stroke. Dashes alone separate poorly, so markers and direct labels carry the load. Thin markers on dense curves with `markevery`.
- Bars: plain fills with white edges; pass `hatch=True` (spec `"hatch": true`) on grouped or stacked bars when the figure may be printed in greyscale. The highlighted method gets diagonal hatching.
- Beyond about eight series, label lines directly at their ends and drop the legend.
- Scatter: marker shape plus colour.

## Panels

- Related settings sit side by side in one figure: (a) IID, (b) non-IID; or one confusion matrix per dataset.
- Panel titles carry the letter and the setting, `(a) IID`, and the caption uses the same letters. Journals that print their own panel letters (Nature: bold lowercase a, b, c at 8 pt, no parentheses) take those instead.
- Panels the reader compares share the y-scale. When each panel's point is the order of methods within it and gaps differ by orders of magnitude between settings, each panel gets its own range, and the caption names that once. A panel showing only one flat line has failed.
- One legend per figure. Multi-panel line charts and grouped bars share one wrapped top legend above the panels, listing every method of every panel and keeping legends off the curves.
- Keep panel sizes, fonts and aligned axes identical across the figures of a document.

## Chart details

- **Lines:** light grid (alpha 0.3), numeric x-limits set to the data (text x values stay in the given order). Single-panel charts place the legend inside the plot where it covers no data (`legend="best"`); multi-panel charts default to one shared top legend (`legend="top"`). A share such as accuracy stops at 1.0 instead of padding past it. Missing values leave a broken line (never interpolated) with an unobtrusive vertical dotted cue labelled `NA` (`mark_gaps=True` by default) and a check warning. Per-series `yerr` (or `band`) shades an interval around each mean line in the line's colour.
- **Bars:** zero baseline, white edges (black when hatched), dashed horizontal grid only. Stacked bars keep the legend in stack order and refuse negative parts, which cannot stack. Grouped bars draw capped error bars from `yerr`, a zero line when values go negative, and one legend whose columns wrap to the figure width. Value labels in one panel share one number of decimals (none for whole numbers or values from 100 up). Value axes from 1,000 up use thousands separators, matching the labels.
- **Confusion matrices:** `PuRd`, the value in every cell (counts with thousands separators, shares or rates with two decimals), predicted on x and true on y, row labels horizontal. Shading is by share of the true class so a small class with errors shows beside a large one; use count shading only when classes are of similar size.
- **Bubble matrices:** one colour per row, area proportional to count, dash-dot grid, and a size key showing what each bubble size means (with decimals when counts are below 1).
- **Frame:** black axes; no top-right removal tricks unless the template does it.
- **Gridlines** stay light and sparse; they help value lookup. Remove ink that carries no data (frames around legends, heavy grids, shadows, 3D) but keep ticks and labels legible.

## Export

- `save(fig, "figures/name")` writes `name.pdf` (vector, for LaTeX `\includegraphics`) and `name.png` (300 dpi, or the `dpi` argument), with a tight bounding box. A dotted stem such as `figures/fig1.2` keeps its dots (`fig1.2.pdf`).
- Keep the script or spec next to the figure so it can be rebuilt when results change.
- **Fonts in the PDF.** Matplotlib's PDF backend writes Type 3 fonts by default; `apply_style` sets `pdf.fonttype` and `ps.fonttype` to 42, so the script's PDFs carry embedded TrueType fonts, or embedded Type 1 when LaTeX text is on. AAAI rejects Type 3 fonts even in figures; NeurIPS asks authors to fix them; Nature asks for embedded TrueType; ICML did not check Type 3 in 2026 or 2027 and ACL requires every font embedded. A figure drawn outside the script needs the same two settings. Either way, run `pdffonts figure.pdf` and confirm every font reads "yes" under "emb" and none is Type 3.
- **Vector first.** Line, bar and matrix plots stay vector. A scatter with tens of thousands of points can be rasterised on its layer (`rasterized=True`) so the file stays small while text and axes stay vector.
- **Raster.** Pixels equal inches times dpi. 300 dpi suits review and most print raster; some publishers ask for more or for TIFF (see `venue-specs.md`). Raising dpi after the fact adds no detail.
- **Crop in the plotting code, not in LaTeX.** AAAI forbids trimming or clipping inside `\includegraphics` and also forbids pgfplots in the paper source; export finished PDFs. Include figures with a width relative to the line width (for example `0.9\columnwidth`), never absolute.
- Include a short description for each figure when the venue asks for accessible PDFs (ICML does); say what the figure shows and why it matters, not a repeat of the caption.
