import json
import sys
from pathlib import Path

import numpy as np
import pytest

SCRIPTS = Path(__file__).resolve().parents[2] / "skills" / "results-visualization" / "scripts"
sys.path.insert(0, str(SCRIPTS))
sys.dont_write_bytecode = True
import plotstyle as ps  # noqa: E402


@pytest.fixture(autouse=True)
def style():
    ps.apply_style("paper-double", tex=False)
    yield
    ps.plt.close("all")


def _line_props(ax):
    return {l.get_label(): (l.get_color(), l.get_marker(), l.get_linestyle()) for l in ax.get_lines()}


def test_a_method_looks_the_same_in_every_panel_even_when_series_order_differs():
    panels = [
        {"title": "A", "x": [1, 2], "series": {"Base": [0.5, 0.6], "Ours": [0.7, 0.8], "Other": [0.4, 0.5]}},
        {"title": "B", "x": [1, 2], "series": {"Other": [0.3, 0.4], "Ours": [0.6, 0.9], "Base": [0.2, 0.3]}},
    ]
    fig, _ = ps.method_lines(panels, highlight="Ours")
    left, right = (_line_props(ax) for ax in fig.axes)
    assert left == right
    assert left["Ours"][1] == ps.HIGHLIGHT_MARKER
    assert fig.axes[0].get_lines()[-1].get_label() == "Ours"


def test_baselines_differ_by_marker_not_only_by_colour():
    styles = ps.series_styles(["A", "B", "C", "Ours"], highlight="Ours")
    markers = [s["marker"] for s in styles.values()]
    assert len(set(markers)) == len(markers)
    assert all(s["color"] != ps.HIGHLIGHT_COLOR for n, s in styles.items() if n != "Ours")


def test_zoomed_axis_warns_and_full_scale_axis_does_not():
    narrow = [{"x": [1, 2, 3], "series": {"A": [0.998, 0.999, 0.9985], "B": [0.9992, 0.9995, 0.9999]}}]
    _, warnings = ps.method_lines(narrow)
    assert len(warnings) == 1 and "caption" in warnings[0]
    wide = [{"x": [1, 2, 3], "series": {"A": [0.6, 0.8, 0.9]}, "ylim": [0, 1]}]
    _, warnings = ps.method_lines(wide)
    assert warnings == []


def test_series_length_mismatch_is_an_error_not_a_silent_truncation():
    with pytest.raises(ValueError, match="2 values for 3 x points"):
        ps.method_lines([{"x": [1, 2, 3], "series": {"A": [0.1, 0.2]}}])


def test_stacked_parts_sit_on_top_of_each_other():
    fig, warnings = ps.stacked_bars([{"categories": ["x", "y"], "parts": {"p1": [2, 3], "p2": [5, 1]}}])
    ax = fig.axes[0]
    tops = sorted(round(r.get_y() + r.get_height(), 9) for r in ax.patches)
    assert tops == [2.0, 3.0, 4.0, 7.0]
    assert ax.get_ylim()[0] == 0 and warnings == []


def test_confusion_shading_makes_errors_in_a_small_class_visible():
    m = [[90000, 0], [5, 5]]
    fig, _ = ps.confusion_grid([{"labels": ["big", "small"], "matrix": m}])
    shade = fig.axes[0].images[0].get_array()
    assert shade[1, 0] == pytest.approx(0.5) and shade[0, 0] == pytest.approx(1.0)
    texts = {t.get_text() for t in fig.axes[0].texts}
    assert "90,000" in texts


def test_count_shading_on_imbalanced_classes_warns():
    _, warnings = ps.confusion_grid([{"labels": ["big", "small"], "matrix": [[90000, 0], [5, 5]]}], color_by="count")
    assert any("50x" in w for w in warnings)


def test_confusion_labels_must_match_matrix():
    with pytest.raises(ValueError, match="does not match 3 labels"):
        ps.confusion_grid([{"labels": ["a", "b", "c"], "matrix": [[1, 0], [0, 1]]}])


def test_bubble_area_is_proportional_to_count_and_has_a_size_key():
    counts = np.array([[100, 400], [0, 25]])
    fig, warnings = ps.bubble_matrix(["r1", "r2"], [0, 1], counts, "client", "class")
    ax = fig.axes[0]
    sizes = np.concatenate([c.get_sizes() for c in ax.collections])
    plotted = sizes[:4]
    assert plotted[1] / plotted[0] == pytest.approx(4.0)
    legend = ax.get_legend()
    assert legend is not None and legend.get_title().get_text() == "count"
    assert any("zero" in w for w in warnings)


@pytest.mark.parametrize("missing", ["latex", "dvipng", "type1cm", "type1ec"])
def test_partial_tex_install_falls_back_instead_of_crashing(monkeypatch, missing):
    monkeypatch.setattr(ps.shutil, "which", lambda name: None if name == missing else f"/bin/{name}")
    monkeypatch.setattr(ps, "_has_tex_package", lambda name: name != missing)
    assert ps.tex_available() is False


def test_full_tex_install_is_detected(monkeypatch):
    monkeypatch.setattr(ps.shutil, "which", lambda name: f"/bin/{name}")
    monkeypatch.setattr(ps, "_has_tex_package", lambda name: True)
    assert ps.tex_available() is True


def _narrow_spec(tmp_path):
    spec = {"type": "lines", "panels": [{"x": [1, 2], "series": {"A": [0.998, 0.999]}}]}
    (tmp_path / "spec.json").write_text(json.dumps(spec), encoding="utf-8")
    return ["render", str(tmp_path / "spec.json"), "--out", str(tmp_path / "fig"), "--no-tex"]


