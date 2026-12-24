"""Consumer-visible behavior of the anti-slop-editing helper scripts.

The scripts run as subprocesses, the way an agent or a user runs them.
"""
import json
import subprocess
import sys
from pathlib import Path

import pytest

SKILL_ROOT = Path(__file__).resolve().parents[2] / "skills" / "anti-slop-editing"
SCAN = SKILL_ROOT / "scripts" / "slop_scan.py"
DIFF = SKILL_ROOT / "scripts" / "fact_diff.py"
FIX = Path(__file__).resolve().parent / "fixtures"


def run(script, *args, stdin=None):
    return subprocess.run([sys.executable, str(script), *args], input=stdin,
                          capture_output=True, text=True, timeout=60)


def scan_json(path_or_none, *args, stdin=None):
    cmd = [*args, "--json"]
    if path_or_none is not None:
        cmd.append(str(path_or_none))
    proc = run(SCAN, *cmd, stdin=stdin)
    assert proc.returncode == 0, proc.stderr
    return json.loads(proc.stdout)


def write(tmp_path, name, text):
    path = tmp_path / name
    path.write_text(text, encoding="utf-8")
    return path


def patterns(result):
    return {f["pattern"] for f in result["findings"]}


def test_true_positives_cover_the_families():
    result = scan_json(FIX / "slop_sample.md")
    families = {f["family"] for f in result["findings"]}
    assert {"lexical", "framing", "contrast", "puffery", "ending", "residue"} <= families
    by_pattern = {f["pattern"]: f for f in result["findings"]}
    assert by_pattern["delve"]["line"] == 3 and by_pattern["delve"]["text"].lower() == "delve"
    assert by_pattern["era-opener"]["line"] == 3
    assert by_pattern["not-just"]["line"] == 5
    assert by_pattern["vague-attribution"]["line"] == 7
    assert by_pattern["closing-formula"]["line"] == 9
    assert by_pattern["chat-closer"]["line"] == 11
    assert "game-changer" in {f["text"] for f in result["findings"] if f["pattern"] == "promo-wording"}


def test_every_finding_names_the_exception_to_consider():
    result = scan_json(FIX / "slop_sample.md")
    for f in result["findings"]:
        assert set(f) >= {"line", "col", "family", "pattern", "text", "consider", "strength"}
        assert f["consider"].strip() and f["line"] >= 1 and f["col"] >= 1
        assert f["strength"] in {"strong", "weak"}


def test_json_shape_and_exit_code_with_findings():
    proc = run(SCAN, "--json", str(FIX / "slop_sample.md"))
    assert proc.returncode == 0
    data = json.loads(proc.stdout)
    assert set(data) >= {"profile", "words", "findings", "summary", "notes", "file"}
    assert set(data["summary"]) == {"total", "per_1000_words", "by_family"}
    assert data["summary"]["total"] == len(data["findings"])
    assert data["profile"] == "professional"


def test_human_output_uses_ascii_markers():
    proc = run(SCAN, str(FIX / "slop_sample.md"))
    assert proc.returncode == 0
    assert "[FLAG]" in proc.stdout and "-> consider:" in proc.stdout
    assert "candidates, not verdicts" in proc.stdout
    proc.stdout.encode("ascii")


def test_protected_regions_are_not_scanned():
    result = scan_json(FIX / "protected.md")
    assert result["findings"] == [], result["findings"]


def test_chat_residue_inside_quotes_and_code_is_also_skipped(tmp_path):
    path = write(tmp_path, "q.md", 'He wrote "I hope this helps!" in the margin.\n\n`Certainly!` is a string.\n')
    assert scan_json(path)["findings"] == []


def test_inline_triple_backtick_at_line_start_does_not_open_fence(tmp_path):
    text = "```foo``` is an example.\n\nWe delve into the pivotal tapestry.\n"
    result = scan_json(write(tmp_path, "inline_fence.md", text))
    by_pat = {f["pattern"]: f for f in result["findings"]}
    assert {"delve", "tapestry"} <= set(by_pat)
    assert by_pat["delve"]["line"] == 3 and by_pat["tapestry"]["line"] == 3

    same_line = "```delve``` is an example. We delve here.\n"
    hits = [f for f in scan_json(write(tmp_path, "same_line.md", same_line))["findings"] if f["pattern"] == "delve"]
    assert len(hits) == 1 and hits[0]["line"] == 1 and hits[0]["col"] > 12

    multi = "Keep ``a `delve` b`` and ```c ``tapestry`` d``` clean, then delve.\n"
    found = scan_json(write(tmp_path, "multi_bt.md", multi))["findings"]
    assert [(f["pattern"], f["line"]) for f in found] == [("delve", 1)]

    unmatched = "Stray ` here.\n\nWe delve into the tapestry.\n\nAnother ` here.\n"
    assert {"delve", "tapestry"} <= patterns(scan_json(write(tmp_path, "unmatched_bt.md", unmatched)))


def test_nested_four_backtick_fence_and_commonmark_fence_rules(tmp_path):
    nested = (
        "````markdown\n"
        "```python\n"
        "# We delve into the pivotal tapestry.\n"
        "```\n"
        "````still-open\n"
        "# Another game-changer here.\n"
        "~~~~\n"
        "    ````\n"
        "# Still inside outer fence: delve.\n"
        "````   \n"
        "We delve outside.\n"
    )
    found = scan_json(write(tmp_path, "nested.md", nested))["findings"]
    assert [(f["pattern"], f["line"]) for f in found] == [("delve", 11)]

    tilde = (
        "~~~python\n"
        "```\n"
        "# We delve into the pivotal tapestry.\n"
        "~~~still-open\n"
        "# Another game-changer.\n"
        "~~~~\n"
        "We delve outside.\n"
    )
    found_tilde = scan_json(write(tmp_path, "tilde.md", tilde))["findings"]
    assert [(f["pattern"], f["line"]) for f in found_tilde] == [("delve", 7)]

    indented_top = "    ```\n\nWe delve here.\n"
    found_top = scan_json(write(tmp_path, "indented_top.md", indented_top))["findings"]
    assert [(f["pattern"], f["line"]) for f in found_top] == [("delve", 3)]

    list_fence = (
        "1. Run:\n\n"
        "    ```python\n"
        "    # We delve into the pivotal tapestry.\n"
        "    ```\n\n"
        "2. We delve here.\n"
    )
    found_list = scan_json(write(tmp_path, "list_fence.md", list_fence))["findings"]
    assert [(f["pattern"], f["line"]) for f in found_list] == [("delve", 7)]


def test_top_of_file_horizontal_rules_vs_yaml_frontmatter(tmp_path):
    rules_prose = "---\n\nWe delve into the pivotal tapestry.\n\n---\n\nPlain closing sentence.\n"
    found = scan_json(write(tmp_path, "rules.md", rules_prose))["findings"]
    by_pat = {f["pattern"]: f for f in found}
    assert {"delve", "tapestry"} <= set(by_pat)
    assert by_pat["delve"]["line"] == 3

    rules_colon = "---\nHere's the thing: we delve into the tapestry.\n---\n"
    assert {"staged-reveal", "delve", "tapestry"} <= patterns(scan_json(write(tmp_path, "rules_colon.md", rules_colon)))

    rules_heading = "---\n\n# Section one\n\nNote: we delve into the tapestry.\n---\n"
    assert {"delve", "tapestry"} <= patterns(scan_json(write(tmp_path, "rules_heading.md", rules_heading)))

    empty_rules = "---\n---\nWe delve here.\n"
    assert [(f["pattern"], f["line"]) for f in scan_json(write(tmp_path, "empty_rules.md", empty_rules))["findings"]] == [
        ("delve", 3)
    ]

    real_fm = (
        "---\n"
        "# leading comment\n"
        'title: "delve"\n'
        "description: |\n"
        "  pivotal tapestry\n"
        "  ---\n"
        "tags:\n"
        "  - delve\n"
        "- game-changer\n"
        "---\n\n"
        "We delve outside.\n"
    )
    assert [(f["pattern"], f["line"]) for f in scan_json(write(tmp_path, "real_fm.md", real_fm))["findings"]] == [
        ("delve", 12)
    ]

    dots_fm = "---\nauthor: delve\n...\n\nWe delve outside.\n"
    assert [(f["pattern"], f["line"]) for f in scan_json(write(tmp_path, "dots_fm.md", dots_fm))["findings"]] == [
        ("delve", 5)
    ]

    long_fm = "\n".join(["---"] + [f"field_{i}: delve" for i in range(110)] + ["---", "", "We delve outside.", ""])
    assert [(f["pattern"], f["line"]) for f in scan_json(write(tmp_path, "long_fm.md", long_fm))["findings"]] == [
        ("delve", 114)
    ]


