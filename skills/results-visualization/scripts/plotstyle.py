#!/usr/bin/env python3
"""Paper-style result charts: one house style, consistent method encodings, honest-axis warnings.

Python use:
    import plotstyle as ps
    ps.apply_style("paper-double")                      # or "paper-single", "notebook", "slide"
    fig, warnings = ps.method_lines(panels, highlight="Ours")
    ps.save(fig, "out/accuracy")                         # out/accuracy.pdf and out/accuracy.png

Command line (renders a JSON spec; see references/spec-format.md):
    python plotstyle.py render spec.json --out out/fig1 [--preset paper-double] [--no-tex]

Needs matplotlib and numpy (for example `uv run --with matplotlib --with numpy python plotstyle.py ...`).
Every helper returns (figure, warnings); warnings are things a reader could misread, to fix or state in the caption.
"""

from __future__ import annotations

import argparse
from collections.abc import Sequence
import csv
import json
import shutil
import subprocess
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.font_manager import FontProperties  # noqa: E402
from matplotlib.ticker import FuncFormatter  # noqa: E402
import numpy as np  # noqa: E402

PRESETS = {
    "paper-single": {"width": 3.5, "tick": 8, "label": 9, "title": 9.5},
    "paper-double": {"width": 7.16, "tick": 9, "label": 10, "title": 11},
    "notebook": {"width": 12.0, "tick": 18, "label": 20, "title": 22},
    "slide": {"width": 10.0, "tick": 16, "label": 18, "title": 20},
}
MARKERS = ["s", "o", "^", "v", "P", "X", "<", ">"]
LINESTYLES = ["-", "--", "-.", ":"]
OKABE_ITO = ["#0072b2", "#d55e00", "#009e73", "#cc79a7", "#56b4e9", "#e69f00", "#000000", "#7f7f7f"]
DEEP = ["#4c72b0", "#dd8452", "#55a868", "#c44e52", "#8172b3", "#937860", "#da8bc3", "#8c8c8c", "#ccb974", "#64b5cd"]
PALETTES = {"okabe-ito": OKABE_ITO, "deep": DEEP}
HIGHLIGHT_COLOR = "#d55e00"
BUBBLE_ALPHA = 0.7
HIGHLIGHT_MARKER = "D"
CONFUSION_CMAP = "PuRd"
ZOOM_SHARE = 0.20
KNOWN_SUFFIXES = {".pdf", ".png", ".svg", ".eps"}

_STATE = {"preset": "paper-double", "tex": False}


def tex_available() -> bool:
    """True when matplotlib's usetex can render: latex, dvipng for PNG output, and the type1cm and type1ec
    (cm-super) packages its preamble loads. A partial install such as BasicTeX has latex without cm-super."""
    return (bool(shutil.which("latex")) and bool(shutil.which("dvipng"))
            and _has_tex_package("type1cm") and _has_tex_package("type1ec"))


def apply_style(preset: str = "paper-double", tex: bool | None = None) -> dict:
    """Computer Modern Sans words, bold labels and titles, light grid, black frame. LaTeX text when usable (or forced)."""
    if not isinstance(preset, str) or preset not in PRESETS:
        raise ValueError(f"unknown preset {preset!r}; choose from {', '.join(PRESETS)}")
    p = PRESETS[preset]
    use_tex = tex_available() if tex is None else tex
    matplotlib.rcParams.update(matplotlib.rcParamsDefault)
    matplotlib.use("Agg")
    plt.rcParams.update({
        "text.usetex": use_tex,
        "font.family": "sans-serif",
        "font.sans-serif": ["Computer Modern Sans Serif", "CMU Sans Serif", "DejaVu Sans"],
        "mathtext.fontset": "cm",
        "font.size": p["tick"],
        "axes.labelsize": p["label"],
        "axes.titlesize": p["title"],
        "axes.labelweight": "bold",
        "axes.titleweight": "bold",
        "xtick.labelsize": p["tick"],
        "ytick.labelsize": p["tick"],
        "legend.fontsize": p["tick"],
        "axes.edgecolor": "black",
        "axes.linewidth": 0.9,
        "axes.grid": True,
        "grid.alpha": 0.3,
        "grid.linewidth": 0.6,
        "lines.linewidth": 2.0 if p["width"] > 6 else 1.4,
        "lines.markersize": 6 if p["width"] > 6 else 4,
        "legend.frameon": True,
        "legend.framealpha": 0.9,
        "savefig.bbox": "tight",
        "savefig.dpi": 300,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    })
    euro = r"\euro{}" if use_tex and _has_tex_package("eurosym") else r"\texteuro{}"
    if use_tex:
        plt.rcParams["text.latex.preamble"] = r"\usepackage{textcomp}" + (
            r"\usepackage{eurosym}" if euro == r"\euro{}" else "")
    _STATE.update(preset=preset, tex=use_tex, euro=euro)
    return dict(p, tex=use_tex)


def _has_tex_package(name: str) -> bool:
    kpse = shutil.which("kpsewhich")
    if not kpse:
        return False
    found = subprocess.run([kpse, f"{name}.sty"], capture_output=True, text=True)
    return bool(found.stdout.strip())


TEX_ESCAPES = {
    "\\": r"\textbackslash{}",
    "{": r"\{",
    "}": r"\}",
    "%": r"\%",
    "&": r"\&",
    "#": r"\#",
    "_": r"\_",
    "^": r"\textasciicircum{}",
    "~": r"\textasciitilde{}",
    "°": r"\textdegree{}",
}