def test_cli_writes_files_and_succeeds_with_checks_unless_strict(tmp_path, capsys):
    argv = _narrow_spec(tmp_path)
    assert ps.main(argv) == 0
    assert "check:" in capsys.readouterr().out
    assert (tmp_path / "fig.pdf").stat().st_size > 0 and (tmp_path / "fig.png").stat().st_size > 0
    assert ps.main([*argv, "--strict"]) == 1


def test_cli_reads_series_from_csv(tmp_path):
    (tmp_path / "r.csv").write_text("n,A,Ours\n10,0.5,0.7\n20,0.6,0.9\n", encoding="utf-8")
    spec = {"type": "lines", "highlight": "Ours",
            "panels": [{"title": "t", "csv": "r.csv", "x": "n", "series": ["A", "Ours"], "ylim": [0, 1]}]}
    (tmp_path / "spec.json").write_text(json.dumps(spec), encoding="utf-8")
    assert ps.main(["render", str(tmp_path / "spec.json"), "--out", str(tmp_path / "fig"), "--no-tex", "--strict"]) == 0
    fig, _ = ps.method_lines([ps._resolve_panel(spec["panels"][0], tmp_path)], highlight="Ours")
    plotted = {l.get_label(): list(l.get_ydata()) for l in fig.axes[0].get_lines()}
    assert plotted == {"A": [0.5, 0.6], "Ours": [0.7, 0.9]}


def test_share_axis_stops_at_one_and_keeps_markers_whole():
    fig, _ = ps.method_lines([{"x": [1, 2, 3], "series": {"A": [0.90, 0.95, 1.0]}}])
    ax = fig.axes[0]
    assert ax.get_ylim()[1] == 1.0
    assert not ax.get_lines()[0].get_clip_on()
    fig, _ = ps.method_lines([{"x": [1, 2], "series": {"loss": [0.5, 1.4]}}])
    assert fig.axes[0].get_ylim()[1] > 1.4


def test_bubble_key_works_without_apply_style():
    import matplotlib
    matplotlib.rcParams.update(matplotlib.rcParamsDefault)
    fig, _ = ps.bubble_matrix(["a"], [0, 1], [[5, 50]], "x", "y")
    assert fig.axes[0].get_legend() is not None


def test_cli_names_a_missing_csv_column(tmp_path, capsys):
    (tmp_path / "r.csv").write_text("n,A\n1,2\n", encoding="utf-8")
    spec = {"type": "lines", "panels": [{"csv": "r.csv", "x": "n", "series": ["B"]}]}
    (tmp_path / "spec.json").write_text(json.dumps(spec), encoding="utf-8")
    code = ps.main(["render", str(tmp_path / "spec.json"), "--out", str(tmp_path / "fig"), "--no-tex"])
    assert code == 2
    assert "no column ['B']" in capsys.readouterr().err


def test_grouped_bars_keep_each_method_look_across_panels_and_start_at_zero():
    panels = [
        {"categories": ["w1", "w2"], "series": {"Base": [5, 4], "Ours": [3, 2]}},
        {"categories": ["w1", "w2"], "series": {"Ours": [9, 8], "Base": [7, 6]}},
    ]
    fig, warnings = ps.grouped_bars(panels, highlight="Ours", hatch=True)
    looks = []
    for ax in fig.axes:
        looks.append({c.get_label(): (c.patches[0].get_facecolor(), c.patches[0].get_hatch()) for c in ax.containers})
        assert ax.get_ylim()[0] == 0
    assert looks[0]["Ours"] == looks[1]["Ours"] and looks[0]["Base"] == looks[1]["Base"]
    assert looks[0]["Ours"][1] == "///" and looks[0]["Base"][1] not in (None, "///")
    assert warnings == []


def test_grouped_bars_default_to_okabe_ito_and_support_legacy_deep_palette():
    import matplotlib.colors as mc
    fig, _ = ps.grouped_bars([{"categories": ["w"], "series": {"Base": [1], "Ours": [2]}}], highlight="Ours")
    bars = {c.get_label(): c.patches[0] for c in fig.axes[0].containers}
    assert all(b.get_hatch() is None for b in bars.values())
    assert mc.to_hex(bars["Ours"].get_facecolor()) == ps.HIGHLIGHT_COLOR == "#d55e00"
    assert mc.to_hex(bars["Base"].get_facecolor()) == ps.OKABE_ITO[0]
    fig_deep, _ = ps.grouped_bars([{"categories": ["w"], "series": {"Base": [1], "Ours": [2]}}],
                                  highlight="Ours", palette="deep")
    bars_deep = {c.get_label(): c.patches[0] for c in fig_deep.axes[0].containers}
    assert mc.to_hex(bars_deep["Base"].get_facecolor()) == ps.DEEP[0]


def test_grouped_bars_with_negative_values_draw_a_zero_line_instead_of_warning():
    fig, warnings = ps.grouped_bars([{"categories": ["a", "b"], "series": {"delta": [-3, 2]}}])
    assert warnings == []
    assert any(l.get_ydata()[0] == 0 for l in fig.axes[0].get_lines())


def test_tex_escaping_leaves_math_alone():
    ps.apply_style("paper-double", tex=True)
    try:
        out = ps.plain(r"cost_total (50% of k€) at $\rho_1$")
        assert r"cost\_total" in out and r"50\%" in out and r"$\rho_1$" in out
        assert "€" not in out
    finally:
        ps.apply_style("paper-double", tex=False)


