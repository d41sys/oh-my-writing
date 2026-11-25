Load when: sizing or exporting a figure for a named conference, journal or publisher, or checking its width, font, format and caption limits.

# Figure limits by venue

As of 25 November 2026. Each row comes from the current style file or author page, fetched or unpacked on that date: the NeurIPS 2026 kit, the ICLR 2027 and ICML 2027 kits (ICML's 2026 layout is identical), the ACL style files, the CVPR 2027 author kit, the AAAI-27 kit, the current ACM article class, the TMLR and JMLR instructions, and the Nature, PLOS, Elsevier and IEEE pages. Venues change these between years, and a journal's own page can override a publisher's. Re-check the live page before submitting, and say in the hand-over which year's kit the figure was sized for.

## Contents

- Machine-learning venues
- Effective text size of the presets
- Journals and publishers
- Not rechecked
- Checks before submitting

## Machine-learning venues

Widths are LaTeX text width and, for two-column layouts, column width, read from the style file.

| Venue | Layout | Figures and captions | Fonts and colour |
|---|---|---|---|
| NeurIPS 2026 | one column, 5.5 in wide, 9 in high, US Letter | caption below the figure, table title above; caption in sentence case; template's sample caption asks for what the figure shows plus a key take-away; lines dark enough to reproduce; do not alter font sizes or margins | PDF fonts only Type 1 or embedded TrueType; Type 3 or unembedded TrueType gets a fix request; colour allowed, but figures and captions must make sense printed black-and-white; no minimum text size stated |
| ICLR 2027 | one column, 5.5 in by 9 in; 9 pages at submission | same caption rules as NeurIPS; the kit's sample text says the same about colour | no minimum text size stated |
| ICML 2027 (same as 2026) | two columns: 6.75 in text width, 3.25 in column, 0.25 in gap, 9 in high; 10-pt body | caption 9-pt, below figure; table title above; no title inside the figure; label axes, give a legend; lines dark and at least 0.5 pt; no text on a grey background | no Type 3 check this year; vector (PDF or EPS) for line and bar plots, bitmaps only for what cannot be vectorised; accessibility page: figure text no smaller than the caption's, high contrast, never colour alone, alt text for figures |
| ACL, EMNLP, ARR | A4, 2.5 cm margins: 16.0 cm text width, 7.7 cm column (3.03 in), 0.6 cm gap; 11-pt body | caption 10-pt, below both figures and tables, in the form "Figure 1: ..."; figures and tables at least one column wide; vector PDF or EPS preferred | every font embedded (check `pdffonts`, all "emb" yes); text in figures at the body size where possible, and abuse of font size in figures can be desk-rejected; grayscale readability strongly encouraged, colour must not be the only cue |
| CVPR 2027 (also ICCV, 3DV kit) | two columns, 3.25 in wide (guide text), 5/16 in gap; style file text width 6.875 in; 10-pt body | caption 9-pt, figure caption below, table caption above; figure fonts sized to match the body text; line weights that print | every point resolvable in a printed copy; do not rely on colour alone (second cue) |
| AAAI-27 | two columns: 7.0 in text width, 0.375 in gap = 3.31 in column; 9 in high | caption 10-pt roman, below the figure and below the table; figure width a little under the column (kit example 0.9 of the column); crop outside LaTeX, no clipping in the include command | text in a figure at least 9 pt; every font embedded, no Type 3 even in figures; figure files PDF, PNG or JPEG only (no EPS or PS); no pgfplots in the source |
| ACM sigconf | 8.5 by 11 in, 7.0 in text width (504 pt), 2 pc gap = about 3.32 in column | caption rules not read | no figure-text rule read |
| TMLR | one column, 6.5 in by 9 in | same sample instructions as NeurIPS and ICLR | none stated |
| JMLR | Times body, margins of 1.25 in | caption under the figure; quarter-inch margin round figure and caption | every piece of text inside an illustration, labels and captions included, at least 9 pt |
| IEEE journals (page modified 25 Feb 2025) | 3.5 in (88.9 mm) column, 7.16 in (182 mm) double | avoid less than one column wide | vector PS, EPS or PDF; raster colour or grey above 300 dpi; black-and-white line art above 600 dpi |

Notes:

- ICLR 2027 and ICML 2027 pages were live on the date above, but pages for other years' kits may differ; use the kit of the year being submitted to.
- Where a venue states no minimum, use 7 pt at final width (`house-style.md`).

## Effective text size of the presets

The PDF is included at the venue width, so its text scales by venue width divided by preset width (3.5 in for `paper-single`, 7.16 in for `paper-double`). The saved width differs slightly because of the tight bounding box, so read these as approximate.

| Target width | In | Preset | Ticks / labels after scaling (pt) | Against the venue rule |
|---|---|---|---|---|
| ICML or CVPR column | 3.25 | `paper-single` | 7.4 / 8.4 | below 9 pt (ICML: not under caption size; CVPR: body is 10 pt) |
| ICML full width | 6.75 | `paper-double` | 8.5 / 9.4 | ticks a little under the 9-pt caption |
| CVPR full width | 6.875 | `paper-double` | 8.6 / 9.6 | under the 10-pt body |
| AAAI column | 3.31 | `paper-single` | 7.6 / 8.5 | under the 9-pt minimum |
| AAAI full width | 7.0 | `paper-double` | 8.8 / 9.8 | ticks under the 9-pt minimum |
| ACL column | 3.03 | `paper-single` | 6.9 / 7.8 | under the 11-pt body and under 7 pt |
| ACL full width | 6.30 | `paper-double` | 7.9 / 8.8 | under the 11-pt body |
| TMLR | 6.5 | `paper-double` | 8.2 / 9.1 | no rule stated |
| NeurIPS or ICLR text width | 5.5 | `paper-double` | 6.9 / 7.7 | ticks just under 7 pt; no rule stated |
| IEEE column or double | 3.5 or 7.16 | either | 8 to 9 / 9 to 10 | no rule stated |
| Nature single column | 3.5 (89 mm) | `paper-single` | 8 / 9 | above Nature's 7-pt maximum |

The JSON spec cannot change these; only the Python route can (raise `plt.rcParams` after `apply_style`, or size the figure yourself).

## Journals and publishers

| Publisher | Widths | Text and lines | Formats and files |
|---|---|---|---|
| Nature (final files, as asked after acceptance in principle) | 89 mm single, 183 mm double, 120 to 136 mm for a column and a half; page depth 247 mm | sans-serif, Helvetica or Arial, one font through all figures; panel letters 8-pt bold, upright, lowercase; other text 5 to 7 pt; strokes 0.25 to 1 pt at final size; avoid text over shaded areas | vector for graphs (AI, PostScript, EPS or PDF), not rasterised or outlined; embedded fonts, TrueType 2 or 42 (`pdf.fonttype` 42 for matplotlib), not TrueType 3; photographs at least 300 dpi, 450 dpi or more recommended for online proofs; RGB; Extended Data: RGB, at most 300 ppi, at most 10 MB, JPEG preferred |
| PLOS (Computational Biology page; check the journal) | width 6.68 to 19.05 cm (789 to 2250 px at 300 dpi), height at most 22.23 cm | Arial, Times or Symbol, 8 to 12 pt; no title or caption inside the figure file | TIFF or EPS; 300 to 600 dpi; under 10 MB; RGB 8-bit or grayscale; all panels on one page in one file |
| Elsevier (general artwork rules; journal guide overrides) | 90 mm single, 140 mm column and a half, 190 mm double; 30 mm minimum | 7 pt for normal text, not under 6 pt for sub- and superscripts (a rule of thumb) | TIFF, EPS or PDF recommended, JPEG and Office files accepted; RGB; 300 dpi halftone, 500 combination, 1000 line art |

## Not rechecked

- Science and Science Advances, Cell Press, ACS, BMC and other Springer Nature journals: the live pages could not be read on 25 November 2026 (Cell Press answered with a bot-protection block; the Science pages did not load). Do not reuse the numbers above for them; open the journal's own figure page for the exact article type and stage.
- Widths and fonts of a venue's camera-ready kit can differ from its submission kit; use the kit for the stage you are at.

## Checks before submitting

1. Measure the placed figure's width in the compiled PDF and compare it with the venue width above.
2. Zoom the PDF to print size and read the smallest label.
3. Run `pdffonts` on the compiled paper and on each figure PDF: every font embedded, none Type 3 where the venue forbids it.
4. Look at the paper in greyscale.
5. Check the file type the venue accepts (AAAI: no EPS; PLOS: TIFF or EPS only).
6. Confirm the caption position (below for figures at all of these; above for tables except ACL and AAAI, where tables are captioned below).
