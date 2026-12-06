import sys
from pathlib import Path

EVALS = Path(__file__).resolve().parents[2] / "evals"
sys.path.insert(0, str(EVALS))

import similarity_assets as sa  # noqa: E402
import similarity_rules as sr  # noqa: E402


def test_python_docstrings_and_comments_are_prose_and_everything_else_is_normalised_code():
    src = ('"""Module docstring that says what this script does for the reader."""\n'
           "import os\n"
           "# a comment explaining why the next line exists at all\n"
           "value = compute_something(os.environ['HOME'], 'a # not a comment')  # trailing remark here\n"
           "def f():\n"
           '    """Function docstring text that is also prose for the comparison."""\n'
           "    return 1\n")
    e = sa.extract_text(src, ".py")
    prose = [l for l in e.prose.split("\n") if l.strip()]
    assert prose[0].startswith("Module docstring")
    assert any(l.startswith("a comment explaining") for l in prose) and any("trailing remark" in l for l in prose)
    assert any(l.startswith("Function docstring") for l in prose)
    assert e.code == [(4, "value=compute_something(os.environ['HOME'],'a#notacomment')")]


def test_markdown_fences_become_code_with_comments_stripped_by_language():
    md = "Intro line.\n```bash\n# setup comment\nexport OUTPUT_DIR=/tmp/report-output-dir\n```\n```\n# kept heading in a template block\n```\n"
    e = sa.extract_text(md, ".md")
    assert e.code == [(4, "exportOUTPUT_DIR=/tmp/report-output-dir"), (7, "#keptheadinginatemplateblock")]
    assert "export" not in e.prose


def test_yaml_and_json_give_string_values_and_html_gives_text_nodes():
    y = sa.extract_text('interface:\n  display_name: "Short"\n  default_prompt: "Use the skill to tighten this draft."\n# note: kept as prose\n', ".yaml")
    assert "Use the skill to tighten this draft." in y.prose and "default_prompt" not in y.prose
    j = sa.extract_text('{\n  "name": "x",\n  "description": "Remove empty openers from a post"\n}\n', ".json")
    assert "Remove empty openers from a post" in j.prose and "description" not in j.prose
    h = sa.extract_text("<style>\nbody { margin: 0; padding: 10px; }\n</style>\n<p class=\"a\">Lead with the result.</p>\n", ".html")
    assert "Lead with the result." in h.prose and "margin" not in h.prose
    assert h.code == [(2, "body{margin:0;padding:10px;}")]


def test_css_comments_are_prose_and_binary_files_are_skipped(tmp_path):
    e = sa.extract_text("/* Page size is injected by the build script */\n.page { width: 210mm; height: 297mm; }\n", ".css")
    assert "Page size" in e.prose and e.code == [(2, ".page{width:210mm;height:297mm;}")]
    b = tmp_path / "x.bin"
    b.write_bytes(b"\x00\x01\x02 binary")
    assert sa.extract(b) is None
    (tmp_path / ".hidden").write_text("secret", encoding="utf-8")
    assert sa.extract(tmp_path / ".hidden") is None


MD = """# Doc

## Rules

1. **Never invent.** Do not add facts, numbers or quotes the author did not give you in the material.
2. **Keep structure.** Change the span, not the paragraph, and keep the argument as it was written.

### Hollow intensifiers (`hollow-intensifier`)

- Looks like: "genuinely", "truly", "quite frankly".
"""


def test_units_cover_sections_items_and_rows(tmp_path):
    f = tmp_path / "a.md"
    f.write_text(MD + "\n| Trait | What to look at | How to evidence |\n|---|---|---|\n| Openings | How a piece begins in the sample | Quote three openings |\n",
                 encoding="utf-8")
    us = sr.units_of(f, "a.md")
    kinds = [(u.kind, u.heading) for u in us]
    assert ("section", "Hollow intensifiers ( hollow-intensifier )") in kinds
    assert ("item", "Never invent.") in kinds and ("item", "Keep structure.") in kinds
    assert ("row", "Openings") in kinds and not any(k == "row" and h == "Trait" for k, h in kinds)
    assert [u.heading for u in sr.rules_items(us)] == ["Never invent.", "Keep structure."]
    assert next(u for u in us if u.heading == "Never invent.").bold