def _find_math_end(text: str, start: int) -> int | None:
    nxt = start + 1
    if nxt >= len(text) or text[nxt].isspace() or text[nxt] in ")]}.;:,/":
        return None
    j = nxt
    while j < len(text):
        if text[j] == "\\" and j + 1 < len(text) and text[j + 1] == "$":
            j += 2
            continue
        if text[j] == "$":
            body = text[nxt:j]
            if body and not body[-1].isspace() and body[-1] not in "([{/":
                if not (j + 1 < len(text) and text[j + 1].isdigit()):
                    return j
            return None
        j += 1
    return None


def _tex_escape(text: str) -> str:
    """Escape LaTeX specials outside matched $...$ math spans, preserving \\$ and escaping literal $."""
    escapes = dict(TEX_ESCAPES, **{"€": _STATE.get("euro", r"\texteuro{}")})
    out: list[str] = []
    i, n = 0, len(text)
    while i < n:
        if text[i:i + 2] == r"\$":
            out.append(r"\$")
            i += 2
            continue
        if text[i] == "$":
            end = _find_math_end(text, i)
            if end is not None:
                out.append(text[i:end + 1])
                i = end + 1
            else:
                out.append(r"\$")
                i += 1
            continue
        out.append(escapes.get(text[i], text[i]))
        i += 1
    return "".join(out)


def bold(text) -> str:
    """Bold label text in either mode (LaTeX ignores fontweight, so it needs \\textbf)."""
    if text is None or text == "":
        return ""
    text = str(text)
    if _STATE["tex"]:
        return r"\textbf{" + _tex_escape(text) + "}"
    return text


def plain(text) -> str:
    """Tick and legend text, escaped for LaTeX when it is on."""
    if text is None or text == "":
        return ""
    text = str(text)
    if _STATE["tex"]:
        return _tex_escape(text)
    return text


def _thousands(ax) -> None:
    """Thousands separators on the value axis once values reach 1,000, matching the value labels. Under LaTeX the
    numbers stay in maths mode, so they keep the Computer Modern digits of every other axis."""
    if max(abs(v) for v in ax.get_ylim()) >= 1000:
        tex = _STATE["tex"]
        ax.yaxis.set_major_formatter(FuncFormatter(
            lambda v, _: f"${v:,.0f}$".replace(",", "{,}") if tex else f"{v:,.0f}"))


def _require_seq(val, name: str):
    if isinstance(val, (str, bytes, bytearray, dict)) or not isinstance(val, (Sequence, np.ndarray)) or (
            isinstance(val, np.ndarray) and val.ndim == 0):
        raise ValueError(f"{name} must be a sequence, got {type(val).__name__}")
    return val


def _require_dict(val, name: str) -> dict:
    if not isinstance(val, dict):
        raise ValueError(f"{name} must be a mapping, got {type(val).__name__}")
    return val


def _require_panels(items, name: str = "panels"):
    items = _require_seq(items, name)
    if len(items) == 0:
        raise ValueError(f"{name} must not be empty")
    for i, item in enumerate(items):
        if not isinstance(item, dict):
            raise ValueError(f"{name}[{i}] must be a mapping, got {type(item).__name__}")
    return items


def _parse_bounds(raw, name: str, where: str) -> tuple[float, float]:
    seq = _require_seq(raw, f"{where} {name}")
    if len(seq) != 2 or any(isinstance(v, bool) or not isinstance(v, (int, float, np.number)) or not np.isfinite(v)
                            for v in seq):
        raise ValueError(f"{where}: {name} must be a pair of finite numbers, got {raw!r}")
    return float(seq[0]), float(seq[1])


def _values(vals) -> np.ndarray:
    """Numbers as floats. None (JSON null) and NaN are missing values: lines and bars draw a gap there."""
    vals = _require_seq(vals, "series values")
    if any(isinstance(v, bool) for v in vals):
        raise ValueError("series values must be numbers, not booleans")
    arr = np.array([np.nan if v is None else v for v in vals], dtype=float)
    if arr.ndim != 1:
        raise ValueError(f"series values must be 1-D, got shape {arr.shape}")
    return arr


def _gap_warning(where: str, name: str, y: np.ndarray) -> str | None:
    gaps = int(np.isnan(y).sum())
    return f"{where}, {name}: {gaps} missing value(s) drawn as a gap; say so in the caption" if gaps else None


def _label_decimals(values: list[float]) -> int:
    """One number of decimals for every value label in a panel, so 21 does not sit beside 22.8 like a typo:
    whole numbers get none, values of 100 or more none, smaller values three significant digits of the largest."""
    top = max((abs(v) for v in values), default=0.0)
    if top == 0 or top >= 100 or all(float(v).is_integer() for v in values):
        return 0
    return max(0, 2 - int(np.floor(np.log10(top))))


def figsize(panels: int = 1, aspect: float = 0.42) -> tuple[float, float]:
    """Preset width split across panels; height follows the aspect of one panel row."""
    w = PRESETS[_STATE["preset"]]["width"]
    return w, max(w * aspect, 1.6) if panels > 1 else max(w * aspect * 1.2, 1.6)


def _resolve_palette(palette: str | Sequence[str] = "okabe-ito") -> list[str]:
    if isinstance(palette, str):
        if palette not in PALETTES:
            raise ValueError(f"unknown palette {palette!r}; choose from {', '.join(PALETTES)}")
        return list(PALETTES[palette])
    if not isinstance(palette, (Sequence, np.ndarray)) or isinstance(palette, (bytes, bytearray)):
        raise ValueError(f"palette must be a palette name or sequence of color strings, got {type(palette).__name__}")
    colors = list(palette)
    if not colors or not all(isinstance(c, str) and c for c in colors):
        raise ValueError("palette must contain at least one color string")
    return colors