def test_missing_runs_are_gaps_with_a_caption_check_not_a_crash(tmp_path, capsys):
    fig, warnings = ps.method_lines([{"x": [1, 2, 3], "series": {"A": [0.5, None, 0.7], "B": [0.6, 0.7, 0.8]}}])
    a = next(l for l in fig.axes[0].get_lines() if l.get_label() == "A")
    assert np.isnan(a.get_ydata()[1]) and a.get_ydata()[2] == 0.7
    assert len(warnings) == 1 and "A: 1 missing value" in warnings[0]
    (tmp_path / "r.csv").write_text("round,A,B\n1,0.5,0.6\n2,,0.7\n3,0.7,NA\n", encoding="utf-8")
    spec = {"type": "lines", "panels": [{"csv": "r.csv", "x": "round", "series": ["A", "B"], "ylim": [0, 1]}]}
    (tmp_path / "spec.json").write_text(json.dumps(spec), encoding="utf-8")
    assert ps.main(["render", str(tmp_path / "spec.json"), "--out", str(tmp_path / "fig"), "--no-tex"]) == 0
    out = capsys.readouterr().out
    assert "A: 1 missing value" in out and "B: 1 missing value" in out


def test_a_csv_series_with_text_is_a_spec_error_not_a_categorical_axis(tmp_path, capsys):
    (tmp_path / "r.csv").write_text("n,A\n1,0.5\n2,0.6%\n", encoding="utf-8")
    spec = {"type": "lines", "panels": [{"csv": "r.csv", "x": "n", "series": ["A"]}]}
    (tmp_path / "spec.json").write_text(json.dumps(spec), encoding="utf-8")
    assert ps.main(["render", str(tmp_path / "spec.json"), "--out", str(tmp_path / "fig"), "--no-tex"]) == 2
    assert "'A' is not numeric" in capsys.readouterr().err


def test_a_stack_with_a_missing_part_is_refused():
    with pytest.raises(ValueError, match="a stack needs every part"):
        ps.stacked_bars([{"categories": ["x", "y"], "parts": {"p1": [2, None]}}])


def test_a_matrix_of_shares_shows_its_values_not_zeros():
    fig, _ = ps.confusion_grid([{"labels": ["a", "b"], "matrix": [[0.95, 0.05], [0.2, 0.8]]}])
    assert {t.get_text() for t in fig.axes[0].texts} == {"0.95", "0.05", "0.20", "0.80"}


def test_grouped_legend_lists_a_method_missing_from_the_first_panel():
    panels = [{"categories": ["w"], "series": {"A": [1], "Ours": [2]}},
              {"categories": ["w"], "series": {"A": [3], "B": [2], "Ours": [1]}}]
    fig, _ = ps.grouped_bars(panels, highlight="Ours")
    assert [t.get_text() for t in fig.legends[0].get_texts()] == ["A", "Ours", "B"]


def test_value_labels_in_a_panel_share_one_number_of_decimals():
    fig, _ = ps.grouped_bars([{"categories": ["a", "b"], "series": {"A": [21.0, 22.8], "B": [1.25, 3]}}],
                             value_labels=True)
    assert {t.get_text() for t in fig.axes[0].texts} == {"21.0", "22.8", "1.2", "3.0"}
    fig, _ = ps.grouped_bars([{"categories": ["a"], "series": {"A": [12], "B": [7]}}], value_labels=True)
    assert {t.get_text() for t in fig.axes[0].texts} == {"12", "7"}


def test_stacked_bars_read_parts_from_csv(tmp_path):
    (tmp_path / "t.csv").write_text("rho,Dec,Agg\n10,2,8\n5,1,4\n", encoding="utf-8")
    spec = {"type": "stacked_bars", "panels": [{"csv": "t.csv", "x": "rho", "series": ["Dec", "Agg"]}]}
    panel = ps._stack_panel(spec["panels"][0], tmp_path)
    fig, _ = ps.stacked_bars([panel])
    ax = fig.axes[0]
    assert [t.get_text() for t in ax.get_xticklabels()] == ["10", "5"]
    assert sorted(round(r.get_y() + r.get_height(), 9) for r in ax.patches) == [1.0, 2.0, 5.0, 10.0]


@pytest.mark.parametrize("text, message", [("{\"type\": \"lines\"}", "no 'panels' field"),
                                           ("{type: lines", "Expecting property name")])
def test_a_broken_spec_exits_2_with_a_message(tmp_path, capsys, text, message):
    (tmp_path / "spec.json").write_text(text, encoding="utf-8")
    assert ps.main(["render", str(tmp_path / "spec.json"), "--out", str(tmp_path / "fig"), "--no-tex"]) == 2
    assert message in capsys.readouterr().err


def test_series_styles_use_okabe_ito_and_cycle_all_four_linestyles():
    styles = ps.series_styles(["B1", "B2", "B3", "B4", "Ours"], highlight="Ours")
    assert styles["Ours"]["color"] == "#d55e00"
    assert styles["B1"]["color"] == ps.OKABE_ITO[0]
    assert styles["B2"]["color"] == ps.OKABE_ITO[2]
    baseline_ls = [styles[k]["linestyle"] for k in ("B1", "B2", "B3", "B4")]
    assert set(baseline_ls) == set(ps.LINESTYLES)
    assert styles["B2"]["linestyle"] != styles["Ours"]["linestyle"]
    custom = ps.series_styles(["A", "B"], palette=["#111111", "#222222"])
    assert custom["A"]["color"] == "#111111" and custom["B"]["color"] == "#222222"
    with pytest.raises(ValueError, match="unknown palette"):
        ps.series_styles(["A"], palette="nope")


def test_apply_style_embeds_type_42_fonts():
    ps.apply_style("paper-single", tex=False)
    assert ps.plt.rcParams["pdf.fonttype"] == 42
    assert ps.plt.rcParams["ps.fonttype"] == 42