def test_headings_name_the_same_thing_by_stems_and_pattern_ids():
    assert sr.same_heading("Hollow intensifiers", "Performed reaction (stock-reaction, hollow-intensifier)")
    assert sr.same_heading("Copula avoidance", "Copula avoidance ( copula-avoidance )")
    assert sr.same_heading("Hedging", "Parenthetical hedges")
    assert not sr.same_heading("Smallest effective edit.", "effective / effectively")
    assert not sr.same_heading("Numbered list inflation", "Formatting the reader relies on (heading levels, list order, numbered steps)")
    assert not sr.same_heading("Closings", "One-line closers and dramatic fragments")


def test_rule_match_grades_follow_the_cuts_and_a_same_named_heading_wins():
    class Backend:
        def match(self, ours, pools):
            return {"pool": ([0.58, 0.52, 0.30], [0, 1, 2])}

    pool = [sr.Unit("alpha unit", "alpha", "alpha", "x.md", 1, "section"),
            sr.Unit("beta unit", "beta", "beta", "x.md", 2, "section"),
            sr.Unit("Copula avoidance", "gamma", "gamma", "x.md", 3, "section")]
    rules = [sr.Unit("one thing", "t", "t", "y.md", 1, "section"), sr.Unit("two thing", "t", "t", "y.md", 2, "section"),
             sr.Unit("Copula avoidance ( copula-avoidance )", "t", "t", "y.md", 3, "section")]
    ms = sr.match_rules(Backend(), rules, pool, 0.55, 0.50)
    assert [m.grade for m in ms] == ["strong", "covered", "strong"]
    assert ms[2].named and ms[2].best.heading == "Copula avoidance"
    assert sr.share(ms) == 1.0 and abs(sr.share(ms, firm_only=True) - 2 / 3) < 1e-9


def test_nested_four_backtick_fence_does_not_leak_mermaid_into_prose_or_units(tmp_path):
    md = (
        "### Mermaid fallback\n"
        "\n"
        "````markdown\n"
        '```mermaid caption="Delivery plan" source="plan.xlsx, sheet Schedule" id="delivery-plan"\n'
        "gantt\n"
        "  title Delivery plan\n"
        "  ...\n"
        "```\n"
        "````\n"
        "\n"
        "The block is shown as labelled source inside a numbered figure.\n"
    )
    e = sa.extract_text(md, ".md")
    prose_lines = e.prose.split("\n")
    assert prose_lines[0] == "### Mermaid fallback"
    assert all(prose_lines[i] == "" for i in range(2, 9))
    assert prose_lines[10] == "The block is shown as labelled source inside a numbered figure."
    assert "gantt" not in e.prose and "mermaid" not in e.prose and "`" not in e.prose

    _, blocks = sa.scan_fences(md)
    assert len(blocks) == 1
    assert (blocks[0].start_line, blocks[0].end_line, blocks[0].lang) == (3, 9, "markdown")
    assert blocks[0].body[0].startswith("```mermaid") and blocks[0].body[-1] == "```"
    assert e.code == [(4, '```mermaidcaption="Deliveryplan"source="plan.xlsx,sheetSchedule"id="delivery-plan"')]

    f = tmp_path / "assembly.md"
    f.write_text(md, encoding="utf-8")
    us = sr.units_of(f, "assembly.md")
    assert len(us) == 1 and us[0].kind == "section" and us[0].heading == "Mermaid fallback"
    assert "gantt" not in us[0].full and "Delivery plan" not in us[0].full
    assert "labelled source" in us[0].full


