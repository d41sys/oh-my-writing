"""Tests for the WritingBench adapter: sampling, the generated case, competitor mapping and score parsing (no runs)."""

import sys
from collections import Counter
from pathlib import Path

EVALS = Path(__file__).resolve().parents[2] / "evals"
sys.path.insert(0, str(EVALS))
sys.dont_write_bytecode = True
import grade  # noqa: E402
import run  # noqa: E402
import writingbench as wb  # noqa: E402


def rows():
    return [{"index": 10 * d + i, "domain1": domain, "domain2": "Sub", "lang": "en" if i % 2 else "zh",
             "query": f"Write piece {i}.", "checklist": [{"name": "c", "criteria_description": "d"}]}
            for d, domain in enumerate(sorted(wb.DOMAIN_SKILL)) for i in range(10)]


def test_sample_is_english_even_per_domain_and_grows_without_changing():
    small, large = wb.sample(rows(), 2, 7), wb.sample(rows(), 4, 7)
    assert all(r["lang"] == "en" for r in large)
    assert set(Counter(r["domain1"] for r in small).values()) == {2}
    assert {r["index"] for r in small} < {r["index"] for r in large}
    assert small == wb.sample(rows(), 2, 7)


def test_sample_with_exclude_shares_no_query_and_stays_full():
    old = wb.sample(rows(), 2, 7)
    fresh = wb.sample(rows(), 2, 11, frozenset(r["index"] for r in old))
    assert not {r["index"] for r in old} & {r["index"] for r in fresh}
    assert set(Counter(r["domain1"] for r in fresh).values()) == {2}


def test_generated_case_passes_the_runner_rules_and_names_its_competitors():
    row = next(r for r in rows() if r["domain1"] == "Advertising & Marketing")
    case = wb.to_case(row)
    case["_path"] = str(wb.CASES / f"{row['index']:04d}.json")
    assert grade.validate_real_case(case) == []
    assert run.competitor_applies({"name": "humanizer", "competes_on": ["anti-slop-editing"]}, case)
    assert run.competitor_applies({"name": "marketing-copywriting", "competes_on": ["post-writing"]}, case)
    assert not run.competitor_applies({"name": "resumeskills", "competes_on": ["career-documents"]}, case)


def test_parse_score_reads_the_judge_json_and_rejects_out_of_range():
    assert wb.parse_score('```json\n{\n  "score": 7,\n  "reason": "ok"\n}\n```') == 7
    assert wb.parse_score('{"score": "10", "reason": "x"}') == 10
    assert wb.parse_score('{"score": 11}') is None
    assert wb.parse_score("no json here") is None


def test_off_language_pairs_leave_the_same_language_comparison_only():
    assert wb.mostly_han("关于非法集资案件的通告" * 5 + " (WeChat)") and not wb.mostly_han("A notice that quotes 通告 once.")
    records = [{"case": f"writingbench/{i}", "host": "omp", "rep": 1, "condition": cond, "score": score,
                "opened": False, "off_language": off, "domain": "Education"}
               for i, (base, skill, base_off, skill_off) in enumerate(
                   [(5.0, 6.0, False, False), (5.0, 7.0, False, False), (9.0, 2.0, True, False), (4.0, 8.0, False, True)])
               for cond, score, off in (("baseline", base, base_off), ("skill", skill, skill_off))]
    summary = wb.summarize(records)
    assert summary["off_language"] == {"baseline": 1, "skill": 1}
    assert summary["skill_minus"]["baseline"]["n_cases"] == 4
    same = summary["skill_minus_same_language"]["baseline"]
    assert same["n_cases"] == 2 and same["diff"] == 1.5
