"""Regression tests ensuring the five real-user feedback failure modes remain encoded
as general rules across the affected skills without leaking private session specifics.
"""

from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SKILLS = REPO / "skills"


def _read(rel: str) -> str:
    return (SKILLS / rel).read_text(encoding="utf-8")


def test_career_documents_encodes_mission_by_role_family():
    skill = _read("career-documents/SKILL.md").lower()
    letters = _read("career-documents/references/letters-and-statements.md").lower()
    inventory = _read("career-documents/assets/evidence-inventory-template.md").lower()
    checks = _read("career-documents/eval.md").lower()
    for text in (skill, letters, inventory, checks):
        assert "role family" in text
        assert "mission" in text
    assert "adjacent" in skill and "evidence" in skill


def test_career_documents_encodes_user_confirmed_gaps_plain_letters_and_bold_metrics():
    skill = _read("career-documents/SKILL.md").lower()
    resumes = _read("career-documents/references/resumes-and-cvs.md").lower()
    letters = _read("career-documents/references/letters-and-statements.md").lower()
    assert "user-confirmed" in skill and "user-confirmed" in letters
    assert "bold run-in" in skill and "bold run-in" in letters
    assert "metrics and impacts" in skill and "metrics and impacts" in resumes
    assert "scope" in skill and "scope" in resumes
    assert "repeat the same" in skill and "repeat the same" in resumes
    assert "stakeholder" in letters and "project management" in letters


def test_anti_slop_editing_encodes_structural_audit_and_scanner_clean_caveat():
    skill = _read("anti-slop-editing/SKILL.md").lower()
    structure = _read("anti-slop-editing/references/catalog-structure-format.md").lower()
    checks = _read("anti-slop-editing/eval.md").lower()
    assert "scanner clean, structure not clean" in skill
    assert "scanner clean, structure not clean" in checks
    assert "bold run-in" in skill and "bold run-in" in structure
    assert "aphorism" in skill and "aphorism" in structure
    assert "mission" in skill and "mission" in structure
    assert "templated clos" in skill or "templated clos" in structure


def test_evidence_grounded_writing_distinguishes_not_on_record_from_false_and_definitions():
    skill = _read("evidence-grounded-writing/SKILL.md").lower()
    ledger = _read("evidence-grounded-writing/assets/claims-ledger-template.md").lower()
    strength = _read("evidence-grounded-writing/references/claim-strength.md").lower()
    checks = _read("evidence-grounded-writing/eval.md").lower()
    assert "not on record" in skill and "not-on-record" in ledger
    assert "first-person negative" in skill and "first-person negative" in checks
    assert "definition level" in skill and "definition level" in strength and "definition level" in checks
    assert "rule out" in skill and "rule out" in strength


def test_latex_editing_and_pdf_inspection_rules_encoded():
    for rel in (
        "career-documents/SKILL.md",
        "career-documents/references/resumes-and-cvs.md",
        "paper/SKILL.md",
        "paper/references/paper-spine.md",
        "paper/references/review.md",
    ):
        text = _read(rel).lower()
        assert "literal string replacement" in text or "literal" in text, rel
        assert "sed" in text, rel
        assert "pdf" in text and "spacing" in text, rel