def test_method_lines_draws_uncertainty_bands_and_validates_lengths():
    panel = {
        "x": [1, 2, 3],
        "series": {"Base": [0.7, 0.75, 0.8], "Ours": [0.85, 0.88, 0.9]},
        "yerr": {"Base": [0.02, 0.03, 0.02], "Ours": [[0.01, 0.02, 0.01], [0.02, 0.01, 0.02]]},
        "ylim": [0, 1],
    }
    fig, warnings = ps.method_lines([panel], highlight="Ours")
    assert len(fig.axes[0].collections) == 2
    assert warnings == []
    fig_band, _ = ps.method_lines([{"x": [1, 2], "series": {"A": [1.0, 2.0]}, "band": {"A": [0.1, 0.2]}}])
    assert len(fig_band.axes[0].collections) == 1
    with pytest.raises(ValueError, match="2 yerr values for 3 points"):
        ps.method_lines([{"x": [1, 2, 3], "series": {"A": [1, 2, 3]}, "yerr": {"A": [0.1, 0.2]}}])
    with pytest.raises(ValueError, match="non-negative"):
        ps.method_lines([{"x": [1, 2], "series": {"A": [1, 2]}, "yerr": {"A": [-0.1, 0.2]}}])
    with pytest.raises(ValueError, match="unknown series"):
        ps.method_lines([{"x": [1, 2], "series": {"A": [1, 2]}, "yerr": {"B": [0.1, 0.2]}}])


def test_grouped_bars_draws_capped_error_bars_and_wraps_legend():
    from matplotlib.container import ErrorbarContainer
    ps.apply_style("paper-single", tex=False)
    panel = {
        "categories": ["D1", "D2"],
        "series": {f"M{i}": [i + 1, i + 2] for i in range(6)},
        "yerr": {"M0": [0.2, 0.3], "M5": [0.4, 0.5]},
    }
    fig, warnings = ps.grouped_bars([panel], highlight="M5")
    assert warnings == []
    err_containers = [c for c in fig.axes[0].containers if isinstance(c, ErrorbarContainer)]
    assert len(err_containers) == 2
    assert all(c.has_yerr and len(c.lines[1]) == 2 for c in err_containers)
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    leg_bb = fig.legends[0].get_window_extent(renderer)
    assert leg_bb.x0 >= 0 and leg_bb.x1 <= fig.bbox.x1
    with pytest.raises(ValueError, match="1 yerr values for 2 points"):
        ps.grouped_bars([{"categories": ["a", "b"], "series": {"M": [1, 2]}, "yerr": {"M": [0.1]}}])
    fig_empty, _ = ps.grouped_bars([{"categories": ["a"], "series": {}}])
    assert fig_empty.legends == []


def test_csv_yerr_auto_and_explicit_mapping(tmp_path):
    (tmp_path / "m.csv").write_text(
        "n,A,A_err,Ours,Ours_std\n10,0.5,0.02,0.7,0.01\n20,0.6,0.03,0.8,0.02\n", encoding="utf-8"
    )
    auto_panel = ps._resolve_panel({"csv": "m.csv", "x": "n", "series": ["A", "Ours"]}, tmp_path)
    assert auto_panel["yerr"] == {"A": [0.02, 0.03]}
    explicit_panel = ps._resolve_panel(
        {"csv": "m.csv", "x": "n", "series": ["A", "Ours"], "yerr": {"A": "A_err", "Ours": "Ours_std"}}, tmp_path
    )
    assert explicit_panel["yerr"] == {"A": [0.02, 0.03], "Ours": [0.01, 0.02]}
    spec = {
        "type": "grouped_bars",
        "highlight": "Ours",
        "panels": [{"csv": "m.csv", "x": "n", "series": ["A", "Ours"], "yerr": {"Ours": "Ours_std"}}],
    }
    (tmp_path / "spec.json").write_text(json.dumps(spec), encoding="utf-8")
    assert ps.main(["render", str(tmp_path / "spec.json"), "--out", str(tmp_path / "bars"), "--no-tex"]) == 0


def test_stacked_bars_support_hatch_and_reject_negative_values():
    fig, warnings = ps.stacked_bars([{"categories": ["a", "b"], "parts": {"p1": [2, 3], "p2": [4, 1]}}], hatch=True)
    assert warnings == []
    hatches = {c.patches[0].get_hatch() for c in fig.axes[0].containers}
    assert len(hatches) == 2 and None not in hatches
    with pytest.raises(ValueError, match="negative values cannot stack"):
        ps.stacked_bars([{"categories": ["a", "b"], "parts": {"p1": [2, -1], "p2": [4, 1]}}])


def test_zoom_warning_catches_truncated_axes_and_allows_wide_axes():
    _, w_85 = ps.method_lines([{"x": [1, 2], "series": {"A": [0.87, 0.93]}, "ylim": [0.85, 0.95]}])
    assert len(w_85) == 1 and "caption" in w_85[0]
    _, w_95 = ps.method_lines([{"x": [1, 2], "series": {"A": [0.96, 0.99]}, "ylim": [0.95, 1.00]}])
    assert len(w_95) == 1
    _, w_wide = ps.method_lines([{"x": [1, 2], "series": {"A": [0.6, 0.9]}, "ylim": [0.5, 1.0]}])
    assert w_wide == []
    _, w_exact_20 = ps.method_lines([{"x": [1, 2], "series": {"A": [0.85, 0.95]}, "ylim": [0.8, 1.0]}])
    assert w_exact_20 == []


def test_confusion_grid_horizontal_yticks_and_all_zero_count_matrix():
    fig, warnings = ps.confusion_grid([{"labels": ["A", "B"], "matrix": [[0, 0], [0, 0]]}], color_by="count")
    ax = fig.axes[0]
    assert all(t.get_rotation() == 0 for t in ax.get_yticklabels())
    assert any("no true samples" in w for w in warnings)


