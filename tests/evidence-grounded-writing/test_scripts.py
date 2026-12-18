"""Consumer-visible tests for skills/evidence-grounded-writing/scripts/claim_ledger.py."""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

SKILL_ROOT = Path(__file__).resolve().parents[2] / "skills" / "evidence-grounded-writing"
SCRIPT = SKILL_ROOT / "scripts" / "claim_ledger.py"
FIXTURE = Path(__file__).resolve().parent / "fixtures" / "sample.md"


def run(*args, stdin=None):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        input=stdin,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )


def ledger(tmp_path, text):
    path = tmp_path / "doc.md"
    path.write_text(text, encoding="utf-8")
    proc = run(str(path), "--json")
    assert proc.returncode == 0, proc.stderr
    return json.loads(proc.stdout)


def by_sentence(data):
    return {c["sentence"]: c for c in data["claims"]}


REASON_CASES = [
    ("number", "The service handled 1,200 requests."),
    ("number", "Throughput rose 3x after the rewrite."),
    ("number", "Usage doubled over the summer."),
    ("percent", "Churn dropped by 8 percent."),
    ("percent", "Conversion reached 12.5% on mobile."),
    ("currency", "The plan costs $20 per seat."),
    ("currency", "The contract was worth 3 million euros."),
    ("date", "The launch happened on March 3, 2023."),
    ("date", "The report was filed on 2022-11-05."),
    ("date", "Sales peaked in 2019."),
    ("date", "Results improved in Q3 2024."),
    ("comparative", "The new parser is faster than the old one."),
    ("comparative", "Errors decreased after the patch."),
    ("superlative", "This is the largest dataset in the field."),
    ("superlative", "It was the first tool of its kind."),
    ("superlative", "Ours is the only option."),
    ("causal", "Delays occur because the queue is full."),
    ("causal", "The change leads to fewer crashes."),
    ("causal", "Outages are due to the cache layer."),
    ("causal", "Heavy load results in timeouts."),
    ("causal", "Training drives the improvement."),
    ("absolute", "Users never read the manual."),
    ("absolute", "Every customer gets the same result."),
    ("absolute", "The method guarantees a correct answer."),
    ("absolute", "None of the tests failed."),
    ("vague-attribution", "Studies show that caching helps."),
    ("vague-attribution", "Experts say the market will grow."),
    ("vague-attribution", "Research suggests the effect is small."),
    ("vague-attribution", "Many believe the tool is safe."),
    ("vague-attribution", "It is widely known that sleep matters."),
    ("first-person-negative", "I have not led a formal architecture review."),
    ("first-person-negative", "I haven't configured automated dependency scanning."),
    ("first-person-negative", "I do not have experience with cluster upgrades."),
    ("first-person-negative", "I lack experience in cloud operations."),
]


@pytest.mark.parametrize("reason,sentence", REASON_CASES)
def test_reason_fires(tmp_path, reason, sentence):
    data = ledger(tmp_path, sentence + "\n")
    claims = by_sentence(data)
    assert sentence in claims, f"not flagged: {sentence!r}"
    assert reason in claims[sentence]["reasons"]


def test_specific_signal_is_not_double_counted_as_number(tmp_path):
    claims = by_sentence(ledger(tmp_path, "Churn fell 8%. The fee is $5. It ended on March 3, 2023.\n"))
    assert claims["Churn fell 8%."]["reasons"] == ["percent"]
    assert claims["The fee is $5."]["reasons"] == ["currency"]
    assert claims["It ended on March 3, 2023."]["reasons"] == ["date"]


def test_several_reasons_on_one_sentence(tmp_path):
    sentence = "Experts say that sales always grow 40% faster because of ads."
    reasons = by_sentence(ledger(tmp_path, sentence + "\n"))[sentence]["reasons"]
    for expected in ("percent", "comparative", "causal", "absolute", "vague-attribution"):
        assert expected in reasons


QUIET_SENTENCES = [
    "The team met on Tuesday and walked through the agenda.",
    "The result may differ between runs.",
    "She has an interest in birds.",
    "We ran the test again.",
    "The tool runs on GPT-4 and v3.2.",
    "Figure 3 shows the layout.",
    "See Section 2 for the setup.",
    "Open the file named `report-2024.txt` and read it.",
    "The report says the budget is under review.",
    "Install the package and restart the shell.",
]