def series_styles(names: list[str], highlight: str | None = None,
                  palette: str | Sequence[str] = "okabe-ito") -> dict[str, dict]:
    """One fixed look per method, so a method looks the same in every panel and every figure of a paper.
    The highlighted method (usually the proposed one) gets a solid, slightly bolder vermillion line with diamonds,
    drawn on top; baselines stay quieter with non-solid styles first."""
    colors = _resolve_palette(palette)
    if isinstance(palette, str):
        base_colors = [c for idx, c in enumerate(colors) if idx != 1]
    else:
        base_colors = [c for c in colors if c.lower() != HIGHLIGHT_COLOR.lower()] or colors
    baseline_linestyles = [ls for ls in LINESTYLES if ls != "-"] + ["-"]
    styles, k = {}, 0
    for name in names:
        if name == highlight:
            styles[name] = {"color": HIGHLIGHT_COLOR, "marker": HIGHLIGHT_MARKER, "linestyle": "-",
                            "linewidth": 2.0, "zorder": 5}
            continue
        styles[name] = {"color": base_colors[k % len(base_colors)], "marker": MARKERS[k % len(MARKERS)],
                        "linestyle": baseline_linestyles[k % len(baseline_linestyles)], "linewidth": 1.4, "zorder": 3}
        k += 1
    return styles


def zoom_warning(values, ylim, where: str) -> str | None:
    """A y-axis cut to a sliver of its scale makes a small gap look large; the caption must say so."""
    lo, hi = ylim
    top = max(abs(hi), abs(lo), 1e-12)
    if lo > 0 and (hi - lo) / top < ZOOM_SHARE - 1e-12:
        spread = max(values) - min(values)
        return (f"{where}: y-axis spans {lo:g} to {hi:g} ({(hi - lo) / top:.1%} of its top value); the largest gap "
                f"shown is {spread:.4g}. State the range in the caption or add a full-scale inset.")
    return None


def _letter(i: int, title) -> str:
    if title is None or title == "":
        return ""
    title = str(title)
    return title if title.lstrip().startswith("(") else f"({chr(97 + i)}) {title}"


def _panel_yerr(panel: dict, where: str) -> dict:
    if "yerr" in panel and "band" in panel:
        raise ValueError(f"{where}: specify either 'yerr' or 'band', not both")
    raw = panel.get("yerr") if "yerr" in panel else panel.get("band")
    if raw is None:
        return {}
    if not isinstance(raw, dict):
        raise ValueError(f"{where}: yerr must be a mapping from series name to values")
    return raw


def _parse_yerr(raw, n: int, where: str) -> np.ndarray:
    if not isinstance(raw, (list, tuple, np.ndarray)) or (isinstance(raw, np.ndarray) and raw.ndim == 0):
        raise ValueError(f"{where}: yerr must be a sequence of numbers, got {type(raw).__name__}")
    if len(raw) == 2 and all(isinstance(row, (list, tuple, np.ndarray)) for row in raw):
        lo, hi = _values(raw[0]), _values(raw[1])
        if lo.ndim != 1 or hi.ndim != 1 or len(lo) != n or len(hi) != n:
            raise ValueError(f"{where}: asymmetric yerr rows ({len(lo)}, {len(hi)}) do not match {n} points")
        err = np.vstack([lo, hi])
    else:
        err = _values(raw)
        if err.ndim != 1 or len(err) != n:
            raise ValueError(f"{where}: {err.size if err.ndim == 1 else err.shape} yerr values for {n} points")
    if np.isinf(err).any():
        raise ValueError(f"{where}: yerr values must be finite")
    finite = err[~np.isnan(err)]
    if finite.size and (finite < 0).any():
        raise ValueError(f"{where}: yerr values must be non-negative")
    return err


def _is_numeric_sequence(seq) -> bool:
    return len(seq) > 0 and all(isinstance(v, (int, float, np.number)) and not isinstance(v, bool) for v in seq)