def test_inline_code_html_comment_delimiters_and_real_html_comments(tmp_path):
    backticked = (
        "Use `<!--` to open a comment.\n\n"
        "We delve into the pivotal tapestry.\n\n"
        "Use `-->` to close it.\n"
    )
    found = scan_json(write(tmp_path, "bt_comment.md", backticked))["findings"]
    by_pat = {f["pattern"]: f for f in found}
    assert {"delve", "tapestry"} <= set(by_pat)
    assert by_pat["delve"]["line"] == 3 and by_pat["tapestry"]["line"] == 3

    multi_bt = "Use ``<!--`` and `` `<!--` `` then delve into ``-->`` and `` `-->` ``.\n"
    assert [(f["pattern"], f["line"]) for f in scan_json(write(tmp_path, "multi_bt_comment.md", multi_bt))["findings"]] == [
        ("delve", 1)
    ]

    real_comment = "<!-- delve into the pivotal tapestry -->\nWe delve here.\n"
    assert [(f["pattern"], f["line"]) for f in scan_json(write(tmp_path, "real_comment.md", real_comment))["findings"]] == [
        ("delve", 2)
    ]

    multiline_comment = "<!--\ndelve into the tapestry\n\ngame-changer\n-->\nWe delve here.\n"
    assert [(f["pattern"], f["line"]) for f in scan_json(write(tmp_path, "ml_comment.md", multiline_comment))["findings"]] == [
        ("delve", 6)
    ]

    tick_in_comment = "<!-- note with unmatched ` backtick -->\nWe delve here.\nUse `tapestry`.\n"
    assert [(f["pattern"], f["line"]) for f in scan_json(write(tmp_path, "tick_in_comment.md", tick_in_comment))["findings"]] == [
        ("delve", 2)
    ]

    tick_before_comment = "A stray ` before <!-- hidden delve --> visible tapestry.\n"
    assert [(f["pattern"], f["line"]) for f in scan_json(write(tmp_path, "tick_before_comment.md", tick_before_comment))["findings"]] == [
        ("tapestry", 1)
    ]

    fence_comment_mix = (
        "<!--\n"
        "```python\n"
        "-->\n"
        "```html\n"
        "<!--\n"
        "```\n"
        "We delve here.\n"
    )
    assert [(f["pattern"], f["line"]) for f in scan_json(write(tmp_path, "mix.md", fence_comment_mix))["findings"]] == [
        ("delve", 7)
    ]

    multiline_bt = (
        "Use `delve\n"
        "<!--` here.\n\n"
        "We delve into the tapestry.\n\n"
        "Use `-->`.\n"
    )
    found_ml = scan_json(write(tmp_path, "ml_bt.md", multiline_bt))["findings"]
    assert [(f["pattern"], f["line"]) for f in found_ml] == [("delve", 4), ("tapestry", 4)]


def test_clean_text_is_a_no_op():
    proc = run(SCAN, str(FIX / "clean.md"))
    assert proc.returncode == 0
    assert "[OK]" in proc.stdout and "[FLAG]" not in proc.stdout
    result = scan_json(FIX / "clean.md")
    assert result["findings"] == [] and result["summary"]["total"] == 0 and result["summary"]["by_family"] == {}


def test_profile_effect_on_engineering_vocabulary(tmp_path):
    path = write(tmp_path, "eng.md", "We leverage a seamless pipeline. The proxy serves as a gateway.\n")
    professional = patterns(scan_json(path, "--profile", "professional"))
    technical = patterns(scan_json(path, "--profile", "technical"))
    assert {"leverage-verb", "seamless", "copula-avoidance"} <= professional
    assert not ({"leverage-verb", "seamless", "copula-avoidance"} & technical)


def test_casual_profile_reports_only_chat_residue(tmp_path):
    path = write(tmp_path, "c.md", "We delve into the pivotal tapestry. In conclusion, it's not just a plan, it's a shift.\n\n[Insert name]\n")
    assert patterns(scan_json(path, "--profile", "professional")) >= {"delve", "closing-formula", "not-just", "placeholder"}
    assert patterns(scan_json(path, "--profile", "casual")) == {"placeholder"}


def test_academic_profile_adds_paper_openers(tmp_path):
    path = write(tmp_path, "a.md", "In recent years, the field has grown quickly.\n")
    assert "academic-opener" in patterns(scan_json(path, "--profile", "academic"))
    assert "academic-opener" not in patterns(scan_json(path, "--profile", "professional"))


def test_documented_exceptions_are_not_reported(tmp_path):
    text = (
        "In today's meeting we agreed to ship on Friday. "
        "The test harness runs nightly. "
        "The effect was statistically significant. "
        "That was a crucial step.\n\n"
        "Studies show that sleep matters (Walker, 2017). "
        "Moreover, the second run was faster.\n"
    )
    result = scan_json(write(tmp_path, "e.md", text))
    assert result["findings"] == [], result["findings"]


def test_stock_phrases_are_reported_when_the_exception_does_not_apply(tmp_path):
    text = "We harness the power of data. Studies show that sleep matters. In today's fast-paced world, speed wins.\n"
    found = patterns(scan_json(write(tmp_path, "p.md", text)))
    assert {"harness-verb", "vague-attribution", "era-opener"} <= found


def test_tier2_words_count_only_as_a_cluster(tmp_path):
    single = scan_json(write(tmp_path, "s.md", "This is a crucial decision for the team.\n"))
    assert "tier2-word" not in patterns(single)
    cluster = scan_json(write(tmp_path, "c.md", "This crucial decision offers valuable insights and effectively helps the team.\n"))
    assert [f["text"].lower() for f in cluster["findings"] if f["pattern"] == "tier2-word"] == [
        "crucial", "valuable", "insights", "effectively"]


def test_transition_openers_need_three(tmp_path):
    two = scan_json(write(tmp_path, "t2.md", "Moreover, it ran. Furthermore, it passed.\n"))
    three = scan_json(write(tmp_path, "t3.md", "Moreover, it ran. Furthermore, it passed. Additionally, it shipped.\n"))
    assert "transition-opener" not in patterns(two)
    assert sum(1 for f in three["findings"] if f["pattern"] == "transition-opener") == 3


def test_em_dash_density_threshold_and_profiles(tmp_path):
    many = write(tmp_path, "many.md", "The launch \u2014 delayed twice \u2014 finally shipped \u2014 and the team \u2014 tired but proud \u2014 went home.\n")
    one = write(tmp_path, "one.md", "We shipped late \u2014 twice \u2014 and said so in the notes we published after the release went out to everyone.\n")
    assert sum(1 for f in scan_json(many)["findings"] if f["pattern"] == "em-dash-density") == 5
    assert "em-dash-density" not in patterns(scan_json(one))
    assert "em-dash-density" not in patterns(scan_json(many, "--profile", "casual"))


def test_em_dash_in_bold_term_list_is_exempt(tmp_path):
    text = "- **Alpha** \u2014 first\n- **Beta** \u2014 second\n- **Gamma** \u2014 third\n- **Delta** \u2014 fourth\n"
    assert "em-dash-density" not in patterns(scan_json(write(tmp_path, "l.md", text)))


def ban_json(path, *marks):
    proc = run(SCAN, "--json", *[a for m in marks for a in ("--ban", m)], str(path))
    return proc.returncode, json.loads(proc.stdout)


def test_ban_lists_every_banned_mark_including_character_references(tmp_path):
    text = ("We stopped; the rest waited.\n"
            "One rule: test first \u2014 then ship -- always.\n"
            "Ask R&D; they decide &#59; then &mdash; done.\n")
    code, data = ban_json(write(tmp_path, "b.md", text), "semicolon", "colon", "em-dash")
    assert code == 1
    assert [(b["line"], b["mark"]) for b in data["banned"]] == [
        (1, "semicolon"), (2, "colon"), (2, "em-dash"), (2, "em-dash"), (3, "semicolon"), (3, "semicolon"),
        (3, "em-dash")]
    code, data = ban_json(write(tmp_path, "b.md", text), "colon")
    assert code == 1 and {b["mark"] for b in data["banned"]} == {"colon"}
    assert "banned" not in scan_json(write(tmp_path, "b.md", text))


def test_ban_ignores_syntax_and_protected_regions(tmp_path):
    text = ('---\ntitle: "Notes: draft"\n---\n'
            "We met at 10:30 and kept a 1:2 ratio. Fish &amp; chips.\n"
            "Write to mailto:a@b.org, open C:\\temp, run `a:b; c` or see https://x.org/a:b;c here.\n"
            'He said "wait: no; never" and left.\n'
            "> Quoted: kept; as written \u2014 always.\n\n"
            "| Item | Note |\n|:-----|-----:|\n| Pens | \u2014 |\n\n"
            "[1]: https://example.org/ref\n")
    code, data = ban_json(write(tmp_path, "s.md", text), "colon", "semicolon", "em-dash")
    assert (code, data["banned"]) == (0, [])


def test_rhythm_patterns_and_technical_skip(tmp_path):
    opener = write(tmp_path, "o.md", "We tested the cache. We measured the latency. We compared the results. We wrote the report.\n")
    assert "same-opener-run" in patterns(scan_json(opener))
    frag = write(tmp_path, "f.md", "Fast. Cheap. Reliable. Done.\n")
    assert "fragment-run" in patterns(scan_json(frag))
    uniform = write(tmp_path, "u.md", (
        "The first batch of records arrived late on Monday after the upstream export failed twice. "
        "The second batch of records arrived early on Tuesday once the upstream export was fixed properly. "
        "The third batch of records arrived late on Wednesday because the network link dropped again. "
        "The fourth batch of records arrived on Thursday after the manual import finally succeeded.\n"))
    assert "uniform-length-run" in patterns(scan_json(uniform))
    assert not {f["family"] for f in scan_json(uniform, "--profile", "technical")["findings"]} & {"rhythm"}
    assert not {f["family"] for f in scan_json(FIX / "clean.md")["findings"]} & {"rhythm"}