@pytest.mark.parametrize("sentence", QUIET_SENTENCES)
def test_sentence_without_signals_is_not_listed(tmp_path, sentence):
    data = ledger(tmp_path, sentence + "\n")
    assert data["claims"] == [], data
    assert data["sentences_total"] == 1


def test_clean_text_reports_ok(tmp_path):
    path = tmp_path / "clean.md"
    path.write_text("The team met on Tuesday.\n", encoding="utf-8")
    proc = run(str(path))
    assert proc.returncode == 0
    assert proc.stdout.startswith("[OK]")
    assert "|" not in proc.stdout


def test_fenced_code_is_skipped():
    proc = run(str(FIXTURE), "--json")
    data = json.loads(proc.stdout)
    sentences = " ".join(c["sentence"] for c in data["claims"])
    assert "100 % 7" not in sentences and "5 times faster" not in sentences
    assert 'print("never")' not in sentences


def test_tilde_fences_and_unclosed_fence(tmp_path):
    text = "~~~\nUsers always win by 90%.\n~~~\n\nKeep it simple.\n\n```\nStudies show 40%.\n"
    data = ledger(tmp_path, text)
    assert data["claims"] == []


def test_front_matter_and_headings_are_skipped():
    data = json.loads(run(str(FIXTURE), "--json").stdout)
    sentences = [c["sentence"] for c in data["claims"]]
    assert not any("Release 2024" in s or "99%" in s for s in sentences)


def test_fixture_flags_expected_sentences_and_only_those():
    data = json.loads(run(str(FIXTURE), "--json").stdout)
    sentences = [c["sentence"] for c in data["claims"]]
    assert sentences == [
        "Latency fell by 40% after the change [3].",
        "Studies show that caching helps.",
        "The cache is the cause of the speedup.",
        "Revenue reached $4.2M in March 2023.",
        "Our tool is the best on the market.",
        "Every user always wins (Smith, 2021).",
        "p95 latency | 120 ms",
        "[VERIFY: confirm the figure with finance] Support is faster than before.",
    ]
    assert data["flagged"] == len(sentences)
    assert data["sentences_total"] > data["flagged"]


def test_line_numbers_point_at_the_source_line():
    lines = FIXTURE.read_text(encoding="utf-8").splitlines()
    data = json.loads(run(str(FIXTURE), "--json").stdout)
    for claim in data["claims"]:
        probe = claim["sentence"].split(" | ")[0][:12]
        assert probe in lines[claim["line"] - 1], claim


def test_sentence_line_is_where_the_sentence_starts(tmp_path):
    data = ledger(tmp_path, "Opening line has\nno signals here. The second sentence says 40% more\nusers came.\n")
    assert data["claims"][0]["line"] == 2


def test_abbreviation_does_not_split_sentence(tmp_path):
    data = ledger(tmp_path, "Dr. Lee measured 40 samples. Nothing else happened here.\n")
    assert [c["sentence"] for c in data["claims"]] == ["Dr. Lee measured 40 samples."]


def test_decimal_numbers_do_not_split_sentence(tmp_path):
    data = ledger(tmp_path, "Accuracy was 91.5 percent on the held-out set. Done here.\n")
    assert [c["sentence"] for c in data["claims"]] == ["Accuracy was 91.5 percent on the held-out set."]


def test_each_list_item_is_its_own_sentence(tmp_path):
    data = ledger(tmp_path, "- Alpha point is fine\n- Beta point grew 5%\n- Gamma point is fine\n")
    assert data["sentences_total"] == 3
    assert [c["line"] for c in data["claims"]] == [2]


def test_list_numbering_is_not_a_number(tmp_path):
    data = ledger(tmp_path, "1. Install the package\n2. Restart the shell\n")
    assert data["claims"] == []


def test_citation_states():
    claims = by_sentence(json.loads(run(str(FIXTURE), "--json").stdout))
    cited = claims["Latency fell by 40% after the change [3]."]
    assert cited["citation_present"] is True and cited["pending_marker"] is False
    author_year = claims["Every user always wins (Smith, 2021)."]
    assert author_year["citation_present"] is True
    uncited = claims["Studies show that caching helps."]
    assert uncited["citation_present"] is False and uncited["pending_marker"] is False
    pending = claims["[VERIFY: confirm the figure with finance] Support is faster than before."]
    assert pending["citation_present"] is False and pending["pending_marker"] is True


