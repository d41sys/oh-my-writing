"""study_check.py must not read a cut-off or miscounted judge reply as a clean text."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "evals"))
import study_check  # noqa: E402


def test_parse_groups_instances_by_kind():
    got = study_check.parse("CAUSE | small pads | guessed\n- OWN | fewer orders | not in input\nTOTAL: 2\n")
    assert got["CAUSE"] == ["small pads | guessed"] and len(got["OWN"]) == 1 and got["LIMIT"] == []


def test_parse_accepts_a_clean_text():
    assert not any(study_check.parse("TOTAL: 0").values())


def test_parse_rejects_cut_off_or_miscounted_replies():
    assert study_check.parse("CAUSE | small pads | guessed") is None
    assert study_check.parse("CAUSE | small pads | guessed\nTOTAL: 3") is None


def test_report_leaves_ungraded_texts_out_of_n():
    clean = study_check.parse("TOTAL: 0")
    rows = [{"case": "c", "condition": "skill", "rep": 1, "faults": clean},
            {"case": "c", "condition": "skill", "rep": 2, "faults": None}]
    text = study_check.report(rows)
    assert "| skill | 1 |" in text and "Not graded: 1" in text