def test_bubble_matrix_cycles_colors_past_ten_rows_and_formats_sub_one_keys():
    import matplotlib.colors as mc
    rows = [f"R{i}" for i in range(12)]
    counts = np.full((12, 2), 0.4)
    counts[0, 1] = 0.8
    fig, warnings = ps.bubble_matrix(rows, [0, 1], counts, "col", "row")
    assert warnings == []
    ax = fig.axes[0]
    row_colors = [mc.to_hex(ax.collections[i].get_facecolor()[0]) for i in range(12)]
    assert row_colors[0] == ps.OKABE_ITO[0]
    assert row_colors[10] != row_colors[9]
    assert row_colors[10] == ps.OKABE_ITO[10 % len(ps.OKABE_ITO)]
    legend_labels = [t.get_text() for t in ax.get_legend().get_texts()]
    assert all(label != "0" for label in legend_labels)
    assert any("." in label for label in legend_labels)


def test_tex_escape_handles_unmatched_dollar_caret_tilde_and_backslash(tmp_path):
    ps.apply_style("paper-double", tex=True)
    try:
        assert ps.plain(r"\$5 to \$10") == r"\$5 to \$10"
        assert ps.plain(r"Cost (\$5)") == r"Cost (\$5)"
        assert ps.plain(r"Cost ($5) at $\rho_1$") == r"Cost (\$5) at $\rho_1$"
        assert ps.plain(r"At $\rho_1$ ($5) and $\alpha$") == r"At $\rho_1$ (\$5) and $\alpha$"
        assert ps.plain(r"Cost ($/h) at $\rho_1$") == r"Cost (\$/h) at $\rho_1$"
        assert ps.plain("Cost ($)") == r"Cost (\$)"
        assert ps.plain(r"Cost ($) at $\rho_1$") == r"Cost (\$) at $\rho_1$"
        euro_out = ps.plain(r"cost_total (50% of k€) at $\rho_1$")
        assert r"cost\_total" in euro_out and r"50\%" in euro_out and r"$\rho_1$" in euro_out and "€" not in euro_out
        assert ps.plain(r"a^b ~ c\d") == r"a\textasciicircum{}b \textasciitilde{} c\textbackslash{}d"
        out = ps.plain(r"A^2 ~ B\C and $x^2$")
        assert r"\textasciicircum{}" in out
        assert r"\textasciitilde{}" in out
        assert r"\textbackslash{}" in out
        assert "$x^2$" in out
        if ps.tex_available():
            fig, _ = ps.method_lines([{
                "title": r"\$5 to \$10",
                "xlabel": r"Cost ($/h) at $\rho_1$",
                "x": [1, 2],
                "series": {"A": [0.2, 0.8]},
                "ylim": [0, 1],
            }])
            paths = ps.save(fig, tmp_path / "tex_escaped")
            assert all(p.is_file() and p.stat().st_size > 0 for p in paths)
    finally:
        ps.apply_style("paper-double", tex=False)


def test_method_lines_preserves_categorical_x_order():
    cats = ["Small", "Medium", "Large"]
    fig, _ = ps.method_lines([{"x": cats, "series": {"A": [0.5, 0.7, 0.9]}, "ylim": [0, 1]}])
    ax = fig.axes[0]
    assert [t.get_text() for t in ax.get_xticklabels()] == cats


def test_save_preserves_dotted_stems_and_accepts_dpi(tmp_path):
    fig, _ = ps.method_lines([{"x": [1, 2], "series": {"A": [0.2, 0.8]}, "ylim": [0, 1]}])
    paths = ps.save(fig, tmp_path / "fig1.2", dpi=150)
    assert paths == [tmp_path / "fig1.2.pdf", tmp_path / "fig1.2.png"]
    assert all(p.is_file() and p.stat().st_size > 0 for p in paths)
    fig2, _ = ps.method_lines([{"x": [1, 2], "series": {"A": [0.2, 0.8]}, "ylim": [0, 1]}])
    paths2 = ps.save(fig2, tmp_path / "fig1.2.pdf")
    assert paths2 == [tmp_path / "fig1.2.pdf", tmp_path / "fig1.2.png"]


def test_cli_handles_oserror_empty_panels_and_preset_override(tmp_path, capsys):
    assert ps.main(["render", str(tmp_path / "missing.json"), "--out", str(tmp_path / "f"), "--no-tex"]) == 2
    assert "error:" in capsys.readouterr().err

    empty_spec = {"type": "lines", "panels": []}
    (tmp_path / "empty.json").write_text(json.dumps(empty_spec), encoding="utf-8")
    assert ps.main(["render", str(tmp_path / "empty.json"), "--out", str(tmp_path / "f"), "--no-tex"]) == 2
    assert "panels must not be empty" in capsys.readouterr().err

    preset_spec = {
        "type": "lines",
        "preset": "slide",
        "panels": [{"x": [1, 2], "series": {"A": [0.2, 0.8]}, "ylim": [0, 1]}],
    }
    (tmp_path / "preset.json").write_text(json.dumps(preset_spec), encoding="utf-8")
    assert ps.main(["render", str(tmp_path / "preset.json"), "--out", str(tmp_path / "s"), "--no-tex"]) == 0
    assert ps._STATE["preset"] == "slide"
    assert ps.main(["render", str(tmp_path / "preset.json"), "--out", str(tmp_path / "p"),
                    "--preset", "paper-single", "--no-tex"]) == 0
    assert ps._STATE["preset"] == "paper-single"