@pytest.mark.parametrize(
    "marker",
    ["[1-3]", "[@smith2020]", "\\cite{smith2020}", "[Smith et al., 2020]", "([source](https://example.org/a))", "doi:10.1000/xyz123"],
)
def test_citation_marker_forms(tmp_path, marker):
    sentence = f"Sales grew 12% last year {marker}."
    claims = by_sentence(ledger(tmp_path, sentence + "\n"))
    assert claims[sentence]["citation_present"] is True


def test_citation_year_and_index_are_not_read_as_figures(tmp_path):
    sentence = "The method was introduced earlier (Lopez, 2018) [4]."
    assert ledger(tmp_path, sentence + "\n")["claims"] == []


@pytest.mark.parametrize(
    "marker",
    [
        "[VERIFY: find a source for the 12% figure]",
        "[ASK AUTHOR: which survey?]",
        "[UNTESTED]",
        "[CITATION NEEDED: a source for the 12% figure]",
        "[Source needed]",
        "[UNVERIFIED]",
    ],
)
def test_gap_markers_count_as_pending(tmp_path, marker):
    """The three standard markers and the older placeholders all read as pending, never as cited."""
    sentence = f"Sales grew 12% last year {marker}."
    claim = by_sentence(ledger(tmp_path, sentence + "\n"))[sentence]
    assert claim["pending_marker"] is True
    assert claim["citation_present"] is False


def test_marker_text_is_not_read_as_a_figure(tmp_path):
    sentence = "[VERIFY: check the 2021 figure against the filing] The report is on file."
    assert ledger(tmp_path, sentence + "\n")["claims"] == []


def test_markdown_table_shape():
    proc = run(str(FIXTURE))
    assert proc.returncode == 0
    out = proc.stdout.splitlines()
    assert out[0].startswith("[FLAG] 8 of ")
    header = next(l for l in out if l.startswith("| id"))
    assert header == "| id | line | sentence | reasons | citation | status |"
    rows = [l for l in out if l.startswith("| C")]
    assert len(rows) == 8
    assert rows[0].startswith("| C1 | ")
    assert all(r.rstrip().endswith("|  |") for r in rows), "status column must stay blank"
    assert any("| pending |" in r for r in rows)


def test_pipe_in_sentence_is_escaped(tmp_path):
    path = tmp_path / "pipes.md"
    path.write_text("The a|b filter removed 40% of rows.\n", encoding="utf-8")
    row = next(l for l in run(str(path)).stdout.splitlines() if l.startswith("| C1"))
    assert "a\\|b" in row


def test_json_shape():
    data = json.loads(run(str(FIXTURE), "--json").stdout)
    assert set(data) == {"file", "sentences_total", "flagged", "claims"}
    assert data["file"].endswith("sample.md")
    for i, claim in enumerate(data["claims"], start=1):
        assert set(claim) == {"id", "line", "sentence", "reasons", "citation_present", "pending_marker", "status"}
        assert claim["id"] == f"C{i}"
        assert isinstance(claim["line"], int) and claim["line"] >= 1
        assert isinstance(claim["reasons"], list) and claim["reasons"]
        assert claim["status"] == ""
        assert isinstance(claim["citation_present"], bool)


def test_reads_stdin():
    proc = run("-", "--json", stdin="Sales grew 12% last year.\n")
    data = json.loads(proc.stdout)
    assert data["file"] == "<stdin>"
    assert data["flagged"] == 1


def test_missing_file_exits_2(tmp_path):
    proc = run(str(tmp_path / "nope.md"))
    assert proc.returncode == 2
    assert "not found" in proc.stderr


def test_strict_exit_codes(tmp_path):
    uncited = tmp_path / "uncited.md"
    uncited.write_text("Sales grew 12% last year.\n", encoding="utf-8")
    cited = tmp_path / "cited.md"
    cited.write_text("Sales grew 12% last year [2].\n", encoding="utf-8")
    assert run(str(uncited)).returncode == 0
    assert run(str(uncited), "--strict").returncode == 1
    assert run(str(cited), "--strict").returncode == 0