def _place_top_legend(fig, axes_row, order: Sequence[str] | None = None) -> None:
    """One shared legend above the panels, wrapped to the figure width and clearing panel titles."""
    handles = {}
    for ax in axes_row:
        for handle, label in zip(*ax.get_legend_handles_labels()):
            handles.setdefault(label, handle)
    if not handles:
        fig.tight_layout()
        return
    if order is not None:
        ordered = {label: handles[label] for label in order if label in handles}
        for label, handle in handles.items():
            ordered.setdefault(label, handle)
        handles = ordered
    max_cols = max(1, int(fig.get_figwidth() // 1.4))
    ncol = min(len(handles), max_cols)
    leg = fig.legend(list(handles.values()), list(handles), loc="upper center", ncol=ncol, frameon=False,
                     bbox_to_anchor=(0.5, 1.0))
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    while ncol > 1 and leg.get_window_extent(renderer).width > fig.bbox.width:
        leg.remove()
        ncol -= 1
        leg = fig.legend(list(handles.values()), list(handles), loc="upper center", ncol=ncol, frameon=False,
                         bbox_to_anchor=(0.5, 1.0))
        fig.canvas.draw()
        renderer = fig.canvas.get_renderer()
    leg_h_in = leg.get_window_extent(renderer).height / fig.dpi
    gap_in = 0.06
    extra_h = max(0.0, leg_h_in + gap_in - 0.10 * fig.get_figheight())
    if extra_h > 0:
        fig.set_size_inches(fig.get_figwidth(), fig.get_figheight() + extra_h)
    top_rect = max(0.35, 1.0 - (leg_h_in + gap_in) / fig.get_figheight())
    fig.tight_layout(rect=(0, 0, 1, top_rect))


def method_lines(panels: list[dict], highlight: str | None = None, legend: str | None = None,
                 palette: str | Sequence[str] = "okabe-ito", mark_gaps: bool = True):
    """Side-by-side line panels comparing methods over a shared x (rounds, clients, ratio...).
    Each panel: {"title", "x", "series": {name: values}, "xlabel", "ylabel", optional "yerr"/"band", "ylim", "xlim"}.
    Multi-panel figures default to one shared top legend ("top"); single-panel figures default to "best".
    When mark_gaps is True, missing values keep the line broken and add a light vertical dotted cue."""
    _require_panels(panels)
    if legend is not None and (not isinstance(legend, str) or not legend):
        raise ValueError(f"legend must be a non-empty string or None, got {legend!r}")
    if not isinstance(mark_gaps, bool):
        raise ValueError(f"mark_gaps must be a boolean, got {type(mark_gaps).__name__}")
    effective_legend = ("top" if len(panels) > 1 else "best") if legend is None else legend
    for i, p in enumerate(panels):
        _require_dict(p["series"], f"panel {i + 1} series")
    names = list(dict.fromkeys(n for p in panels for n in p["series"]))
    if highlight and highlight in names:
        names = [n for n in names if n != highlight] + [highlight]
    styles = series_styles(names, highlight, palette=palette)
    fig, axes = plt.subplots(1, len(panels), figsize=figsize(len(panels)), squeeze=False)
    warnings = []
    for i, (ax, panel) in enumerate(zip(axes[0], panels)):
        x = _require_seq(panel["x"], f"panel {i + 1} x")
        numeric_x = _is_numeric_sequence(x)
        if numeric_x and any(np.isinf(v) for v in x):
            raise ValueError(f"panel {i + 1}: x values must be finite")
        plot_x = x if numeric_x else [plain(str(v)) for v in x]
        yerr_map = _panel_yerr(panel, f"panel {i + 1}")
        unknown_err = [k for k in yerr_map if k not in panel["series"]]
        if unknown_err:
            raise ValueError(f"panel {i + 1}: yerr names unknown series {unknown_err}")
        values = []
        data_lines = []
        gap_positions: dict[int, list[str]] = {}
        for name in names:
            if name not in panel["series"]:
                continue
            y = _values(panel["series"][name])
            if len(y) != len(x):
                raise ValueError(f"panel {i + 1}, {name}: {len(y)} values for {len(x)} x points")
            if np.isinf(y).any():
                raise ValueError(f"panel {i + 1}, {name}: values must be finite")
            gap = _gap_warning(f"panel {i + 1}", name, y)
            if gap:
                warnings.append(gap)
                for idx in np.flatnonzero(np.isnan(y)):
                    gap_positions.setdefault(int(idx), []).append(styles[name]["color"])
            values += [float(v) for v in y if not np.isnan(v)]
            (line,) = ax.plot(plot_x, y, label=plain(name), **styles[name])
            data_lines.append(line)
            if name in yerr_map:
                err = _parse_yerr(yerr_map[name], len(x), f"panel {i + 1}, {name}")
                lo_band, hi_band = (y - err[0], y + err[1]) if err.ndim == 2 else (y - err, y + err)
                ax.fill_between(plot_x, lo_band, hi_band, color=styles[name]["color"], alpha=0.18,
                                linewidth=0, zorder=styles[name]["zorder"] - 1)
        ax.set_xlabel(bold(panel.get("xlabel", "")))
        ax.set_ylabel(bold(panel.get("ylabel", "")))
        if panel.get("title"):
            ax.set_title(bold(_letter(i, panel["title"]) if len(panels) > 1 else panel["title"]), pad=8)
        if panel.get("xlim") is not None:
            ax.set_xlim(*_parse_bounds(panel["xlim"], "xlim", f"panel {i + 1}"))
        elif numeric_x:
            finite_x = [float(v) for v in x if np.isfinite(v)]
            if finite_x and min(finite_x) != max(finite_x):
                ax.set_xlim(min(finite_x), max(finite_x))
        if panel.get("ylim") is not None:
            ax.set_ylim(*_parse_bounds(panel["ylim"], "ylim", f"panel {i + 1}"))
        elif values and 0 <= min(values) and max(values) <= 1 < ax.get_ylim()[1]:
            ax.set_ylim(top=1.0)
            for line in data_lines:
                line.set_clip_on(False)
        if mark_gaps and gap_positions:
            gap_size = max(6.0, float(PRESETS[_STATE["preset"]]["tick"]) - 1.5)
            for idx, colors_at_idx in sorted(gap_positions.items()):
                if numeric_x and not np.isfinite(x[idx]):
                    continue
                cue_color = colors_at_idx[0] if len(colors_at_idx) == 1 else "#666666"
                ax.axvline(plot_x[idx], color=cue_color, linestyle=":", linewidth=0.9,
                           alpha=0.65, zorder=1, label="_nolegend_")
                if idx == 0:
                    ha, dx = "left", 2
                elif idx == len(x) - 1:
                    ha, dx = "right", -2
                else:
                    ha, dx = "center", 0
                ax.annotate(
                    plain("NA"),
                    xy=(plot_x[idx], 0.98),
                    xycoords=("data", "axes fraction"),
                    xytext=(dx, -2),
                    textcoords="offset points",
                    ha=ha,
                    va="top",
                    fontsize=gap_size,
                    color=cue_color,
                    alpha=0.85,
                    zorder=2,
                    clip_on=True,
                    bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.75, "pad": 1.0},
                )
        if effective_legend != "top" and ax.get_legend_handles_labels()[0]:
            ax.legend(loc=effective_legend)
        w = zoom_warning(values, ax.get_ylim(), f"panel {i + 1}") if values else None
        if w:
            warnings.append(w)
    if effective_legend == "top":
        _place_top_legend(fig, axes[0], order=[plain(n) for n in names])
    else:
        fig.tight_layout()
    return fig, warnings


def stacked_bars(panels: list[dict], legend: str = "best", hatch: bool = False,
                 palette: str | Sequence[str] = "okabe-ito"):
    """Bars per category; a panel with several parts stacks them (a cost or time breakdown).
    Each panel: {"title", "categories", "parts": {name: values}, "xlabel", "ylabel"}."""
    _require_panels(panels)
    colors = _resolve_palette(palette)
    stack_hatches = ["///", *HATCHES]
    fig, axes = plt.subplots(1, len(panels), figsize=figsize(len(panels)), squeeze=False)
    warnings = []
    for i, (ax, panel) in enumerate(zip(axes[0], panels)):
        cats = [str(c) for c in _require_seq(panel["categories"], f"panel {i + 1} categories")]
        parts = _require_dict(panel["parts"], f"panel {i + 1} parts")
        x = np.arange(len(cats))
        bottom = np.zeros(len(cats))
        for k, (name, vals) in enumerate(parts.items()):
            vals = _values(vals)
            if np.isnan(vals).any():
                raise ValueError(f"panel {i + 1}, {name}: missing value; a stack needs every part, so plot the "
                                 "parts as grouped bars or get the value from the source")
            if np.isinf(vals).any():
                raise ValueError(f"panel {i + 1}, {name}: values must be finite")
            if len(vals) != len(cats):
                raise ValueError(f"panel {i + 1}, {name}: {len(vals)} values for {len(cats)} categories")
            if (vals < 0).any():
                raise ValueError(f"panel {i + 1}, {name}: negative values cannot stack; use grouped bars")
            ax.bar(x, vals, width=0.6, bottom=bottom, label=plain(name), color=colors[k % len(colors)],
                   hatch=stack_hatches[k % len(stack_hatches)] if hatch else None,
                   edgecolor="black" if hatch else "white",
                   linewidth=0.6)
            bottom += vals
        ax.set_xticks(x, [plain(c) for c in cats])
        ax.set_xlabel(bold(panel.get("xlabel", "")))
        ax.set_ylabel(bold(panel.get("ylabel", "")))
        ax.grid(True, axis="y", linestyle="--", linewidth=0.5)
        ax.grid(False, axis="x")
        ax.set_axisbelow(True)
        if panel.get("title"):
            ax.set_title(bold(_letter(i, panel["title"]) if len(panels) > 1 else panel["title"]))
        if ax.get_legend_handles_labels()[0]:
            ax.legend(loc=legend)
        _thousands(ax)
        if ax.get_ylim()[0] != 0:
            warnings.append(f"panel {i + 1}: bars must start at zero")
    fig.tight_layout()
    return fig, warnings


HATCHES = ["..", "xx", "\\\\", "++", "oo", "--"]


def grouped_bars(panels: list[dict], highlight: str | None = None, value_labels: bool = False,
                 hatch: bool = False, palette: str | Sequence[str] = "okabe-ito"):
    """Methods side by side within each category (window, dataset, setting), one panel per metric.
    Each panel: {"title", "categories" (or "x"), "series": {method: values}, "xlabel", "ylabel", optional "yerr"/"band"}.
    A method keeps its colour in every panel; the highlighted method is vermillion. hatch=True adds a pattern per
    method (diagonal for the highlighted one) for figures that may be printed in greyscale.
    One legend serves the whole figure."""
    _require_panels(panels)
    for i, p in enumerate(panels):
        _require_dict(p["series"], f"panel {i + 1} series")
    names = list(dict.fromkeys(n for p in panels for n in p["series"]))
    styles = series_styles(names, highlight, palette=palette)
    patterns, k = {}, 0
    for name in names:
        if not hatch:
            patterns[name] = None
        elif name == highlight:
            patterns[name] = "///"
        else:
            patterns[name], k = HATCHES[k % len(HATCHES)], k + 1
    fig, axes = plt.subplots(1, len(panels), figsize=figsize(len(panels)), squeeze=False)
    warnings = []
    for i, (ax, panel) in enumerate(zip(axes[0], panels)):
        cats = [str(c) for c in _require_seq(panel.get("categories", panel.get("x", [])), f"panel {i + 1} categories")]
        present = [n for n in names if n in panel["series"]]
        series = {n: _values(panel["series"][n]) for n in present}
        yerr_map = _panel_yerr(panel, f"panel {i + 1}")
        unknown_err = [n for n in yerr_map if n not in panel["series"]]
        if unknown_err:
            raise ValueError(f"panel {i + 1}: yerr names unknown series {unknown_err}")
        for name, vals in series.items():
            if np.isinf(vals).any():
                raise ValueError(f"panel {i + 1}, {name}: values must be finite")
        finite = [float(v) for y in series.values() for v in y if not np.isnan(v)]
        decimals = _label_decimals(finite)
        width = 0.8 / max(len(present), 1)
        x = np.arange(len(cats))
        for j, name in enumerate(present):
            vals = series[name]
            if len(vals) != len(cats):
                raise ValueError(f"panel {i + 1}, {name}: {len(vals)} values for {len(cats)} categories")
            gap = _gap_warning(f"panel {i + 1}", name, vals)
            if gap:
                warnings.append(gap)
            err = _parse_yerr(yerr_map[name], len(cats), f"panel {i + 1}, {name}") if name in yerr_map else None
            bar_kwargs = {"yerr": err, "capsize": 3,
                          "error_kw": {"elinewidth": 0.9, "ecolor": "black", "capthick": 0.9}} if err is not None else {}
            bars = ax.bar(x + (j - (len(present) - 1) / 2) * width, vals, width=width, label=plain(name),
                          color=styles[name]["color"], hatch=patterns[name],
                          edgecolor="black" if hatch else "white", linewidth=0.6,
                          zorder=3, **bar_kwargs)
            if value_labels:
                ax.bar_label(bars, labels=["" if np.isnan(v) else f"{v:,.{decimals}f}" for v in vals],
                             padding=2, rotation=90 if len(present) > 2 else 0,
                             fontsize=max(PRESETS[_STATE["preset"]]["tick"] - 1.5, 6))
        if value_labels:
            lo, hi = ax.get_ylim()
            pad = (hi - lo) * (0.18 if len(present) > 2 else 0.08)
            ax.set_ylim(lo - pad if lo < 0 else lo, hi + pad if hi > 0 else hi)
        _thousands(ax)
        ax.set_xticks(x, [plain(c) for c in cats])
        ax.set_xlabel(bold(panel.get("xlabel", "")))
        ax.set_ylabel(bold(panel.get("ylabel", "")))
        ax.grid(True, axis="y", linestyle="--", linewidth=0.5)
        ax.grid(False, axis="x")
        ax.set_axisbelow(True)
        if any(v < 0 for v in finite) or ax.get_ylim()[0] < 0:
            ax.axhline(0, color="black", linewidth=0.8, zorder=4)
        elif ax.get_ylim()[0] > 0:
            warnings.append(f"panel {i + 1}: bars must start at zero")
        if panel.get("title"):
            ax.set_title(bold(_letter(i, panel["title"]) if len(panels) > 1 else panel["title"]), pad=8)
    _place_top_legend(fig, axes[0])
    return fig, warnings


def confusion_grid(matrices: list[dict], color_by: str = "row-share"):
    """Confusion matrices side by side, counts written in every cell.
    color_by "row-share" shades each cell by its share of the true class, so a 9-sample class is as visible as a
    90,000-sample one; "count" shades by raw count (the majority class then dominates the colour).
    Each item: {"title", "labels", "matrix"}."""
    _require_panels(matrices, "matrices")
    if not isinstance(color_by, str) or color_by not in {"row-share", "count"}:
        raise ValueError("color_by is 'row-share' or 'count'")
    n = len(matrices)
    w = PRESETS[_STATE["preset"]]["width"]
    fig, axes = plt.subplots(1, n, figsize=(w, max(w / n * 0.9, 2.2)), squeeze=False)
    warnings = []
    for i, (ax, item) in enumerate(zip(axes[0], matrices)):
        labels = _require_seq(item["labels"], f"matrix {i + 1} labels")
        if len(labels) == 0:
            raise ValueError(f"matrix {i + 1}: labels must not be empty")
        m = np.asarray(item["matrix"], dtype=float)
        if m.shape != (len(labels), len(labels)):
            raise ValueError(f"matrix {i + 1}: shape {m.shape} does not match {len(labels)} labels")
        if not np.isfinite(m).all() or (m < 0).any():
            raise ValueError(f"matrix {i + 1}: entries must be finite and non-negative")
        rows = m.sum(axis=1, keepdims=True)
        shade = np.divide(m, rows, out=np.zeros_like(m), where=rows > 0) if color_by == "row-share" else m
        im = ax.imshow(shade, cmap=CONFUSION_CMAP, vmin=0, vmax=1 if color_by == "row-share" else None)
        cut = shade.max() * 0.6 if shade.max() else 1
        size = max(PRESETS[_STATE["preset"]]["tick"] - (2 if len(labels) > 5 else 0), 6)
        whole = bool(np.allclose(m, np.round(m)))
        for r in range(m.shape[0]):
            for c in range(m.shape[1]):
                cell = f"{m[r, c]:,.0f}" if whole else f"{m[r, c]:.2f}"
                ax.text(c, r, cell.replace(",", "{,}") if _STATE["tex"] else cell,
                        ha="center", va="center", fontsize=size, color="white" if shade[r, c] > cut else "black")
        label_texts = [plain(str(l)) for l in labels]
        ax.set_xticks(range(len(labels)), label_texts, fontsize=size)
        ax.set_yticks(range(len(labels)), label_texts, fontsize=size, rotation=0, va="center")
        ax.set_xlabel(bold("Predicted label"))
        ax.set_ylabel(bold("True label"))
        ax.grid(False)
        if item.get("title"):
            ax.set_title(bold(item["title"]), pad=8)
        bar = fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
        bar.ax.tick_params(labelsize=size)
        if color_by == "row-share":
            bar.set_label(plain("share of true class"), fontsize=size)
        if (rows == 0).any():
            warnings.append(f"matrix {i + 1}: a class has no true samples; its row is blank, not perfect")
        pos_rows = rows[rows > 0]
        if color_by == "count" and pos_rows.size and rows.max() > 50 * max(pos_rows.min(), 1):
            warnings.append(f"matrix {i + 1}: class sizes differ more than 50x; colour by count hides errors in "
                            "small classes (use row-share)")
    fig.tight_layout()
    return fig, warnings


def _format_key(v: float) -> str:
    if v >= 10 or float(v).is_integer():
        return f"{v:,.0f}"
    return f"{v:,.3g}"


def bubble_matrix(rows: list[str], cols: list, counts, xlabel: str, ylabel: str, scale: float | None = None,
                  palette: str | Sequence[str] = "okabe-ito"):
    """Count per (row, column) as bubble area, e.g. samples per class on each client. A size key is always drawn,
    because area alone cannot be read as a number."""
    rows = _require_seq(rows, "rows")
    cols = _require_seq(cols, "cols")
    if len(rows) == 0 or len(cols) == 0:
        raise ValueError("rows and cols must not be empty")
    counts = np.asarray(counts, dtype=float)
    if counts.shape != (len(rows), len(cols)):
        raise ValueError(f"counts shape {counts.shape} does not match {len(rows)} rows x {len(cols)} columns")
    if not np.isfinite(counts).all() or (counts < 0).any():
        raise ValueError("counts must be finite and non-negative")
    colors = _resolve_palette(palette)
    top = float(counts.max()) or 1.0
    if scale is not None:
        if isinstance(scale, bool) or not isinstance(scale, (int, float, np.number)) or not np.isfinite(scale) or scale <= 0:
            raise ValueError(f"scale must be a positive finite number, got {scale!r}")
    else:
        scale = 1500.0 / top
    w = PRESETS[_STATE["preset"]]["width"]
    fig, ax = plt.subplots(figsize=(w, max(w * 0.45, 2.0)))
    for j, name in enumerate(rows):
        ax.scatter(range(len(cols)), [j] * len(cols), s=counts[j] * scale, color=colors[j % len(colors)],
                   alpha=BUBBLE_ALPHA, edgecolors="black", linewidths=0.5)
    ax.set_xticks(range(len(cols)), [plain(str(c)) for c in cols])
    ax.set_yticks(range(len(rows)), [plain(str(r)) for r in rows])
    ax.set_xlim(-0.6, len(cols) - 0.4)
    ax.set_ylim(-0.6, len(rows) - 0.4)
    ax.grid(True, linestyle="-.", alpha=0.5, linewidth=0.7)
    ax.set_xlabel(bold(xlabel))
    ax.set_ylabel(bold(ylabel))
    keys = _nice_keys(top)
    handles = [ax.scatter([], [], s=v * scale, color="grey", alpha=0.5, edgecolors="black", linewidths=0.5)
               for v in keys]
    diameter_pt = float(np.sqrt(max(keys) * scale))
    legend_pt = FontProperties(size=plt.rcParams["legend.fontsize"]).get_size_in_points()
    spacing = max(1.4, 0.75 * diameter_pt / legend_pt)
    ax.legend(handles, [plain(_format_key(v)) for v in keys], title=plain("count"), loc="upper left",
              bbox_to_anchor=(1.01, 1.0), labelspacing=spacing, borderpad=0.9, handletextpad=1.5,
              frameon=False)
    fig.tight_layout()
    warnings = []
    if (counts == 0).any():
        warnings.append("some cells are zero and draw no bubble; say in the caption that empty means none")
    return fig, warnings


def _nice_keys(top: float) -> list[float]:
    mag = 10 ** np.floor(np.log10(top)) if top > 0 else 1
    first = np.floor(top / mag) * mag
    return [k for k in (first / 10, first / 2, first) if k > 0]


def _validate_dpi(dpi) -> int | float:
    if isinstance(dpi, bool) or not isinstance(dpi, (int, float, np.number)) or not np.isfinite(dpi) or dpi <= 0:
        raise ValueError(f"dpi must be a positive number, got {dpi!r}")
    return dpi


def save(fig, base: str | Path, formats=("pdf", "png"), dpi: int = 300) -> list[Path]:
    """Vector PDF for the paper, 300-dpi PNG for review and slides."""
    try:
        dpi = _validate_dpi(dpi)
        base = Path(base)
        stem = base.with_suffix("") if base.suffix.lower() in KNOWN_SUFFIXES else base
        stem.parent.mkdir(parents=True, exist_ok=True)
        out = []
        for fmt in formats:
            path = Path(f"{stem}.{fmt}")
            fig.savefig(path, dpi=dpi)
            out.append(path)
        return out
    finally:
        plt.close(fig)


MISSING_CELLS = {"", "na", "n/a", "nan", "null", "none"}


def _number(cell: str) -> float | int:
    if cell.lower() in MISSING_CELLS:
        return float("nan")
    try:
        return int(cell)
    except ValueError:
        return float(cell)


def _csv_columns(path: Path) -> dict[str, list]:
    """Columns of a CSV. A column whose cells are all numbers or empty is numeric; empty cells and NA are missing
    values (NaN), drawn as gaps. Any other column stays text."""
    with path.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        raise ValueError(f"{path}: no rows")
    out = {}
    for k in rows[0]:
        cells = [(r.get(k) or "").strip() for r in rows]
        if all(c.lower() in MISSING_CELLS for c in cells):
            out[k] = [float("nan")] * len(cells)
            continue
        try:
            out[k] = [_number(c) for c in cells]
        except ValueError:
            out[k] = cells
    return out


def _require_numeric_column(cols: dict[str, list], col: str, csv_name: str) -> list:
    if col not in cols:
        raise ValueError(f"{csv_name}: no column {col!r}; columns are {list(cols)}")
    text = [v for v in cols[col] if isinstance(v, str)]
    if text:
        raise ValueError(f"{csv_name}: column {col!r} is not numeric (for example {text[0]!r})")
    return cols[col]


def _resolve_panel(panel: dict, root: Path) -> dict:
    """A panel may name a CSV instead of inline numbers: {"csv": "file.csv", "x": "col", "series": ["c1", "c2"]}."""
    _require_dict(panel, "panel")
    if "csv" not in panel:
        return panel
    csv_name = panel["csv"]
    if not isinstance(csv_name, str) or not csv_name:
        raise ValueError(f"csv must be a non-empty path string, got {csv_name!r}")
    x_col = panel["x"]
    if not isinstance(x_col, str):
        raise ValueError(f"{csv_name}: x must be a column name string, got {type(x_col).__name__}")
    series_cols = _require_seq(panel["series"], f"{csv_name} series")
    if not all(isinstance(c, str) for c in series_cols):
        raise ValueError(f"{csv_name}: series must list column name strings")
    cols = _csv_columns(root / csv_name)
    missing = [c for c in [x_col, *series_cols] if c not in cols]
    if missing:
        raise ValueError(f"{csv_name}: no column {missing}; columns are {list(cols)}")
    series = {c: _require_numeric_column(cols, c, csv_name) for c in series_cols}
    yerr_spec = _panel_yerr(panel, csv_name)
    if yerr_spec:
        yerr = {
            name: _require_numeric_column(cols, src, csv_name) if isinstance(src, str) else src
            for name, src in yerr_spec.items()
        }
    else:
        yerr = {
            c: _require_numeric_column(cols, f"{c}_err", csv_name)
            for c in series_cols if f"{c}_err" in cols
        }
    resolved = {**{k: v for k, v in panel.items() if k not in {"csv", "x", "series", "yerr", "band"}},
                "x": cols[x_col], "series": series}
    if yerr:
        resolved["yerr"] = yerr
    return resolved


def _stack_panel(panel: dict, root: Path) -> dict:
    """A stacked panel read from a CSV: the x column gives the categories, the series columns the parts."""
    _require_dict(panel, "panel")
    if "csv" not in panel:
        return panel
    p = _resolve_panel(panel, root)
    return {**{k: v for k, v in p.items() if k not in {"x", "series", "yerr"}},
            "categories": p["x"], "parts": p["series"]}


def render(spec: dict, out: str | Path, root: Path | None = None) -> tuple[list[Path], list[str]]:
    root = root or Path(".")
    kind = spec["type"]
    palette = spec.get("palette", "okabe-ito")
    if "palette" in spec:
        _resolve_palette(palette)
    dpi = _validate_dpi(spec.get("dpi", 300))
    if kind == "lines":
        panels = _require_panels(spec["panels"])
        fig, warnings = method_lines([_resolve_panel(p, root) for p in panels], spec.get("highlight"),
                                     legend=spec.get("legend"), palette=palette,
                                     mark_gaps=spec.get("mark_gaps", True))
    elif kind == "stacked_bars":
        panels = _require_panels(spec["panels"])
        fig, warnings = stacked_bars([_stack_panel(p, root) for p in panels],
                                     hatch=spec.get("hatch", False), palette=palette)
    elif kind == "grouped_bars":
        panels = _require_panels(spec["panels"])
        fig, warnings = grouped_bars([_resolve_panel(p, root) for p in panels], spec.get("highlight"),
                                     spec.get("value_labels", False), spec.get("hatch", False), palette=palette)
    elif kind == "confusion":
        fig, warnings = confusion_grid(spec["matrices"], spec.get("color_by", "row-share"))
    elif kind == "bubbles":
        fig, warnings = bubble_matrix(spec["rows"], spec["cols"], spec["counts"], spec["xlabel"], spec["ylabel"],
                                      palette=palette)
    else:
        raise ValueError(f"unknown type {kind!r}: lines, grouped_bars, stacked_bars, confusion or bubbles")
    return save(fig, out, dpi=dpi), warnings


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("render", help="render a JSON chart spec to PDF and PNG")
    r.add_argument("spec")
    r.add_argument("--out", required=True, help="output path without extension")
    r.add_argument("--preset", default=None, choices=sorted(PRESETS))
    r.add_argument("--no-tex", action="store_true", help="skip LaTeX text even when it is installed")
    r.add_argument("--strict", action="store_true", help="exit 1 when there are checks to fix or state")
    args = ap.parse_args(argv)
    spec_path = Path(args.spec)
    try:
        spec = json.loads(spec_path.read_text(encoding="utf-8"))
        if not isinstance(spec, dict):
            raise ValueError("spec must be a JSON object")
        preset = args.preset if args.preset is not None else spec.get("preset", "paper-double")
        apply_style(preset, tex=False if args.no_tex else None)
        paths, warnings = render(spec, args.out, spec_path.parent)
    except KeyError as exc:
        print(f"error: the spec has no {exc} field", file=sys.stderr)
        return 2
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    for p in paths:
        print(f"wrote {p}")
    for w in warnings:
        print(f"check: {w}")
    return 1 if warnings and args.strict else 0


if __name__ == "__main__":
    sys.exit(main())