def test_format_patterns(tmp_path):
    text = (
        "## \U0001F680 What this means\n\n"
        "We think **speed**, **safety** and **cost** all matter here.\n\n"
        "- **Speed**: fast\n- **Safety**: safe\n- **Cost**: low\n\n"
        "#ai #tech #future #growth #innovation\n"
    )
    path = write(tmp_path, "fmt.md", text)
    found = patterns(scan_json(path))
    assert {"heading-emoji", "decorative-bold", "label-bullet-list", "hashtag-block"} <= found
    tech = patterns(scan_json(path, "--profile", "technical"))
    assert "decorative-bold" not in tech and "label-bullet-list" not in tech


def test_residue_family_details(tmp_path):
    text = (
        "Here is a revised version of your paragraph:\n\n"
        "As of my last knowledge update, the API was stable. See the source:oaicite:0 for more.\n\n"
        "Read more at https://example.com/post?utm_source=chatgpt.com and https://example.com/post.\n\n"
        "Zero\u200bwidth here.\n"
    )
    result = scan_json(write(tmp_path, "r.md", text))
    found = {f["pattern"]: f for f in result["findings"]}
    assert {"rewrite-wrapper", "assistant-self-reference", "citation-leak", "ai-referral-parameter", "hidden-character"} <= set(found)
    assert found["ai-referral-parameter"]["line"] == 5


RHETORICAL_SETUPS = [
    ("The best part? It runs offline.", "colon-reveal"),
    ("We're thrilled to announce Tidewater 2.4.", "announced-feeling"),
    ("Lumen isn't just a search tool, it's a movement.", "not-just"),
    ("Let us know in the comments what you think.", "engagement-bait"),
    ("The best part: it learns from every correction.", "colon-reveal"),
    ("We tried it. Plot twist: it was faster.", "colon-reveal"),
    ("Here's the thing: nobody reads changelogs.", "staged-reveal"),
    ("The kicker: they still break builds.", "staged-reveal"),
    ("The result? Faster builds.", "staged-reveal"),
    ("What if I told you the cache was the problem?", "scenario-opener"),
    ("Why does this matter? Because every second counts.", "self-answered-question"),
    ("What changed? Nothing.", "self-answered-fragment"),
    ("So why should you care?", "rhetorical-question"),
    ("The release underscored our commitment to developer productivity.", "underscore-verb"),
    ("The release underscored our commitment to developer productivity.", "commitment-claim"),
    ("We shipped on time, underscoring our commitment to quality.", "trailing-rider"),
    ("Sit with that for a moment.", "performed-insight"),
    ("Meet Flowdesk, your new favorite dashboard.", "launch-intro"),
    ("This is a major step forward for AI infrastructure.", "madlib-step"),
    ("I want to be upfront: the sample was small.", "narrated-candor"),
    ("While the results are impressive, accuracy remains a challenge.", "false-concession"),
    ("Trust is the currency of good teams.", "aphorism-formula"),
    ("We conducted an analysis of the logs.", "nominalization"),
    ("He is associated with the leadership of ExampleCorp.", "vague-association"),
    ("The tool replaces the old one (and, increasingly, the new one).", "parenthetical-hedge"),
    ("It has sane defaults and ships batteries included.", "dev-slogan"),
]


@pytest.mark.parametrize("text,expected", RHETORICAL_SETUPS)
def test_rhetorical_setups_and_puffery_are_reported(tmp_path, text, expected):
    assert expected in patterns(scan_json(write(tmp_path, "s.md", text + "\n")))


@pytest.mark.parametrize("profile", ["technical", "academic"])
def test_underscore_verb_is_reported_where_the_character_is_skipped(tmp_path, profile):
    path = write(tmp_path, "u.md", "The release underscored our commitment to developers.\n\nUse an underscore_name here.\n")
    found = [f for f in scan_json(path, "--profile", profile)["findings"] if f["pattern"] == "underscore-verb"]
    assert [f["line"] for f in found] == [1]


def test_rhetorical_exceptions_are_not_reported(tmp_path):
    text = (
        "Do you want the short version or the long one? I can do either.\n\n"
        "The best part of the trip was the ferry. Result: 42 ms. Pro tip: back up first.\n\n"
        "What changed? The cache size, from 64 MB to 128 MB.\n\n"
        "What do you need from finance before Friday? Who owns the rollout?\n\n"
        "We kept our commitment: every refund went out within 30 days.\n\n"
        "## Performance\n\nSpeed matters most for checkout pages, where each 100 ms cost 1% of orders.\n"
    )
    result = scan_json(write(tmp_path, "e.md", text))
    assert result["findings"] == [], result["findings"]


def test_question_runs_and_heading_echo(tmp_path):
    runs = write(tmp_path, "q.md", "Do I know how it works? Where it breaks? Which corners it cut?\n")
    assert "question-run" in patterns(scan_json(runs))
    assert "question-run" not in patterns(scan_json(runs, "--profile", "technical"))
    echo = write(tmp_path, "h.md", "## Performance\n\nSpeed matters.\n\nWhen users hit a slow page, they leave.\n")
    assert "heading-echo" in patterns(scan_json(echo))
    real = write(tmp_path, "h2.md", "## Performance\n\nSpeed matters.\n")
    assert "heading-echo" not in patterns(scan_json(real))


def test_affective_adverbs_count_only_as_a_cluster(tmp_path):
    one = scan_json(write(tmp_path, "a1.md", "Surprisingly, the old build was faster.\n"))
    two = scan_json(write(tmp_path, "a2.md", "Surprisingly, it ran. Interestingly, it passed.\n"))
    assert "affective-adverb" not in patterns(one) and "affective-adverb" in patterns(two)


def test_vague_association_is_professional_only(tmp_path):
    path = write(tmp_path, "v.md", "Smoking is associated with lung cancer.\n")
    assert "vague-association" in patterns(scan_json(path))
    assert "vague-association" not in patterns(scan_json(path, "--profile", "academic"))


def test_document_ask_markers_are_not_placeholders(tmp_path):
    result = scan_json(write(tmp_path, "m.md", "The budget was [ASK AUTHOR: amount] last year. See [VERIFY: source].\n"))
    assert "placeholder" not in patterns(result)


def test_density_summary(tmp_path):
    result = scan_json(write(tmp_path, "d.md", "We delve into five topics today.\n"))
    assert result["words"] == 6
    assert result["summary"]["total"] == 1
    assert result["summary"]["per_1000_words"] == 166.7
    assert result["summary"]["by_family"]["lexical"] == {"count": 1, "per_1000_words": 166.7}


def test_non_english_text_gets_a_note(tmp_path):
    vi = "Ch\u00fang t\u00f4i \u0111\u00e3 ho\u00e0n th\u00e0nh vi\u1ec7c di chuy\u1ec3n d\u1eef li\u1ec7u trong ba ng\u00e0y v\u00e0 ki\u1ec3m tra t\u1eebng l\u00f4 b\u1eb1ng checksum.\n"
    result = scan_json(write(tmp_path, "vi.md", vi))
    assert any("English only" in n for n in result["notes"])
    assert scan_json(FIX / "clean.md")["notes"] == []


def test_reads_stdin_and_never_modifies_input(tmp_path):
    path = write(tmp_path, "orig.md", "We delve into it.\n")
    before = path.read_bytes()
    result = scan_json(None, stdin=path.read_text(encoding="utf-8"))
    assert result["file"] == "<stdin>" and "delve" in patterns(result)
    scan_json(path)
    assert path.read_bytes() == before


def test_input_errors_exit_2(tmp_path):
    proc = run(SCAN, str(tmp_path / "missing.md"))
    assert proc.returncode == 2 and "error" in proc.stderr
    assert run(SCAN, str(tmp_path)).returncode == 2
    assert run(SCAN, "--profile", "nonsense", str(FIX / "clean.md")).returncode == 2


def test_help_exits_zero():
    for script in (SCAN, DIFF):
        proc = run(script, "--help")
        assert proc.returncode == 0 and "usage" in proc.stdout.lower()


def diff_json(before, after, *args, stdin=None):
    proc = run(DIFF, "--json", *args, str(before), str(after), stdin=stdin)
    return proc, (json.loads(proc.stdout) if proc.stdout.strip() else None)


def edit(tmp_path, old, new, name="after.md"):
    text = (FIX / "before.md").read_text(encoding="utf-8")
    assert old in text, old
    return write(tmp_path, name, text.replace(old, new))


def lost_items(report, cat):
    return {i["item"] for i in report["categories"][cat]["lost"]}

def test_number_quoted_in_source_and_restated_unquoted_is_not_added(tmp_path):
    before = write(tmp_path, "before.md", 'The status email said "we have spent $104,300 so far".\n')
    after = write(tmp_path, "after.md", "Spend to date is $104,300 according to the status email.\n")
    _, report = diff_json(before, after)
    added = {i["item"] for i in report["categories"]["numbers"]["added"]}
    assert added == set()
    invented = write(tmp_path, "invented.md", "Spend to date is $110,000 according to the status email.\n")
    _, report = diff_json(before, invented)
    assert {i["item"] for i in report["categories"]["numbers"]["added"]} == {"110000 usd"}