def test_help_exits_0():
    proc = run("--help")
    assert proc.returncode == 0
    assert "--json" in proc.stdout and "--strict" in proc.stdout


def test_script_never_modifies_input(tmp_path):
    path = tmp_path / "keep.md"
    original = "Sales grew 12% last year.\n"
    path.write_text(original, encoding="utf-8")
    run(str(path))
    run(str(path), "--json")
    assert path.read_text(encoding="utf-8") == original


def test_output_is_deterministic():
    assert run(str(FIXTURE), "--json").stdout == run(str(FIXTURE), "--json").stdout


# --- issue #19 regressions ---------------------------------------------------

@pytest.mark.parametrize(
    "phrase",
    [
        "(since 2020)",
        "(in 2024)",
        "(March 2024)",
        "(MARCH 2024)",
        "(Since 2020)",
        "(Spring 2024)",
        "(SPRING 2024)",
        "(FY 2024)",
        "(Q3 2024)",
        "(H1 2025)",
        "(Updated 2025)",
        "[around 2022]",
        "(de 2024)",
    ],
)
def test_non_author_year_phrases_are_not_citations(tmp_path, phrase):
    sentence = f"Revenue grew 40% {phrase}."
    path = tmp_path / "doc.md"
    path.write_text(sentence + "\n", encoding="utf-8")
    data = json.loads(run(str(path), "--json").stdout)
    claim = by_sentence(data)[sentence]
    assert claim["citation_present"] is False
    assert "percent" in claim["reasons"]
    assert "date" in claim["reasons"]
    assert run(str(path), "--strict").returncode == 1


def test_parenthetical_year_is_still_flagged_as_date(tmp_path):
    sentence = "The office moved (in 2024)."
    data = ledger(tmp_path, sentence + "\n")
    assert data["flagged"] == 1
    claim = by_sentence(data)[sentence]
    assert claim["citation_present"] is False
    assert claim["reasons"] == ["date"]


@pytest.mark.parametrize(
    "marker",
    [
        "(Smith, 2020)",
        "(Smith 2020)",
        "(Smith & Jones, 2021)",
        "(van der Berg et al., 2024)",
        "(de Vries, 2020)",
        "(von Neumann 1945)",
        "(Inman, 2023)",
        "(Martin, 2022)",
        "[1]",
        "[1, 2]",
        "[@key]",
        "doi:10.1000/x",
        "arXiv:2401.00001",
        "[link](https://example.org/doc)",
    ],
)
def test_real_citations_still_pass_strict(tmp_path, marker):
    sentence = f"Revenue grew 40% {marker}."
    path = tmp_path / "cited.md"
    path.write_text(sentence + "\n", encoding="utf-8")
    data = json.loads(run(str(path), "--json").stdout)
    assert by_sentence(data)[sentence]["citation_present"] is True
    assert run(str(path), "--strict").returncode == 0


@pytest.mark.parametrize(
    "sentence,expected_reasons",
    [
        ("The contract costs $500.", ["currency"]),
        ("The license costs $12024.", ["currency"]),
        ("The license costs USD 12024.", ["currency"]),
        ("Funding reached €1,250,000.50.", ["currency"]),
        ("The budget hit £2.5 billion.", ["currency"]),
        ("The grant reached $10m.", ["currency"]),
        ("The package costs 10kUSD.", ["currency"]),
        ("Budget was 5mUSD.", ["currency"]),
        ("It costs $10 more.", ["currency", "comparative"]),
        ("It costs $10 more than before.", ["currency", "comparative"]),
    ],
)
def test_multi_digit_prefix_currency_not_split(tmp_path, sentence, expected_reasons):
    path = tmp_path / "doc.md"
    path.write_text(sentence + "\n", encoding="utf-8")
    data = json.loads(run(str(path), "--json").stdout)
    claims = by_sentence(data)
    assert claims[sentence]["reasons"] == expected_reasons
    assert run(str(path), "--strict").returncode == 1