def test_numpy_array_inputs_work_for_method_lines_and_bubble_matrix():
    fig, warnings = ps.method_lines([{"x": np.arange(5), "series": {"A": np.linspace(0.2, 0.8, 5)}, "ylim": [0, 1]}])
    assert warnings == []
    assert fig.axes[0].get_xlim() == (0.0, 4.0)

    fig_b, warnings_b = ps.bubble_matrix(
        np.array(["a", "b"]), np.arange(3), np.ones((2, 3)), "col", "row"
    )
    assert warnings_b == []
    assert [t.get_text() for t in fig_b.axes[0].get_yticklabels()] == ["a", "b"]
    assert [t.get_text() for t in fig_b.axes[0].get_xticklabels()] == ["0", "1", "2"]


def test_grouped_bars_yerr_dipping_below_zero_draws_zero_line_without_warning():
    fig, warnings = ps.grouped_bars([
        {"categories": ["a", "b"], "series": {"A": [0.1, 0.5]}, "yerr": {"A": [0.2, 0.1]}}
    ])
    assert warnings == []
    assert any(l.get_ydata()[0] == 0 for l in fig.axes[0].get_lines())


@pytest.mark.parametrize("n_panels", [1, 2])
@pytest.mark.parametrize("n_methods", [5, 6, 8])
def test_grouped_bars_wrapped_legend_clears_panel_titles_on_paper_single(n_panels, n_methods):
    ps.apply_style("paper-single", tex=False)
    panels = [
        {
            "title": f"Metric {p + 1}",
            "categories": ["D1", "D2"],
            "xlabel": "Dataset",
            "ylabel": "Score",
            "series": {f"M{i}": [i + 1, i + 2] for i in range(n_methods)},
        }
        for p in range(n_panels)
    ]
    fig, warnings = ps.grouped_bars(panels, highlight="M0")
    assert warnings == []
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    leg_bb = fig.legends[0].get_window_extent(renderer)
    fig_bb = fig.bbox
    assert leg_bb.x0 >= 0 and leg_bb.x1 <= fig_bb.x1
    for ax in fig.axes:
        title_bb = ax.title.get_window_extent(renderer)
        assert leg_bb.y0 > title_bb.y1


@pytest.mark.parametrize(
    "spec",
    [
        {"type": "lines", "palette": None, "panels": [{"x": [1, 2], "series": {"A": [0.2, 0.8]}}]},
        {"type": "lines", "palette": 123, "panels": [{"x": [1, 2], "series": {"A": [0.2, 0.8]}}]},
        {"type": "lines", "dpi": "300", "panels": [{"x": [1, 2], "series": {"A": [0.2, 0.8]}}]},
        {"type": "lines", "dpi": 0, "panels": [{"x": [1, 2], "series": {"A": [0.2, 0.8]}}]},
        {"type": "lines", "panels": [{"x": [1, 2], "series": {"A": [0.2, 0.8]}, "yerr": {"A": 0.1}}]},
        {"type": "lines", "panels": [{"x": [1, 2], "series": {"A": [0.2, 0.8]}, "yerr": {"A": "0.1"}}]},
        {"type": "lines", "panels": "bad"},
        {"type": "lines", "panels": [123]},
        {"type": "lines", "panels": [{"x": [1, 2], "series": [1, 2]}]},
        {"type": "lines", "panels": [{"x": [1, 2], "series": {"A": 123}}]},
        {"type": "lines", "panels": [{"x": 123, "series": {"A": [1]}}]},
        {"type": "lines", "panels": [{"x": [1, 2], "series": {"A": [1, 2]}, "xlim": 5}]},
        {"type": "lines", "panels": [{"x": [1, 2], "series": {"A": [1, 2]}, "ylim": [0, 1, 2]}]},
        {"type": "lines", "panels": [{"csv": 123, "x": "a", "series": ["b"]}]},
        {"type": "stacked_bars", "panels": [{"categories": ["a"], "parts": ["bad"]}]},
        {"type": "stacked_bars", "panels": [{"categories": 123, "parts": {"p": [1]}}]},
        {"type": "confusion", "matrices": [{"labels": 123, "matrix": [[1]]}]},
        {"type": "confusion", "matrices": [123]},
        {"type": "bubbles", "rows": 123, "cols": [1], "counts": [[1]], "xlabel": "x", "ylabel": "y"},
        {"type": "lines", "panels": [{"x": [1, 2], "series": {"A": [1, 2]}, "yerr": {"A": [1e309, 0.1]}}]},
    ],
)
def test_cli_exits_2_on_invalid_palette_dpi_and_yerr_types(tmp_path, capsys, spec):
    spec_path = tmp_path / "bad.json"
    spec_path.write_text(json.dumps(spec), encoding="utf-8")
    assert ps.main(["render", str(spec_path), "--out", str(tmp_path / "out"), "--no-tex"]) == 2
    assert "error:" in capsys.readouterr().err


def test_tex_escape_escapes_braces_outside_math_and_preserves_math_braces(tmp_path):
    ps.apply_style("paper-double", tex=True)
    try:
        assert ps.plain("Set {1, 2}") == r"Set \{1, 2\}"
        assert ps.plain("Unmatched } brace") == r"Unmatched \} brace"
        assert ps.plain(r"Set {a, b} and $\frac{1}{2}$ + $x_{i,j}$") == r"Set \{a, b\} and $\frac{1}{2}$ + $x_{i,j}$"
        if ps.tex_available():
            fig, _ = ps.method_lines([{
                "title": "Unmatched } brace",
                "xlabel": r"Set {a, b} and $\frac{1}{2}$",
                "x": [1, 2],
                "series": {"A": [0.2, 0.8]},
                "ylim": [0, 1],
            }])
            paths = ps.save(fig, tmp_path / "tex_braces")
            assert all(p.is_file() and p.stat().st_size > 0 for p in paths)
    finally:
        ps.apply_style("paper-double", tex=False)