def test_bare_figure_restated_with_unit_is_the_same_figure(tmp_path):
    before = write(tmp_path, "before.md", "Backoff caps at 512.0 and jitter is 0.1.\n")
    after = write(tmp_path, "after.md", "Backoff caps at 512 seconds with 0.1 seconds of jitter.\n")
    _, report = diff_json(before, after)
    assert report["categories"]["numbers"]["added"] == [] and report["categories"]["numbers"]["lost"] == []
    swapped = write(tmp_path, "swapped.md", "Backoff caps at 512.0 ms and jitter is 0.1.\n")
    unit_change = write(tmp_path, "unit.md", "Backoff caps at 512 s and jitter is 0.1.\n")
    _, report = diff_json(swapped, unit_change)
    assert added_items(report, "numbers") == {"512 s"}
    pct_before = write(tmp_path, "pct_before.md", "MAE fell by 12 points.\n")
    pct_after = write(tmp_path, "pct_after.md", "MAE fell by 12%.\n")
    _, report = diff_json(pct_before, pct_after)
    assert added_items(report, "numbers") == {"12%"}
    zero_tail = write(tmp_path, "zero_tail.md", "MAE fell by 12.0%.\n")
    _, report = diff_json(zero_tail, pct_after)
    assert report["categories"]["numbers"]["added"] == [] and report["categories"]["numbers"]["lost"] == []




def added_items(report, cat):
    return {i["item"] for i in report["categories"][cat]["added"]}


def test_pure_reword_passes():
    proc, report = diff_json(FIX / "before.md", FIX / "after_reword.md")
    assert proc.returncode == 0, proc.stdout
    assert report["ok"] is True and report["lost_total"] == 0 and report["added_total"] == 0
    human = run(DIFF, str(FIX / "before.md"), str(FIX / "after_reword.md"))
    assert human.returncode == 0 and "[OK] no mechanical preservation errors found" in human.stdout
    assert "does not confirm meaning" in human.stdout


def test_identical_text_passes():
    proc, report = diff_json(FIX / "before.md", FIX / "before.md")
    assert proc.returncode == 0 and report["ok"]


def test_dropped_negation_is_caught(tmp_path):
    after = edit(tmp_path, "did not confirm it", "confirmed it")
    proc, report = diff_json(FIX / "before.md", after)
    assert proc.returncode == 1
    assert "not" in lost_items(report, "negations")
    assert report["lost_total"] >= 1
    human = run(DIFF, str(FIX / "before.md"), str(after))
    assert human.returncode == 1 and "[FLAG] negations lost" in human.stdout


def test_changed_number_is_caught(tmp_path):
    after = edit(tmp_path, "12%", "21%")
    proc, report = diff_json(FIX / "before.md", after)
    assert proc.returncode == 1
    assert lost_items(report, "numbers") == {"12%"} and added_items(report, "numbers") == {"21%"}


def test_changed_currency_amount_is_caught(tmp_path):
    after = edit(tmp_path, "$1,000", "$100")
    _, report = diff_json(FIX / "before.md", after)
    assert lost_items(report, "numbers") == {"1000 usd"} and added_items(report, "numbers") == {"100 usd"}


def test_added_citation_is_caught(tmp_path):
    after = edit(tmp_path, "Only 3 of 5 sites are affected.", "Only 3 of 5 sites are affected [12].")
    proc, report = diff_json(FIX / "before.md", after)
    assert proc.returncode == 1 and added_items(report, "citations") == {"[12]"}
    assert report["categories"]["citations"]["lost"] == []


def test_dropped_citation_and_author_year_are_caught(tmp_path):
    after = edit(tmp_path, " [4]", "")
    assert lost_items(diff_json(FIX / "before.md", after)[1], "citations") == {"[4]"}
    after = edit(tmp_path, "According to Smith (2020), ", "")
    assert lost_items(diff_json(FIX / "before.md", after)[1], "citations") == {"Smith (2020)"}


def test_weakened_certainty_is_caught(tmp_path):
    after = edit(tmp_path, "may reduce", "reduces")
    proc, report = diff_json(FIX / "before.md", after)
    assert proc.returncode == 1 and lost_items(report, "certainty") == {"may"}


def test_changed_scope_word_is_caught(tmp_path):
    after = edit(tmp_path, "Only 3 of 5", "All 3 of 5")
    _, report = diff_json(FIX / "before.md", after)
    assert lost_items(report, "scope") == {"only"} and added_items(report, "scope") == {"all"}


def test_section_numbers_in_headings_are_not_figures(tmp_path):
    before = write(tmp_path, "b.md", "Revenue was 120 in March.\n")
    for heading in ("## 1. Summary", "### 2.1 Method", "# 3) Risks", "## 1.2. Scope"):
        proc, report = diff_json(before, write(tmp_path, "a.md", f"{heading}\n\nRevenue was 120 in March.\n"))
        assert proc.returncode == 0 and not added_items(report, "numbers"), (heading, report["categories"]["numbers"])
    for heading in ("## 2024 results", "## 2.5 million users", "## 1.5 Billion Rows"):
        _, report = diff_json(before, write(tmp_path, "a.md", f"{heading}\n\nRevenue was 120 in March.\n"))
        assert added_items(report, "numbers"), heading


def test_comparison_idioms_are_not_scope_claims(tmp_path):
    for old, new in [("Clean water matters more than ever to the town.", "Clean water matters to the town."),
                     ("The results were less than ideal.", "The results were poor.")]:
        proc, report = diff_json(write(tmp_path, "b.md", old + "\n"), write(tmp_path, "a.md", new + "\n"))
        assert not lost_items(report, "scope"), (old, report["categories"]["scope"])
    _, report = diff_json(write(tmp_path, "b.md", "It failed more than twice.\n"),
                          write(tmp_path, "a.md", "It failed twice.\n"))
    assert lost_items(report, "scope") == {"more than"}


def test_lost_name_url_code_and_quote_are_caught(tmp_path):
    cases = [
        ("Acme Corp reported", "The company reported", "names", "Acme Corp"),
        ("https://example.com/report", "the report page", "urls", "https://example.com/report"),
        ("`make audit`", "the audit command", "code", "make audit"),
        ('"costs never fall quickly"', '"costs rarely fall quickly"', "quotes", "costs never fall quickly"),
    ]
    for old, new, cat, item in cases:
        proc, report = diff_json(FIX / "before.md", edit(tmp_path, old, new))
        assert proc.returncode == 1, (cat, proc.stdout)
        assert item in lost_items(report, cat), (cat, report["categories"][cat])


def test_unit_change_is_caught(tmp_path):
    before = write(tmp_path, "b.md", "Latency fell to 10 ms on average.\n")
    after = write(tmp_path, "a.md", "Latency fell to 10 s on average.\n")
    proc, report = diff_json(before, after)
    assert proc.returncode == 1
    assert lost_items(report, "numbers") == {"10 ms"} and added_items(report, "numbers") == {"10 s"}


def test_equivalent_spellings_do_not_flag(tmp_path):
    pairs = [
        ("It does not work.", "It doesn't work."),
        ("It cannot work.", "It can't work."),
        ("We shipped 1,000 units.", "We shipped 1000 units."),
        ("Growth was 5 percent.", "Growth was 5%."),
        ("There were three failures.", "There were 3 failures."),
        ("It costs $5.", "It costs 5 dollars."),
    ]
    for old, new in pairs:
        proc, report = diff_json(write(tmp_path, "b.md", old + "\n"), write(tmp_path, "a.md", new + "\n"))
        assert proc.returncode == 0, (old, new, proc.stdout)


def test_spelled_number_change_is_caught(tmp_path):
    proc, _ = diff_json(write(tmp_path, "b.md", "There were three failures.\n"), write(tmp_path, "a.md", "There were four failures.\n"))
    assert proc.returncode == 1


def test_decimal_precision_change_is_caught(tmp_path):
    proc, report = diff_json(write(tmp_path, "b.md", "The score was 0.50.\n"), write(tmp_path, "a.md", "The score was 0.5.\n"))
    assert proc.returncode == 1 and lost_items(report, "numbers") == {"0.50"}


def test_sentence_initial_capitals_are_not_names(tmp_path):
    proc, _ = diff_json(write(tmp_path, "b.md", "Moreover, the run finished. Overall it was fine.\n"),
                        write(tmp_path, "a.md", "The run finished and it was fine.\n"))
    assert proc.returncode == 0


def test_spelled_and_hyphenated_numbers_match_their_digit_forms(tmp_path):
    pairs = [
        ("The rehearsal took 6 minutes.", "The rehearsal took six minutes."),
        ("It was 3 weeks of work.", "It was three-week work."),
        ("A 49-minute outage.", "The outage lasted 49 minutes."),
        ("The gateway cut requests off at 60 seconds.", "A 60-second gateway cutoff."),
        ("Support runs around the clock, 24/7.", "Support runs 24/7, around the clock."),
    ]
    for old, new in pairs:
        proc, report = diff_json(write(tmp_path, "b.md", old + "\n"), write(tmp_path, "a.md", new + "\n"))
        assert proc.returncode == 0, (old, new, proc.stdout)


def test_changed_unit_on_spelled_number_is_caught(tmp_path):
    proc, report = diff_json(write(tmp_path, "b.md", "The rehearsal took six minutes.\n"),
                             write(tmp_path, "a.md", "The rehearsal took six hours.\n"))
    assert proc.returncode == 1 and lost_items(report, "numbers") == {"6 min"}


def test_split_ratio_is_one_number(tmp_path):
    _, report = diff_json(write(tmp_path, "b.md", "Open 24/7.\n"), write(tmp_path, "a.md", "Open 24/7.\n"))
    assert report["categories"]["numbers"]["before_count"] == 1