def test_single_line_triple_backtick_span_is_not_a_fence(tmp_path):
    text = "```inline``` Regular 50% sentence.\n\nLater revenue rose 20%.\n"
    claims = by_sentence(ledger(tmp_path, text))
    assert claims["```inline``` Regular 50% sentence."]["reasons"] == ["percent"]
    assert claims["Later revenue rose 20%."]["reasons"] == ["percent"]


def test_four_backtick_fence_ignores_inner_three_backticks_and_info_closers(tmp_path):
    text = (
        "````markdown\n"
        "```python\n"
        "speedup = 90%\n"
        "```\n"
        "````still-open\n"
        "Users always win.\n"
        "````\n"
        "Revenue grew 50%.\n"
    )
    data = ledger(tmp_path, text)
    assert [c["sentence"] for c in data["claims"]] == ["Revenue grew 50%."]
    assert data["claims"][0]["line"] == 8


def test_four_space_indented_backticks_do_not_open_fence(tmp_path):
    text = "    ```\n\nRevenue grew 50%.\n"
    data = ledger(tmp_path, text)
    assert [c["sentence"] for c in data["claims"]] == ["Revenue grew 50%."]


def test_fence_indented_under_a_list_item_is_skipped(tmp_path):
    text = (
        "1. Install the tool:\n\n"
        "    ```python\n"
        "    import x\n\n"
        "    speedup = 50  # 50% faster than v1\n"
        "    ```\n\n"
        "2. Revenue grew 50%.\n"
    )
    data = ledger(tmp_path, text)
    assert [(c["line"], c["sentence"]) for c in data["claims"]] == [(9, "Revenue grew 50%.")]


@pytest.mark.parametrize(
    "sentence",
    [
        "Use ``x = 100%`` in the config.",
        "Use ``a `b` 100%`` in the config.",
        "Use ```value = 50%``` in the config.",
        "Unmatched `` then `99%` and clean prose.",
    ],
)
def test_multi_backtick_inline_code_spans_are_stripped(tmp_path, sentence):
    assert ledger(tmp_path, sentence + "\n")["claims"] == []


def test_unmatched_backticks_do_not_hide_claims(tmp_path):
    sentence = "Unmatched `` backticks leave 50% visible."
    claims = by_sentence(ledger(tmp_path, sentence + "\n"))
    assert claims[sentence]["reasons"] == ["percent"]


def test_multiline_html_comment_is_skipped_with_accurate_line_numbers(tmp_path):
    text = "<!--\nDraft note: 90% faster.\n-->\nClean sentence.\nRevenue grew 50%.\n"
    data = ledger(tmp_path, text)
    assert [c["sentence"] for c in data["claims"]] == ["Revenue grew 50%."]
    assert data["claims"][0]["line"] == 5


def test_html_comment_and_fence_interactions(tmp_path):
    text = (
        "<!--\n"
        "```python\n"
        "-->\n"
        "```html\n"
        "<!--\n"
        "```\n"
        "Revenue grew 50%.\n"
    )
    data = ledger(tmp_path, text)
    assert [c["sentence"] for c in data["claims"]] == ["Revenue grew 50%."]
    assert data["claims"][0]["line"] == 7


@pytest.mark.parametrize(
    "text,expected_line,expected_reason",
    [
        ("HTML comments start with `<!--` in Markdown.\n\nRevenue grew 50% in 2024.\n", 3, "percent"),
        ("## Ignoring `<!--` comments\n\nRevenue grew 50% in 2024.\n", 3, "percent"),
        ("Comments open with `<!--`.\n\nRevenue grew 50% in 2024.\n\nThey close with `-->`.\n", 3, "percent"),
        ("Use `<!--` to comment out 50% of `-->` tags.\n", 1, "percent"),
        ("Use ``<!--`` in Markdown.\n\nRevenue grew 50% in 2024.\n", 3, "percent"),
        ("| `<!--` | opens |\n\nRevenue grew 50% in 2024.\n", 3, "percent"),
    ],
)
def test_inline_code_comment_delimiters_do_not_hide_claims(tmp_path, text, expected_line, expected_reason):
    path = tmp_path / "doc.md"
    path.write_text(text, encoding="utf-8")
    proc = run(str(path), "--json")
    assert proc.returncode == 0, proc.stderr
    data = json.loads(proc.stdout)
    assert len(data["claims"]) == 1, data
    assert data["claims"][0]["line"] == expected_line
    assert expected_reason in data["claims"][0]["reasons"]
    assert run(str(path), "--strict").returncode == 1