def test_confusion_grid_handles_int_labels_under_tex_and_rejects_invalid_matrices():
    ps.apply_style("paper-double", tex=True)
    try:
        assert ps.plain(0) == "0"
        assert ps.bold(1) == r"\textbf{1}"
        if ps.tex_available():
            fig, warnings = ps.confusion_grid([{"labels": [0, 1, 2], "matrix": [[5, 0, 0], [0, 4, 1], [0, 0, 5]]}])
            assert warnings == []
            assert [t.get_text() for t in fig.axes[0].get_xticklabels()] == ["0", "1", "2"]
            assert [t.get_text() for t in fig.axes[0].get_yticklabels()] == ["0", "1", "2"]
    finally:
        ps.apply_style("paper-double", tex=False)
    with pytest.raises(ValueError, match="labels must not be empty"):
        ps.confusion_grid([{"labels": [], "matrix": np.empty((0, 0))}])
    with pytest.raises(ValueError, match="finite and non-negative"):
        ps.confusion_grid([{"labels": ["a", "b"], "matrix": [[-1, 2], [0, 3]]}])
    with pytest.raises(ValueError, match="finite and non-negative"):
        ps.confusion_grid([{"labels": ["a", "b"], "matrix": [[float("nan"), 1], [0, 3]]}])
    with pytest.raises(ValueError, match="finite and non-negative"):
        ps.confusion_grid([{"labels": ["a", "b"], "matrix": [[float("inf"), 1], [0, 3]]}])


def test_non_finite_and_negative_inputs_are_rejected_cleanly():
    with pytest.raises(ValueError, match="finite"):
        ps.method_lines([{"x": [1, 2], "series": {"A": [0.5, 0.6]}, "yerr": {"A": [float("inf"), 0.1]}}])
    with pytest.raises(ValueError, match="finite"):
        ps.method_lines([{"x": [1, float("inf")], "series": {"A": [0.5, 0.6]}}])
    with pytest.raises(ValueError, match="finite"):
        ps.method_lines([{"x": [1, 2], "series": {"A": [0.5, float("inf")]}}])
    with pytest.raises(ValueError, match="finite"):
        ps.grouped_bars([{"categories": ["a", "b"], "series": {"A": [1, 2]}, "yerr": {"A": [float("inf"), 0.1]}}])
    with pytest.raises(ValueError, match="finite"):
        ps.grouped_bars([{"categories": ["a", "b"], "series": {"A": [1, float("inf")]}}])
    with pytest.raises(ValueError, match="finite"):
        ps.stacked_bars([{"categories": ["a", "b"], "parts": {"p": [1, float("inf")]}}])
    with pytest.raises(ValueError, match="finite and non-negative"):
        ps.bubble_matrix(["r"], [0, 1], [[-5, -2]], "x", "y")
    with pytest.raises(ValueError, match="finite and non-negative"):
        ps.bubble_matrix(["r"], [0, 1], [[float("nan"), 5]], "x", "y")
    with pytest.raises(ValueError, match="finite and non-negative"):
        ps.bubble_matrix(["r"], [0, 1], [[float("inf"), 5]], "x", "y")
    with pytest.raises(ValueError, match="positive finite"):
        ps.bubble_matrix(["r"], [0, 1], [[1, 2]], "x", "y", scale=-1)


def test_nan_in_numeric_x_and_empty_series_do_not_crash():
    fig, _ = ps.method_lines([{"x": [float("nan"), 1, 2], "series": {"A": [0.5, 0.6, 0.7]}}])
    assert fig.axes[0].get_xlim() == (1.0, 2.0)
    fig_empty_l, _ = ps.method_lines([{"x": [1, 2], "series": {}}])
    assert fig_empty_l.axes[0].get_legend() is None
    fig_empty_s, _ = ps.stacked_bars([{"categories": ["a"], "parts": {}}])
    assert fig_empty_s.axes[0].get_legend() is None


def test_value_labels_on_negative_bars_get_room_below_not_above():
    fig, _ = ps.grouped_bars([{"categories": ["a", "b"], "series": {"A": [-1, -2]}}], value_labels=True)
    lo, hi = fig.axes[0].get_ylim()
    assert hi == 0 and lo < -2.2


def test_series_styles_highlight_is_solid_and_bolder_while_baselines_start_non_solid():
    styles = ps.series_styles(["B1", "B2", "B3", "B4", "Ours"], highlight="Ours")
    assert styles["Ours"]["linestyle"] == "-"
    assert styles["Ours"]["linewidth"] > styles["B1"]["linewidth"]
    assert styles["Ours"]["zorder"] > styles["B1"]["zorder"]
    baseline_ls = [styles[k]["linestyle"] for k in ("B1", "B2", "B3", "B4")]
    assert baseline_ls == ["--", "-.", ":", "-"]
    assert all(styles[k]["linewidth"] == styles["B1"]["linewidth"] for k in ("B1", "B2", "B3", "B4"))
    fig, _ = ps.method_lines([
        {"x": [1, 2, 3], "series": {"B1": [0.5, 0.6, 0.7], "Ours": [0.6, 0.7, 0.8]}, "ylim": [0, 1]}
    ], highlight="Ours")
    lines = {l.get_label(): l for l in fig.axes[0].get_lines()}
    assert lines["Ours"].get_linestyle() == "-"
    assert lines["B1"].get_linestyle() == "--"
    assert lines["Ours"].get_linewidth() > lines["B1"].get_linewidth()