def test_contractions_of_pronoun_i_are_not_names(tmp_path):
    proc, report = diff_json(write(tmp_path, "b.md", "Khanh Le writes to Prof. Marchetti.\n"),
                             write(tmp_path, "a.md", "I’m Khanh Le. Because I’d like to write, I’ll write to Prof. Marchetti.\n"))
    assert added_items(report, "names") == set(), report["categories"]["names"]


def names_diff(tmp_path, before, after):
    _, report = diff_json(write(tmp_path, "b.md", before + "\n"), write(tmp_path, "a.md", after + "\n"))
    return lost_items(report, "names"), added_items(report, "names")


def test_names_regrouped_from_words_already_present_are_not_added(tmp_path):
    cases = [
        ("Khanh Le writes to Prof. Marchetti.", "Dear Professor Marchetti,\n\nKhanh Le here."),
        ("We run Jenkins and CI on Linux.", "We run Jenkins CI on Linux."),
        ("Applying as a prospective student for the MSc Marine Ecology.", "Prospective MSc Marine Ecology student here."),
        ("Thanks to O'Brien for the review.", "Thanks to O\u2019Brien\u2019s team for the review."),
        ("Khanh Le wrote this.", "Khanh Le wrote this, and They\u2019re Khanh Le."),
        ("Khanh Le met Prof. Marchetti.", "Hello Dr Marchetti, Hi Khanh Le."),
    ]
    for before, after in cases:
        lost, added = names_diff(tmp_path, before, after)
        assert (lost, added) == (set(), set()), (before, after, lost, added)


def test_invented_name_word_is_still_added_and_reported_as_written(tmp_path):
    _, added = names_diff(tmp_path, "Khanh Le writes to Prof. Marchetti.", "Dear Professor Marchetti Rossi,\n\nKhanh Le here.")
    assert added == {"Dear Professor Marchetti Rossi"}
    _, added = names_diff(tmp_path, "We run Jenkins on Linux.", "We run Jenkins CI and Terraform on Linux.")
    assert added == {"Jenkins CI", "Terraform"}


def test_dropped_real_name_word_is_still_lost(tmp_path):
    lost, _ = names_diff(tmp_path, "Khanh Le met Dr Marchetti.", "Khanh Le met the professor.")
    assert lost == {"Dr Marchetti"}
    lost, _ = names_diff(tmp_path, "Khanh Le writes to Dear Professor Marchetti Rossi.", "Khanh Le writes to Dear Professor Marchetti.")
    assert lost == {"Dear Professor Marchetti Rossi"}


def test_fenced_code_change_is_caught(tmp_path):
    before = write(tmp_path, "b.md", "Run this:\n\n```sh\nmake test\n```\n")
    after = write(tmp_path, "a.md", "Run this:\n\n```sh\nmake check\n```\n")
    proc, report = diff_json(before, after)
    assert proc.returncode == 1
    assert lost_items(report, "code_blocks") == {"make test"} and added_items(report, "code_blocks") == {"make check"}


def test_numbers_inside_code_and_urls_are_not_double_counted(tmp_path):
    before = write(tmp_path, "b.md", "Use `retry(3)` and https://example.com/v2/items.\n")
    after = write(tmp_path, "a.md", "Call `retry(3)` and https://example.com/v2/items.\n")
    proc, report = diff_json(before, after)
    assert proc.returncode == 0
    assert report["categories"]["numbers"]["before_count"] == 0


def test_ignore_category(tmp_path):
    after = edit(tmp_path, "Acme Corp reported", "The company reported")
    assert diff_json(FIX / "before.md", after)[0].returncode == 1
    proc, report = diff_json(FIX / "before.md", after, "--ignore", "names")
    assert proc.returncode == 0 and report["ignored"] == ["names"] and "names" not in report["categories"]


def test_json_shape(tmp_path):
    after = edit(tmp_path, "12%", "21%")
    _, report = diff_json(FIX / "before.md", after)
    assert set(report) == {"before", "after", "ok", "lost_total", "added_total", "ignored", "categories",
                           "markers_before", "markers_after"}
    assert set(report["categories"]["numbers"]) == {"before_count", "after_count", "lost", "added"}
    entry = report["categories"]["numbers"]["lost"][0]
    assert set(entry) == {"item", "before", "after", "context"} and entry["before"] == 1 and entry["after"] == 0
    assert "12%" in entry["context"]


def test_inserted_author_markers_are_not_counted_as_added_facts(tmp_path):
    before = write(tmp_path, "b.md", "This was a cultural shift. Studies show builds matter.\n")
    after = write(tmp_path, "a.md", "This was a cultural shift. [ASK AUTHOR: What changed beyond run time?] "
                                    "Studies show builds matter. [VERIFY: Cite the study.]\n")
    proc, report = diff_json(before, after)
    assert proc.returncode == 0, proc.stdout
    assert report["markers_after"] == 2 and report["markers_before"] == 0
    assert "not compared" in run(DIFF, str(before), str(after)).stdout


def test_stdin_for_one_side_and_error_exits(tmp_path):
    after_text = (FIX / "after_reword.md").read_text(encoding="utf-8")
    proc = run(DIFF, "--json", str(FIX / "before.md"), "-", stdin=after_text)
    assert proc.returncode == 0 and json.loads(proc.stdout)["after"] == "<stdin>"
    assert run(DIFF, str(tmp_path / "nope.md"), str(FIX / "before.md")).returncode == 2
    assert run(DIFF, "-", "-", stdin="x").returncode == 2


def test_never_modifies_inputs(tmp_path):
    after = edit(tmp_path, "12%", "21%")
    snapshot = (after.read_bytes(), (FIX / "before.md").read_bytes())
    run(DIFF, str(FIX / "before.md"), str(after))
    assert snapshot == (after.read_bytes(), (FIX / "before.md").read_bytes())


@pytest.mark.parametrize("script", [SCAN, DIFF])
def test_scripts_are_stdlib_only_and_documented(script):
    source = script.read_text(encoding="utf-8")
    assert source.startswith("#!/usr/bin/env python3") and '"""' in source[:200]
    assert 'if __name__ == "__main__":' in source


def test_exact_calculation_from_source_figures_is_derived_not_added(tmp_path):
    before = write(tmp_path, "before.md", "Licences cost €5,800 and €612. Relay is €0.035 per request; "
                                          "we send 52,000 requests and 40 tickets.\n")
    after = write(tmp_path, "after.md", "Licences total €6,412; requests cost €1,820. "
                                        "That is €6,500 overall, 92 tickets in 2027.\n")
    _, report = diff_json(before, after)
    derived = {i["item"]: i["from"] for i in report["categories"]["numbers"].get("derived", [])}
    assert set(derived) == {"6412 eur", "1820 eur"}
    assert {"6500 eur", "92", "2027"} <= added_items(report, "numbers")


def test_rate_times_volume_and_the_gap_between_two_costs_are_derived(tmp_path):
    before = write(tmp_path, "before.md", "Load is 40,000 requests per day. Quote A: 0.042 per request. "
                                          "Quote B: 0.051 per request.\n")
    after = write(tmp_path, "after.md", "That is 1,680 a day for A and 2,040 for B, a gap of 360. "
                                        "Over 365 days that is 131,400.\n")
    _, report = diff_json(before, after)
    derived = {i["item"] for i in report["categories"]["numbers"].get("derived", [])}
    assert derived == {"1680", "2040", "360"}
    assert {"131400", "365 day"} <= added_items(report, "numbers")


def test_round_fraction_or_time_unit_times_a_count_is_not_a_calculation(tmp_path):
    before = write(tmp_path, "before.md", "Ratio 0.5 across 4,000 tickets. Calls last 30 min; 100 calls a week.\n")
    after = write(tmp_path, "after.md", "That is 2,000 tickets and 3,000 min of calls.\n")
    _, report = diff_json(before, after)
    assert report["categories"]["numbers"].get("derived", []) == []
    assert {"2000", "3000 min"} <= added_items(report, "numbers")


def test_bare_restatement_of_a_figure_the_source_gives_with_a_unit_is_not_added(tmp_path):
    before = write(tmp_path, "before.md", "Sizing took 90 minutes. Latency fell from 180 ms to 45 ms. Churn was 12%.\n")
    after = write(tmp_path, "after.md", "Sizing took 25 minutes instead of 90. The 180-to-45 drop held. "
                                        "Churn was 12. A new 70 appears.\n")
    _, report = diff_json(before, after)
    added = added_items(report, "numbers")
    assert "90" not in added and "180" not in added
    assert {"12", "70"} <= added


def test_thread_position_counters_are_not_figures_but_a_mid_sentence_ratio_is(tmp_path):
    before = write(tmp_path, "before.md", "Builds fell from 14 min to 9 min.\n")
    after = write(tmp_path, "after.md", "1/3 Builds fell from 14 min to 9 min.\n\nThe cache did it. 2/3\n\n"
                                        "(3/3) Only 2/5 runners were warm.\n")
    _, report = diff_json(before, after)
    added = added_items(report, "numbers")
    assert not {"1/3", "2/3", "3/3"} & added
    assert added