def test_unmatched_backtick_before_real_html_comment_still_strips_comment(tmp_path):
    path = tmp_path / "doc.md"
    path.write_text("Unmatched ` before <!-- hidden 90% --> visible 50%.\n", encoding="utf-8")
    data = json.loads(run(str(path), "--json").stdout)
    assert len(data["claims"]) == 1, data
    assert "90%" not in data["claims"][0]["sentence"]
    assert data["claims"][0]["reasons"] == ["percent"]
    assert run(str(path), "--strict").returncode == 1


def test_utf8_bom_frontmatter_file_and_stdin(tmp_path):
    text = "\ufeff---\ntitle: 2025 report\n---\nClean sentence.\nRevenue grew 50%.\n"
    data = ledger(tmp_path, text)
    assert [c["sentence"] for c in data["claims"]] == ["Revenue grew 50%."]
    assert data["claims"][0]["line"] == 5

    proc = run("-", "--json", stdin="\ufeff---\ntitle: 2025 report\n---\nClean sentence.\n")
    assert proc.returncode == 0, proc.stderr
    stdin_data = json.loads(proc.stdout)
    assert stdin_data["claims"] == []
    assert stdin_data["sentences_total"] == 1


def test_prose_between_horizontal_rules_is_not_eaten_as_frontmatter(tmp_path):
    text = "---\nRevenue grew 40% in 2024.\n---\nClean sentence.\n"
    data = ledger(tmp_path, text)
    assert [c["sentence"] for c in data["claims"]] == ["Revenue grew 40% in 2024."]
    assert data["claims"][0]["line"] == 2


def test_frontmatter_keys_with_spaces_are_skipped(tmp_path):
    text = "---\ntitle: Quarterly note\nLast updated: 2024-01-02\n---\nRevenue grew 40%.\n"
    data = ledger(tmp_path, text)
    assert [(c["line"], c["sentence"]) for c in data["claims"]] == [(5, "Revenue grew 40%.")]


def test_directory_and_unreadable_file_exit_2_cleanly(tmp_path):
    proc_dir = run(str(tmp_path))
    assert proc_dir.returncode == 2
    assert proc_dir.stderr.startswith("[FLAG]")
    assert "Traceback" not in proc_dir.stderr

    if hasattr(os, "geteuid") and os.geteuid() != 0:
        locked = tmp_path / "locked.md"
        locked.write_text("Revenue grew 40%.\n", encoding="utf-8")
        locked.chmod(0o000)
        try:
            proc_perm = run(str(locked))
            assert proc_perm.returncode == 2
            assert proc_perm.stderr.startswith("[FLAG]")
            assert "Traceback" not in proc_perm.stderr
        finally:
            locked.chmod(0o644)


# --- unspaced units, narrative citations, contracted first-person negatives --


@pytest.mark.parametrize(
    "sentence",
    [
        "Latency dropped to 42ms.",
        "The server uses 16GB of RAM.",
        "The model handles 50k requests.",
        "Peak draw was 120W.",
        "Latency fell by 3.5x.",
        "Throughput reached 1,200x baseline.",
        "Throughput hit 10GB/s on local disk.",
        "The cache holds 512MiB of state.",
        "Clock speed reached 3.6GHz.",
        "The interval is 250us and 50ns.",
        "The sample weighed 2.5kg and held 500mL.",
        "Padding is 16px with 1.5rem spacing.",
        "The motor draws 500mA at 12V.",
        "Distance is 5km in 30min.",
        "Dataset holds 1.5M rows and 2B tokens.",
        "Latency stays in the 20ms-50ms band.",
    ],
)
def test_unspaced_number_unit_measurements_are_flagged(tmp_path, sentence):
    claims = by_sentence(ledger(tmp_path, sentence + "\n"))
    assert sentence in claims, f"not flagged: {sentence!r}"
    assert "number" in claims[sentence]["reasons"]