def test_tilde_and_indented_fences_and_commonmark_closing_rules(tmp_path):
    md = (
        "Intro line.\n"
        "~~~python extra info\n"
        "# Fake Heading Inside Tilde Fence\n"
        "result_value = compute_total_amount(items, tax_rate)\n"
        "~~~\n"
        "~~~~\n"
        "~~~\n"
        "~~~ not a closing fence because of trailing text\n"
        "kept_verbatim_line_inside_four_tilde_block = 42\n"
        "~~~~  \t\n"
        "   ```bash\n"
        "# Fake Heading Inside Three-Space Indented Fence\n"
        "export TARGET_DIRECTORY=/tmp/example-output\n"
        "   ```\n"
        "    ```python\n"
        "    not_a_fence_because_four_spaces = 1234567890\n"
        "    ```\n"
        "\t```python\n"
        "\tnot_a_fence_because_leading_tab = 1234567890\n"
        "\t```\n"
        "Inline ```code_not_a_fence_on_same_line``` stays prose.\n"
        "```inline_backtick_info_string```\n"
        "After inline line.\n"
    )
    e = sa.extract_text(md, ".md")
    prose_lines = e.prose.split("\n")
    assert prose_lines[0] == "Intro line."
    assert "Fake Heading" not in e.prose
    assert "result_value" not in e.prose
    assert "kept_verbatim_line_inside_four_tilde_block" not in e.prose
    assert "TARGET_DIRECTORY" not in e.prose
    # 4-space and tab-indented blocks are NOT CommonMark fenced blocks
    assert "not_a_fence_because_four_spaces" in e.prose
    assert "not_a_fence_because_leading_tab" in e.prose
    # Inline backtick spans (with backticks in info string) do NOT start a fence
    assert prose_lines[20] == "Inline ```code_not_a_fence_on_same_line``` stays prose."
    assert prose_lines[21] == "```inline_backtick_info_string```"
    assert prose_lines[22] == "After inline line."

    assert e.code == [
        (4, "result_value=compute_total_amount(items,tax_rate)"),
        (8, "~~~notaclosingfencebecauseoftrailingtext"),
        (9, "kept_verbatim_line_inside_four_tilde_block=42"),
        (13, "exportTARGET_DIRECTORY=/tmp/example-output"),
    ]

    f = tmp_path / "fences.md"
    f.write_text("# Real Heading\n\n" + md, encoding="utf-8")
    sections = [u for u in sr.units_of(f, "fences.md") if u.kind == "section"]
    assert [u.heading for u in sections] == ["Real Heading"]


def test_unclosed_fence_extends_to_eof_and_crlf_preserves_line_numbers():
    crlf = (
        "Line one.\r\n"
        "```python\r\n"
        "# comment line\r\n"
        "alpha_beta_gamma = compute_value(1, 2, 3)\r\n"
        "```\r\n"
        "Line six.\r\n"
    )
    e = sa.extract_text(crlf, ".md")
    prose_lines = e.prose.split("\n")
    assert prose_lines[0] == "Line one."
    assert prose_lines[1:5] == ["", "", "", ""]
    assert prose_lines[5] == "Line six."
    assert e.code == [(4, "alpha_beta_gamma=compute_value(1,2,3)")]

    unclosed = (
        "Before fence.\n"
        "````sh\n"
        "```\n"
        "# comment inside unclosed fence\n"
        "export LONG_UNCLOSED_VARIABLE=/var/tmp/report\n"
    )
    eu = sa.extract_text(unclosed, ".md")
    assert eu.prose.split("\n") == ["Before fence.", "", "", "", "", ""]
    assert eu.code == [(5, "exportLONG_UNCLOSED_VARIABLE=/var/tmp/report")]

    empty = sa.extract_text("", ".md")
    assert empty.prose == "" and empty.code == []


def test_non_matching_closing_fences_do_not_close_block():
    md = (
        "````\n"
        "```\n"
        "```` trailing text does not close\n"
        "    ````\n"
        "\t````\n"
        "kept_after_fake_closers_inside_block = True\n"
        "`````\n"
        "Real prose after closing.\n"
    )
    e = sa.extract_text(md, ".md")
    prose_lines = e.prose.split("\n")
    assert prose_lines[:7] == ["", "", "", "", "", "", ""]
    assert prose_lines[7] == "Real prose after closing."
    assert (3, "````trailingtextdoesnotclose") in e.code
    assert (6, "kept_after_fake_closers_inside_block=True") in e.code


def test_table_rows_followed_by_whitespace_or_non_separators_are_kept(tmp_path):
    md = (
        "# Rubric\n"
        "\n"
        "| Trait name | Description of what to inspect | Evidence required |\n"
        "| --- | --- | --- |\n"
        "| Openings | How a piece begins across the sample | Quote three openings |\n"
        "   \n"
        "| Metric name | Another table with pipe-optional separator | Notes |\n"
        "--- | :---: | ---:\n"
        "| Cadence | Sentence length variation across paragraphs | Measure five paragraphs |\n"
        "|||\n"
        "| Closings | How each section ends in the draft | Quote three endings |\n"
        "---\n"
    )
    f = tmp_path / "tables.md"
    f.write_text(md, encoding="utf-8")
    rows = [u for u in sr.units_of(f, "tables.md") if u.kind == "row"]
    assert [u.heading for u in rows] == ["Openings", "Cadence", "Closings"]
    assert [u.line for u in rows] == [5, 9, 11]

    empty = tmp_path / "empty.md"
    empty.write_text("", encoding="utf-8")
    assert sr.units_of(empty, "empty.md") == []