@pytest.mark.parametrize("preset", ["paper-single", "paper-double"])
@pytest.mark.parametrize("n_methods", [4, 6, 8])
def test_method_lines_multi_panel_shared_top_legend_clears_titles_and_bounds(preset, n_methods):
    ps.apply_style(preset, tex=False)
    panels = [
        {
            "title": f"Setting {p + 1}",
            "x": [10, 20, 30],
            "xlabel": "Rounds",
            "ylabel": "Score",
            "ylim": [0, 1],
            "series": {f"Method-{i}": [0.2 + 0.05 * i, 0.3 + 0.05 * i, 0.4 + 0.05 * i] for i in range(n_methods)},
        }
        for p in range(2)
    ]
    fig, warnings = ps.method_lines(panels, highlight="Method-0")
    assert warnings == []
    assert len(fig.legends) == 1
    assert all(ax.get_legend() is None for ax in fig.axes)
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    leg_bb = fig.legends[0].get_window_extent(renderer)
    fig_bb = fig.bbox
    assert leg_bb.x0 >= 0 and leg_bb.x1 <= fig_bb.x1
    for ax in fig.axes:
        title_bb = ax.title.get_window_extent(renderer)
        assert leg_bb.y0 > title_bb.y1


def test_method_lines_legend_mode_defaults_and_explicit_override():
    single = [{"x": [1, 2], "series": {"A": [0.4, 0.6], "Ours": [0.5, 0.8]}, "ylim": [0, 1]}]
    fig_single, _ = ps.method_lines(single, highlight="Ours")
    assert fig_single.legends == [] and fig_single.axes[0].get_legend() is not None

    fig_single_top, _ = ps.method_lines(single, highlight="Ours", legend="top")
    assert len(fig_single_top.legends) == 1 and fig_single_top.axes[0].get_legend() is None

    multi = [
        {"title": "A", "x": [1, 2], "series": {"Base": [0.4, 0.6], "Ours": [0.5, 0.8]}, "ylim": [0, 1]},
        {"title": "B", "x": [1, 2], "series": {"Base": [0.3, 0.5], "Extra": [0.2, 0.4], "Ours": [0.6, 0.9]}, "ylim": [0, 1]},
    ]
    fig_multi_default, _ = ps.method_lines(multi, highlight="Ours")
    assert len(fig_multi_default.legends) == 1
    assert [t.get_text() for t in fig_multi_default.legends[0].get_texts()] == ["Base", "Extra", "Ours"]
    assert all(ax.get_legend() is None for ax in fig_multi_default.axes)

    fig_multi_inside, _ = ps.method_lines(multi, highlight="Ours", legend="lower right")
    assert fig_multi_inside.legends == []
    assert all(ax.get_legend() is not None for ax in fig_multi_inside.axes)


def test_method_lines_mark_gaps_cue_keeps_nan_break_and_supports_toggle(tmp_path):
    panel = {"x": [10, 20, 30, 40], "series": {"Base": [0.6, None, 0.75, 0.8], "Ours": [0.7, 0.8, 0.85, 0.9]}, "ylim": [0, 1]}
    fig_marked, warnings_marked = ps.method_lines([panel], highlight="Ours")
    assert len(warnings_marked) == 1 and "Base: 1 missing value" in warnings_marked[0]
    ax = fig_marked.axes[0]
    base_line = next(l for l in ax.get_lines() if l.get_label() == "Base")
    assert np.isnan(base_line.get_ydata()[1])
    gap_lines = [l for l in ax.get_lines() if l.get_label().startswith("_")]
    assert len(gap_lines) == 1
    assert list(gap_lines[0].get_xdata()) == [20, 20]
    assert gap_lines[0].get_linestyle() == ":"
    gap_texts = [t for t in ax.texts if t.get_text() == "NA"]
    assert len(gap_texts) == 1
    fig_marked.canvas.draw()
    renderer = fig_marked.canvas.get_renderer()
    na_bb = gap_texts[0].get_window_extent(renderer)
    ax_bb = ax.get_window_extent(renderer)
    assert na_bb.y1 <= ax_bb.y1 and na_bb.y0 >= ax_bb.y0

    fig_unmarked, warnings_unmarked = ps.method_lines([panel], highlight="Ours", mark_gaps=False)
    assert len(warnings_unmarked) == 1
    assert [l for l in fig_unmarked.axes[0].get_lines() if l.get_label().startswith("_")] == []
    assert [t for t in fig_unmarked.axes[0].texts if t.get_text() == "NA"] == []

    # Categorical x and multi-series shared gap at same position render a single neutral cue
    cat_panel = {"x": ["R1", "R2", "R3"], "series": {"A": [0.4, None, 0.6], "B": [0.5, None, 0.7]}, "ylim": [0, 1]}
    fig_cat, warnings_cat = ps.method_lines([cat_panel])
    assert len(warnings_cat) == 2
    cat_gap_lines = [l for l in fig_cat.axes[0].get_lines() if l.get_label().startswith("_")]
    assert len(cat_gap_lines) == 1 and cat_gap_lines[0].get_color() == "#666666"

    # JSON spec supports legend and mark_gaps, and rejects non-bool mark_gaps
    spec = {"type": "lines", "highlight": "Ours", "legend": "top", "mark_gaps": False, "panels": [panel]}
    spec_path = tmp_path / "spec.json"
    spec_path.write_text(json.dumps(spec), encoding="utf-8")
    assert ps.main(["render", str(spec_path), "--out", str(tmp_path / "fig"), "--no-tex"]) == 0
    bad_spec = {**spec, "mark_gaps": "yes"}
    bad_path = tmp_path / "bad.json"
    bad_path.write_text(json.dumps(bad_spec), encoding="utf-8")
    assert ps.main(["render", str(bad_path), "--out", str(tmp_path / "bad"), "--no-tex"]) == 2