def test_a_date_is_one_fact_in_any_format_and_a_moved_date_is_still_flagged(tmp_path):
    before = write(tmp_path, "before.md", "Go-live is planned for 2026-04-06. Review on 3 March 2026.\n")
    after = write(tmp_path, "after.md", "Go-live is planned for 6 April. The review is on March 3, 2026. "
                                        "Training starts on 9 April.\n")
    _, report = diff_json(before, after)
    numbers = report["categories"]["numbers"]
    assert {"date:--04-09"} == added_items(report, "numbers")
    assert numbers["lost"] == []


def test_day_ranges_and_a_year_inside_an_iso_date_are_source_facts(tmp_path):
    before = write(tmp_path, "before.md", "Testing 2026-07-13 to 2026-07-31; pilot 2026-08-03 to 2026-08-14.\n")
    after = write(tmp_path, "after.md", "Testing ran 13–31 July and the pilot 3 to 14 August, all in 2026. "
                                        "The review moved to 20-August.\n")
    _, report = diff_json(before, after)
    assert added_items(report, "numbers") == {"date:--08-20"}


def test_an_ordinal_day_of_a_source_date_and_a_table_header_are_not_new_facts(tmp_path):
    before = write(tmp_path, "before.md", "The pool closes on 17 February.\n")
    after = write(tmp_path, "after.md", "Moving it would send people to a closed pool on the 17th. "
                                        "Then 17 people came on the 3rd.\n\n| Quote | Smallest fix |\n|---|---|\n"
                                        "| Dana | to ask |\n")
    _, report = diff_json(before, after)
    assert added_items(report, "numbers") == {"17", "date:--??-03"}
    assert added_items(report, "names") == {"Dana"}


def test_a_small_gap_is_a_calculation_only_when_its_operands_sit_beside_it(tmp_path):
    before = write(tmp_path, "before.md", "Limit: 300 ms. Vendor A measured 310 ms. Vendor B measured 240 ms.\n")
    after = write(tmp_path, "after.md", "Vendor A measured 310 ms, 10 ms over the 300 ms limit. "
                                        "Elsewhere in a long paragraph that runs on about other things entirely, "
                                        "Vendor B had a 70 ms margin.\n")
    _, report = diff_json(before, after)
    numbers = report["categories"]["numbers"]
    assert {d["item"] for d in numbers.get("derived", [])} == {"10 ms"}
    assert "70 ms" in added_items(report, "numbers")


def test_template_field_labels_and_words_after_a_colon_are_not_new_names(tmp_path):
    before = write(tmp_path, "before.md", "The trustees meet on 19 November about the fee.\n")
    after = write(tmp_path, "after.md", "Constraints: Return one page. Keep quotes exact.\n"
                                        "Open with one line: Reviewer-Model: <id>\nVERDICT: ready\n"
                                        "We will ask Marisol Okafor about the fee.\n")
    _, report = diff_json(before, after)
    names = added_items(report, "names")
    assert not {"VERDICT", "Reviewer-Model", "Return", "Keep"} & names
    assert "Marisol Okafor" in names


def test_stacked_disclaimers_are_listed_but_a_single_limit_is_not(tmp_path):
    defended = ("The pilot cut wait times by a fifth. This does not establish a cause. The survey is a snapshot, "
                "not a trend. Staffing changed too, so the result does not isolate the new rota. The cost figure "
                "is an estimate rather than an invoice. The model is an illustration, not a forecast. "
                "We ran it for six weeks. Nurses liked it. ")
    found = patterns(scan_json(write(tmp_path, "a.md", defended), "--profile", "professional"))
    assert "caveat-stack" in found
    plain = ("The pilot cut wait times by a fifth over six weeks. Staffing also changed in week three, so part of "
             "the drop may come from that. Nurses asked to keep the new rota, and we will run it through winter.")
    assert "caveat-stack" not in patterns(scan_json(write(tmp_path, "b.md", plain), "--profile", "professional"))


def test_inline_working_is_listed_and_table_placeholders_are_not_dashes(tmp_path):
    text = ("Errors fell by 335 units (5,535 - 5,200) in the second half.\n\n"
            "| Period | Before | After |\n|---|---|---|\n| H1 | 12 | \u2014 |\n| H2 | 10 | \u2014 |\n| H3 | 9 | \u2014 |\n")
    found = patterns(scan_json(write(tmp_path, "c.md", text), "--profile", "academic"))
    assert "inline-arithmetic" in found
    assert "em-dash-density" not in found
    ranges = "The survey (2019-2021) had 30 sites (10-20 participants each) in the second wave (2022-23).\n"
    assert "inline-arithmetic" not in patterns(scan_json(write(tmp_path, "d.md", ranges), "--profile", "academic"))


def test_target_and_not_yet_shown_disclaimers_count_toward_a_stack(tmp_path):
    text = ("The pilot aims for a tenth fewer missed buses. These are programme targets, not results of the pilot. "
            "A lower fare has not yet been shown to raise use. The map is a sketch, not a survey. "
            "The timing does not establish a cause. Riders said they liked it. We ran it not once but twice. "
            "The council will decide in May.")
    found = patterns(scan_json(write(tmp_path, "e.md", text), "--profile", "professional"))
    assert "caveat-stack" in found
    plain = "We ran the route not once but twice. Riders said they liked it, and the council will decide in May."
    assert "caveat-stack" not in patterns(scan_json(write(tmp_path, "f.md", plain), "--profile", "professional"))


def test_a_long_document_cannot_hide_a_disclaimer_habit(tmp_path):
    defended = " ".join(f"Result {i} does not establish a trend." for i in range(12))
    plain = " ".join(f"Site {i} reported its readings on time and the team logged them." for i in range(200))
    found = patterns(scan_json(write(tmp_path, "g.md", defended + " " + plain), "--profile", "professional"))
    assert "caveat-stack" in found
    few = " ".join(f"Result {i} does not establish a trend." for i in range(5))
    assert "caveat-stack" not in patterns(scan_json(write(tmp_path, "h.md", few + " " + plain), "--profile", "professional"))


def test_bold_runin_headings_flagged_in_letters_only(tmp_path):
    letter_with_runins = (
        "Dear Hiring Manager,\n\n"
        "**Hardware work.** I built firmware for marine depth sensors over four years.\n\n"
        "**Gaps.** I have worked mostly on bare-metal boards rather than Linux gateways.\n\n"
        "Sincerely,\nHenrik Lindholm\n"
    )
    found = patterns(scan_json(write(tmp_path, "letter.md", letter_with_runins), "--profile", "professional"))
    assert "bold-runin-heading" in found
    assert "bold-runin-heading" not in patterns(scan_json(write(tmp_path, "letter_t.md", letter_with_runins), "--profile", "technical"))
    assert "bold-runin-heading" not in patterns(scan_json(write(tmp_path, "letter_c.md", letter_with_runins), "--profile", "casual"))
    assert "bold-runin-heading" not in patterns(scan_json(write(tmp_path, "letter_a.md", letter_with_runins), "--profile", "academic"))

    mixed_delim = (
        "Dear Hiring Manager,\n\n"
        "**Hardware work.__ I built firmware for marine depth sensors.\n\n"
        "__Gaps.** I have worked mostly on bare-metal boards.\n\n"
        "Sincerely,\nHenrik Lindholm\n"
    )
    assert "bold-runin-heading" not in patterns(scan_json(write(tmp_path, "mixed.md", mixed_delim), "--profile", "professional"))

    plain_letter = (
        "Dear Hiring Manager,\n\n"
        "I built firmware for marine depth sensors over four years and reduced boot time by half.\n\n"
        "I would welcome the chance to talk about the role.\n\n"
        "Sincerely,\nHenrik Lindholm\n"
    )
    assert "bold-runin-heading" not in patterns(scan_json(write(tmp_path, "plain_letter.md", plain_letter), "--profile", "professional"))

    headed_report = (
        "## 2. Progress on chapters\n\n"
        "**Chapter 2 (literature).** Resubmitted to the journal on 20 January.\n\n"
        "**Chapter 3 (survey).** Closed on 2 April with 412 responses.\n"
    )
    assert "bold-runin-heading" not in patterns(scan_json(write(tmp_path, "report.md", headed_report), "--profile", "professional"))


def test_bold_runin_headings_count_colon_and_underscore_forms_once_per_letter(tmp_path):
    letter = write(
        tmp_path,
        "letter.md",
        "Dear Ms. Varga,\n\n"
        "Introductory sentence without a label.\n\n"
        "**Audit work.** I reviewed the authentication service and fixed two token bugs.\n\n"
        "**Next steps:** Send the updated schedule before Friday.\n\n"
        "__Open questions__: The staging database still needs a backup plan.\n\n"
        "Kind regards,\nAna\n",
    )
    hits = [f for f in scan_json(letter, "--profile", "professional")["findings"] if f["pattern"] == "bold-runin-heading"]
    assert len(hits) == 1, hits
    assert hits[0]["family"] == "format" and hits[0]["strength"] == "weak"
    assert hits[0]["line"] == 5
    assert "3 paragraphs" in hits[0]["consider"]


def test_bold_runin_headings_ignore_single_label_and_protected_or_list_regions(tmp_path):
    def letter(body):
        return "Dear Ms. Varga,\n\n" + body + "\nKind regards,\nAna\n"

    single = write(tmp_path, "one.md", letter("**Summary.** Only one paragraph opens with a bold label.\n\nAnother plain paragraph.\n"))
    assert "bold-runin-heading" not in patterns(scan_json(single, "--profile", "professional"))

    protected = write(
        tmp_path,
        "prot.md",
        letter("```md\n**Code A.** Inside a fence.\n\n**Code B:** Also inside a fence.\n```\n\n"
               "> **Quote A.** Inside a blockquote.\n>\n> **Quote B:** Still quoted.\n\n"
               "- **Item A.** Bullet one.\n- **Item B:** Bullet two.\n"),
    )
    assert "bold-runin-heading" not in patterns(scan_json(protected, "--profile", "professional"))