@pytest.mark.parametrize(
    "sentence",
    [
        "Use sha256 to check the digest.",
        "The formula for water is h2o.",
        "Build the binary for x86_64 targets.",
        "Enable HTTP/2 on the gateway.",
        "Upgrade from v2 to v3.2 today.",
        "Schedule a 3-day workshop.",
        "Connect over 5G with 3D renderers.",
        "Check the 100ms_avg column in the schema.",
        "Use 2x4 boards for the frame.",
    ],
)
def test_identifiers_and_hyphenated_tokens_are_not_flagged_as_numbers(tmp_path, sentence):
    assert ledger(tmp_path, sentence + "\n")["claims"] == []


@pytest.mark.parametrize(
    "sentence,expected_reason",
    [
        ("Lee (2022) reported a 40% speedup.", "percent"),
        ("Smith et al. (2024) found latency dropped to 42ms.", "number"),
        ("Smith & Jones (2021) showed accuracy rose by 5%.", "percent"),
        ("Smith and Jones (2021) noted throughput hit 10GB/s.", "number"),
        ("O'Connor (2023a) noted a 3.5x speedup.", "number"),
        ("O\u2019Connor (2023a) noted a 3.5x speedup.", "number"),
        ("van der Berg et al. (2024) measured 16GB peak usage.", "number"),
        ("Lee's (2022) benchmark reached 50k requests.", "number"),
        ("Smith et al.'s (2024) method saves 120W.", "number"),
        ("He (2016) reported 10% lower error.", "percent"),
        ("Lee (2022, p. 14) reported a 20% gain.", "percent"),
        ("Lee (2022) and Chen (2023) observed a 15% drop.", "percent"),
    ],
)
def test_narrative_author_year_citations_are_recognized_and_pass_strict(tmp_path, sentence, expected_reason):
    path = tmp_path / "cited.md"
    path.write_text(sentence + "\n", encoding="utf-8")
    data = json.loads(run(str(path), "--json").stdout)
    claim = by_sentence(data)[sentence]
    assert claim["citation_present"] is True
    assert expected_reason in claim["reasons"]
    assert "date" not in claim["reasons"]
    assert run(str(path), "--strict").returncode == 0


def test_narrative_citation_year_alone_is_not_flagged_as_date(tmp_path):
    sentence = "Lee (2022) described the protocol."
    assert ledger(tmp_path, sentence + "\n")["claims"] == []


@pytest.mark.parametrize(
    "sentence",
    [
        "In (2022) revenue grew 40%.",
        "The (2022) report showed 40% growth.",
        "Since (2022) latency fell 40%.",
        "During Spring (2024) costs grew 40%.",
        "In March (2024) sales rose 40%.",
        "In FY (2024) revenue grew 40%.",
        "Report (2022) showed 40% growth.",
        "Updated (2024) benchmarks rose 40%.",
        "The office moved (2022) with 40% lower rent.",
        "Using iPhone (2022) lifted share 40%.",
    ],
)
def test_non_author_narrative_year_phrases_are_not_citations(tmp_path, sentence):
    path = tmp_path / "uncited.md"
    path.write_text(sentence + "\n", encoding="utf-8")
    data = json.loads(run(str(path), "--json").stdout)
    claim = by_sentence(data)[sentence]
    assert claim["citation_present"] is False
    assert "percent" in claim["reasons"]
    assert "date" in claim["reasons"]
    assert run(str(path), "--strict").returncode == 1


@pytest.mark.parametrize(
    "sentence",
    [
        "I've never used Terraform in production.",
        "I\u2019ve never led a security audit.",
        "I've not configured automated backups.",
        "I\u2019ve not deployed a production cluster.",
        "We've never tested the failover path.",
        "We\u2019ve not audited the staging hosts.",
        "I've no experience with kernel modules.",
    ],
)
def test_contracted_first_person_negatives_are_flagged(tmp_path, sentence):
    claims = by_sentence(ledger(tmp_path, sentence + "\n"))
    assert sentence in claims, f"not flagged: {sentence!r}"
    assert "first-person-negative" in claims[sentence]["reasons"]


@pytest.mark.parametrize(
    "sentence",
    [
        "I've used Terraform in staging.",
        "We've noticed a typo in the draft.",
        "I've nothing else to add.",
    ],
)
def test_contracted_first_person_non_negatives_are_not_flagged(tmp_path, sentence):
    assert ledger(tmp_path, sentence + "\n")["claims"] == []