def test_zero_hit_human_output_prompts_structural_reading():
    proc = run(SCAN, str(FIX / "clean.md"))
    assert proc.returncode == 0
    assert "[OK] no " in proc.stdout
    assert "structure" in proc.stdout.lower()
    proc.stdout.encode("ascii")


def test_invalid_calendar_days_are_not_dates_and_zero_stays_a_plain_number(tmp_path):
    before = write(tmp_path, "b.md", "Spent to 10 October: 0.\n")
    after = write(tmp_path, "a.md", "Patient communications spent 0 to 10 October.\n")
    proc, report = diff_json(before, after)
    assert proc.returncode == 0, report["categories"]["numbers"]
    assert added_items(report, "numbers") == set()
    assert lost_items(report, "numbers") == set()

    bad = write(tmp_path, "bad.md", "Spent 0 to 10 October, then 30 February, 31 April, and 2026-13-01.\n")
    _, report = diff_json(before, bad)
    added = added_items(report, "numbers")
    assert not any(it.startswith("date:") for it in added), added
    assert {"30", "31"} <= added

    leap_before = write(tmp_path, "lb.md", "Audit due 2024-02-29; review on 2000-02-29.\n")
    leap_after = write(tmp_path, "la.md", "Audit due 29 February 2024; review on 29 February 2000.\n")
    _, leap_report = diff_json(leap_before, leap_after)
    assert leap_report["categories"]["numbers"]["added"] == []
    assert leap_report["categories"]["numbers"]["lost"] == []

    yearless_before = write(tmp_path, "yb.md", "Bonus runs on 29 February.\n")
    yearless_after = write(tmp_path, "ya.md", "Bonus runs on February 29.\n")
    _, yearless_report = diff_json(yearless_before, yearless_after)
    assert yearless_report["categories"]["numbers"]["added"] == []
    assert yearless_report["categories"]["numbers"]["lost"] == []

    nonleap_before = write(tmp_path, "nlb.md", "Audit due 2024-02-28.\n")
    nonleap_after = write(tmp_path, "nla.md", "Audit due 2024-02-28; not 29 February 2023, 2023-02-29, or 1900-02-29.\n")
    _, nonleap_report = diff_json(nonleap_before, nonleap_after)
    nonleap_added = added_items(nonleap_report, "numbers")
    assert not any(it.startswith("date:") for it in nonleap_added), nonleap_added
    assert {"29", "2023", "1900"} <= nonleap_added


def test_local_multiplication_division_and_bare_unit_arithmetic_in_wider_window(tmp_path):
    before = write(tmp_path, "b.md",
                   "640 accounts had no onboarding call. A call takes 1.5 hours.\n"
                   "Budget is 24,000 GBP across 3 clinics. Limit: 300 ms; measured 310.\n")
    after = write(tmp_path, "a.md",
                  "Extending onboarding calls to the 640 accounts without one at 1.5 hours per call "
                  "would require 960 hours of CSM time.\n"
                  "Dividing 24,000 GBP across 3 clinics gives 8,000 GBP per clinic.\n"
                  "Measured 310, which is 10 ms over the 300 ms limit.\n")
    _, report = diff_json(before, after)
    numbers = report["categories"]["numbers"]
    assert added_items(report, "numbers") == set(), numbers
    assert {d["item"] for d in numbers.get("derived", [])} == {"960 h", "8000 gbp", "10 ms"}

    after_x = write(tmp_path, "ax.md", "640 x 1.5 hours = 960 hours, which is 3x faster.\n")
    _, report_x = diff_json(before, after_x)
    assert added_items(report_x, "numbers") == {"3 x"}
    assert {d["item"] for d in report_x["categories"]["numbers"].get("derived", [])} == {"960 h"}

    traps = write(tmp_path, "t.md",
                  "This requires 960 hours overall.\n"
                  "Dividing 24,000 GBP across 3 clinics is roughly 7,999 GBP and 33.3% per clinic.\n"
                  "Measured 320, 20 ms over the 300 ms limit.\n")
    _, report_t = diff_json(before, traps)
    assert {"960 h", "7999 gbp", "33.3%", "320", "20 ms"} <= added_items(report_t, "numbers")

    zero_before = write(tmp_path, "zb.md", "Budget is 24,000 GBP across 0 clinics.\n")
    zero_after = write(tmp_path, "za.md", "24,000 GBP across 0 clinics leaves 500 GBP.\n")
    _, report_z = diff_json(zero_before, zero_after)
    assert "500 gbp" in added_items(report_z, "numbers")


def test_unit_echo_of_bare_csv_number_requires_unit_in_source(tmp_path):
    before = write(tmp_path, "b.md",
                   "Line ; Approved GBP ; Spent to 10 October GBP\n"
                   "Gateway licence ; 14000 ; 12600\n"
                   "Tell us what Ms. Okafor approved: 60% complete.\n")
    ok = write(tmp_path, "ok.md",
               "| Line | Approved |\n|---|---|\n| Gateway licence | 14,000 |\n\n"
               "The gateway licence budget is 14,000 GBP (or £14,000) and spent is 12,600 GBP. 60% complete.\n")
    _, report_ok = diff_json(before, ok)
    assert added_items(report_ok, "numbers") == set(), report_ok["categories"]["numbers"]

    usd_before = write(tmp_path, "ub.md", "line ; budget_usd\ndemolition ; 6400\n")
    usd_after = write(tmp_path, "ua.md", "Demolition is 6,400 ($6,400).\n")
    assert added_items(diff_json(usd_before, usd_after)[1], "numbers") == set()

    bad = write(tmp_path, "bad.md",
                "Gateway licence is 14,000: 14,000 USD, 14,000%, 14,000 us, and 14,000 ms. 60% complete.\n")
    _, report_bad = diff_json(before, bad)
    assert {"14000 usd", "14000%", "14000 us", "14000 ms"} <= added_items(report_bad, "numbers")


def test_scale_multipliers_are_never_dropped_as_unit_echoes(tmp_path):
    before = write(tmp_path, "b.md", "Our goal is to serve a million readers. We had 5 incidents and 12 tickets.\n")
    after_keep = write(tmp_path, "ak.md",
                       "Our goal is to serve a million readers. We had 5 incidents affecting 5 million accounts, "
                       "5k alerts, and 12 tickets worth 12 billion.\n")
    _, report_keep = diff_json(before, after_keep)
    assert {"5 million", "5 k", "12 billion"} <= added_items(report_keep, "numbers")

    after_swap = write(tmp_path, "as.md",
                       "Our goal is to serve a million readers. We had incidents affecting 5 million accounts "
                       "and 12 billion tickets.\n")
    _, report_swap = diff_json(before, after_swap)
    assert {"5 million", "12 billion"} <= added_items(report_swap, "numbers")
    assert {"5", "12"} <= lost_items(report_swap, "numbers")


def test_source_units_ignore_code_urls_shell_vars_prose_words_and_acronyms(tmp_path):
    cases = [
        ("Set $HOME before running 100 jobs.\n",
         "Set $HOME before running 100 jobs costing $100.\n",
         {"100 usd"}),
        ("Run:\n```sh\necho $1\n```\nWe ran 100 jobs.\n",
         "Run:\n```sh\necho $1\n```\nWe ran 100 jobs costing $100.\n",
         {"100 usd"}),
        ("See https://example.com/usd/rates for 50 items.\n",
         "See https://example.com/usd/rates for 50 items at $50.\n",
         {"50 usd"}),
        ("In the second quarter we closed 30 deals.\n",
         "In the second quarter we closed 30 deals in 30 seconds.\n",
         {"30 s"}),
        ("HR approved 12 hires.\n",
         "HR approved 12 hires in 12 hours.\n",
         {"12 h"}),
        ("Lab method LC-MS ran 12 samples.\n",
         "Lab method LC-MS ran 12 samples in 12 ms.\n",
         {"12 ms"}),
        ("HR, MS, SEC, and GB reviewed 50 filings.\n",
         "HR, MS, SEC, and GB reviewed 50 filings: 50 hours, 50 ms, 50 s, and 50 GB.\n",
         {"50 h", "50 ms", "50 s", "50 gb"}),
    ]
    for i, (before_txt, after_txt, expected) in enumerate(cases):
        _, report = diff_json(write(tmp_path, f"b{i}.md", before_txt), write(tmp_path, f"a{i}.md", after_txt))
        assert expected <= added_items(report, "numbers"), (i, report["categories"]["numbers"])

    header_cases = [
        ("Approved GBP\n14000\n", "Approved: 14,000 (14,000 GBP).\n"),
        ("budget_usd\n6400\n", "Budget: 6,400 ($6,400).\n"),
        ("Latency (ms)\n300\n", "Latency: 300 (300 ms).\n"),
        ("endpoint ; latency_ms ; duration_hours\napi ; 300 ; 12\n",
         "Endpoint api: 300 (300 ms) and 12 (12 hours).\n"),
        ("endpoint, latency_ms, duration_hours\napi, 300, 12\n",
         "Endpoint api: 300 (300 ms) and 12 (12 hours).\n"),
        ("| Service | Memory (GB) |\n|---|---|\n| API | 16 |\n",
         "API uses 16 (16 GB).\n"),
    ]
    for i, (before_txt, after_txt) in enumerate(header_cases):
        _, report = diff_json(write(tmp_path, f"hb{i}.md", before_txt), write(tmp_path, f"ha{i}.md", after_txt))
        assert added_items(report, "numbers") == set(), (i, report["categories"]["numbers"])


def test_local_addition_and_subtraction_never_use_a_year_as_an_operand(tmp_path):
    before = write(tmp_path, "b.md", "In 2024, the budget was 2,000 GBP. In 2026 the grant is 100 GBP.\n")
    after = write(tmp_path, "a.md",
                  "In 2024, the budget was 2,000 GBP with a 24 GBP surcharge and total 4,024 GBP. "
                  "In 2026 the grant is 100 GBP, totalling 2,126 GBP.\n")
    _, report = diff_json(before, after)
    assert {"24 gbp", "4024 gbp", "2126 gbp"} <= added_items(report, "numbers")
    assert report["categories"]["numbers"].get("derived", []) == []


def test_currency_prefixed_multiplication_with_x_derives_product(tmp_path):
    before = write(tmp_path, "b.md", "640 items at £1.50 each.\n")
    after = write(tmp_path, "a.md", "640 x £1.50 = £960.\n")
    _, report = diff_json(before, after)
    numbers = report["categories"]["numbers"]
    assert added_items(report, "numbers") == set(), numbers
    assert {d["item"] for d in numbers.get("derived", [])} == {"960 gbp"}


def test_polarity_preserving_negation_equivalents_do_not_false_flag(tmp_path):
    pairs = [
        ("We did not change the CSV format.", "The CSV format is unchanged."),
        ("We did not change the CSV format.", "The CSV format remains unchanged."),
        ("The CSV format is unchanged.", "We did not change the CSV format."),
        ("Existing configs will not need edits.", "Existing configs need no edits."),
        ("Existing configs will not need edits.", "Existing configs require no edits."),
        ("We did not change the CSV format, and existing configs will not need edits.",
         "The CSV format is unchanged, and existing configs need no edits."),
        ("We will not cut anyone's hours.", "Nobody is losing hours."),
        ("We will not cut any hours.", "No hours are cut."),
        ("Do not skip the validation step.", "Never skip the validation step."),
        ("The export does not include clinical notes.", "The export excludes clinical notes."),
        ("The export does not include clinical notes.", "The export runs without clinical notes."),
        ("Parking is not available on the lane.", "Parking is unavailable on the lane."),
    ]
    for i, (old, new) in enumerate(pairs):
        proc, report = diff_json(write(tmp_path, f"nb{i}.md", old + "\n"), write(tmp_path, f"na{i}.md", new + "\n"))
        assert proc.returncode == 0, (old, new, report["categories"]["negations"], report["categories"]["certainty"])
        assert report["categories"]["negations"]["lost"] == []
        assert report["categories"]["negations"]["added"] == []


def test_real_negation_drops_past_to_never_and_scope_losses_still_flag(tmp_path):
    # Rewriting one negation to "unchanged" must not hide dropping a second negation.
    b1 = write(tmp_path, "b1.md", "We did not change the CSV format, and existing configs will not need edits.\n")
    a1 = write(tmp_path, "a1.md", "The CSV format is unchanged, and existing configs will need edits.\n")
    proc1, rep1 = diff_json(b1, a1)
    assert proc1.returncode == 1
    assert "not" in lost_items(rep1, "negations")

    # Pre-existing "unchanged" cannot mask a dropped "did not confirm".
    b2 = write(tmp_path, "b2.md", "The format is unchanged, and the team did not confirm it.\n")
    a2 = write(tmp_path, "a2.md", "The format is unchanged, and the team confirmed it.\n")
    proc2, rep2 = diff_json(b2, a2)
    assert proc2.returncode == 1
    assert "not" in lost_items(rep2, "negations")

    # Past-tense single event "did not" -> universal "never" is a frequency shift and stays flagged.
    b3 = write(tmp_path, "b3.md", "The job did not fail on Monday.\n")
    a3 = write(tmp_path, "a3.md", "The job never fails on Monday.\n")
    proc3, rep3 = diff_json(b3, a3)
    assert proc3.returncode == 1
    assert "never" in added_items(rep3, "negations") or "never" in added_items(rep3, "certainty")

    # Scope words ("only", "at least") stay strictly enforced even when negations are rewritten.
    b4 = write(tmp_path, "b4.md", "We did not change the format, and we tested it on only two sites with at least 4 nodes.\n")
    a4 = write(tmp_path, "a4.md", "The format is unchanged, and we tested it on two sites with 4 nodes.\n")
    proc4, rep4 = diff_json(b4, a4)
    assert proc4.returncode == 1
    assert {"only", "at least"} <= lost_items(rep4, "scope")


def test_cli_flags_preserved_and_changes_caught_without_prose_false_positives(tmp_path):
    source = (
        "Run `sync-db --dry-run --max-retries=3 -o audit.log` before cutover.\n"
        "Pass --max-retries=3. Check -o and --dry-run in the notes.\n"
    )
    ok_after = (
        "Before cutover, run `sync-db --dry-run --max-retries=3 -o audit.log`.\n"
        "Use --max-retries=3, -o, and --dry-run as documented.\n"
    )
    proc_ok, rep_ok = diff_json(write(tmp_path, "cb.md", source), write(tmp_path, "ca.md", ok_after))
    assert proc_ok.returncode == 0, rep_ok["categories"]["cli_flags"]
    assert rep_ok["categories"]["cli_flags"]["lost"] == []
    assert rep_ok["categories"]["cli_flags"]["added"] == []

    dropped_dry_run = (
        "Before cutover, run `sync-db --max-retries=3 -o audit.log`.\n"
        "Use --max-retries=3 and -o as documented.\n"
    )
    proc_drop, rep_drop = diff_json(write(tmp_path, "cb2.md", source), write(tmp_path, "ca2.md", dropped_dry_run))
    assert proc_drop.returncode == 1
    assert "--dry-run" in lost_items(rep_drop, "cli_flags")

    altered_val = (
        "Run `sync-db --dry-run --max-retries=5 -o audit.log` before cutover.\n"
        "Pass --max-retries=5. Check -o and --dry-run in the notes.\n"
    )
    proc_alt, rep_alt = diff_json(write(tmp_path, "cb3.md", source), write(tmp_path, "ca3.md", altered_val))
    assert proc_alt.returncode == 1
    assert "--max-retries=3" in lost_items(rep_alt, "cli_flags")
    assert "--max-retries=5" in added_items(rep_alt, "cli_flags")

    dropped_short = (
        "Run `sync-db --dry-run --max-retries=3 audit.log` before cutover.\n"
        "Pass --max-retries=3. Check --dry-run in the notes.\n"
    )
    proc_short, rep_short = diff_json(write(tmp_path, "cb4.md", source), write(tmp_path, "ca4.md", dropped_short))
    assert proc_short.returncode == 1
    assert "-o" in lost_items(rep_short, "cli_flags")

    # Ordinary prose punctuation, negative numbers, bullets, suffixes, and URLs are not CLI flags.
    prose = (
        "---\ntitle: Notes\n---\n\n"
        "- A well-known e-mail rule -- check suffixes like -ing and -ed.\n"
        "Temperature hit -5 degrees; see https://example.com/--raw?opt=-o for details.\n"
        "[ASK AUTHOR: should we add --force?]\n"
    )
    _, rep_prose = diff_json(write(tmp_path, "pb.md", prose), write(tmp_path, "pa.md", prose))
    assert rep_prose["categories"]["cli_flags"]["before_count"] == 0


def test_backticking_cli_flag_with_number_does_not_false_flag_numbers(tmp_path):
    bare = write(tmp_path, "bare.md", "Keep --timeout=30, --max-retries=3, and --retry-3 when running the nightly sync.\n")
    ticked = write(tmp_path, "ticked.md", "Keep `--timeout=30`, `--max-retries=3`, and `--retry-3` when running the nightly sync.\n")
    proc, report = diff_json(bare, ticked, "--ignore", "code")
    assert proc.returncode == 0, report["categories"]
    assert report["categories"]["numbers"]["lost"] == []
    assert report["categories"]["numbers"]["added"] == []
    assert report["categories"]["cli_flags"]["lost"] == []
    assert report["categories"]["cli_flags"]["added"] == []

    # Reverse direction (backticked -> bare prose) also stays clean in numbers and cli_flags.
    proc_rev, report_rev = diff_json(ticked, bare, "--ignore", "code")
    assert proc_rev.returncode == 0, report_rev["categories"]
    assert report_rev["categories"]["numbers"]["lost"] == []
    assert report_rev["categories"]["numbers"]["added"] == []

    # Changing the numeric value on a flag is still strictly caught by cli_flags.
    changed = write(tmp_path, "changed.md", "Keep `--timeout=60`, `--max-retries=3`, and `--retry-3` when running the nightly sync.\n")
    proc_chg, report_chg = diff_json(bare, changed, "--ignore", "code")
    assert proc_chg.returncode == 1
    assert "--timeout=30" in lost_items(report_chg, "cli_flags")
    assert "--timeout=60" in added_items(report_chg, "cli_flags")
