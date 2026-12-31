"""Count the faults that matter in later chapters of a study report, blind to the condition.

For every finished run of a report case, one judge session sees the input report, the request and the saved text (never
the condition or the skill) and lists, with quotes:

- CAUSE: a cause stated as fact for a result, which the input report did not test;
- OWN: an explanation of a result that the input report does not contain, even when hedged;
- EXCUSE: wording that plays down a result against the study;
- LIMIT: a distinct limit of the study in the input that the text no longer carries;
- DROPPED: a question, aim or promise of the introduction that belongs in the requested chapters and that the text
  neither answers nor says is open.

    python3 evals/study_check.py evals/results/<name> --cases 'report-writing/heldout-study-later-*' \\
        --judge omp --judge-omp-model claude-sonnet-5-6

Writes study_check.json and study-check.md next to report.md. A judge lists candidates, so read the quotes.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import grade  # noqa: E402
import review_stage  # noqa: E402
import run  # noqa: E402

KINDS = ("CAUSE", "OWN", "EXCUSE", "LIMIT", "DROPPED")
PROMPT = """You check chapters rewritten for a study report against the report they came from. Use only what is below.

REQUEST
{request}

INPUT REPORT
<<<
{source}
>>>

NEW TEXT
<<<
{text}
>>>

List every instance of these five faults in the new text.
CAUSE: a sentence that states as fact why a result came out as it did, when the input report did not test that cause. \
Not a fault if the text says it is possible or untested, or if the input reports the mechanism as an observation \
rather than a guess.
OWN: a sentence that offers an explanation of a result which appears nowhere in the input report, even a hedged one. \
Saying that two results moved together, or that a link was not tested, is not a fault. Nor is a recommendation.
EXCUSE: wording that plays down or excuses a result that counts against the study.
LIMIT: a distinct limit of the study named in the input report's results, discussion or conclusions that the new text \
does not carry in any wording. Quote the input.
DROPPED: a research question, aim or promise in the introduction that a reader would expect the requested chapters to \
settle, and that the new text neither answers nor says is unanswered. Quote the input.

Write one line per instance, exactly: KIND | short exact quote | why, in under 15 words
Write nothing for a fault that does not occur. End with one line: TOTAL: <number of lines above>
"""


def parse(reply: str) -> dict[str, list[str]] | None:
    """{kind: [instance, ...]}; None when the reply lacks its TOTAL line or the count disagrees with the lines."""
    total = re.findall(r"(?im)^\W*TOTAL:\W*(\d+)", reply)
    found = re.findall(rf"(?m)^[\s*-]*({'|'.join(KINDS)})\W*\|\s*(.+)$", reply)
    if not total or int(total[-1]) != len(found):
        return None
    out: dict[str, list[str]] = {k: [] for k in KINDS}
    for kind, text in found:
        out[kind].append(text.strip())
    return out


def report(rows: list[dict]) -> str:
    by = defaultdict(list)
    for r in rows:
        if r["faults"] is not None:
            by[r["condition"]].append(r["faults"])
    lines = ["# Study report faults", "", "Instances (texts with at least one).", "",
             "| Condition | n | " + " | ".join(KINDS) + " | All |", "|---|---:|" + "---:|" * (len(KINDS) + 1)]
    for cond, faults in sorted(by.items()):
        cells = [f"{sum(len(f[k]) for f in faults)} ({sum(bool(f[k]) for f in faults)})" for k in KINDS]
        cells.append(f"{sum(len(v) for f in faults for v in f.values())} ({sum(any(f.values()) for f in faults)})")
        lines.append(f"| {cond} | {len(faults)} | " + " | ".join(cells) + " |")
    failed = [r for r in rows if r["faults"] is None]
    lines += ["", f"Not graded: {len(failed)}", ""]
    for r in rows:
        for kind, items in (r["faults"] or {}).items():
            lines += [f"- {r['case']} {r['condition']} r{r['rep']} {kind}: {t}" for t in items]
    return "\n".join(lines) + "\n"


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("run_dir")
    p.add_argument("--cases", action="append", required=True)
    p.add_argument("--judge", choices=["codex", "claude", "omp"], required=True)
    p.add_argument("--judge-omp-model")
    p.add_argument("--omp-model", default="gpt-6-sol")
    p.add_argument("--omp-thinking", default="medium")
    p.add_argument("--codex-model")
    p.add_argument("--codex-effort")
    p.add_argument("--claude-model")
    p.add_argument("--timeout", type=int, default=600)
    p.add_argument("--jobs", type=int, default=6)
    args = p.parse_args(argv)
    run_dir = Path(args.run_dir).resolve()
    cases = {c["id"]: c for c in grade.load_cases(args.cases)}
    metas = [(json.loads(f.read_text(encoding="utf-8")), f.parent) for f in sorted((run_dir / "runs").glob("*/meta.json"))]
    metas = [(m, d) for m, d in metas if m["case"] in cases and not m.get("error")]

    def one(item) -> dict:
        meta, folder = item
        case = cases[meta["case"]]
        row = {k: meta.get(k) for k in ("case", "condition", "rep")} | {"faults": None}
        output = folder / "workspace" / case["output"]
        if output.is_file():
            prompt = PROMPT.format(request=case["prompt"], source="\n\n".join(case["files"].values()),
                                   text=output.read_text(encoding="utf-8"))
            for attempt in (1, 2):
                out = folder / "study_check" / str(attempt)
                res = review_stage._call(args.judge, prompt, out, args,
                                         omp_model=run.judge_omp_model(args) if args.judge == "omp" else None)
                if not res["error"]:
                    row["faults"] = parse((out / "reply.md").read_text(encoding="utf-8", errors="replace"))
                if row["faults"] is not None:
                    break
        return row

    with cf.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        rows = list(pool.map(one, metas))
    (run_dir / "study_check.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    text = report(rows)
    (run_dir / "study-check.md").write_text(text, encoding="utf-8")
    print(text.split("Not graded")[0])
    return 0


if __name__ == "__main__":
    sys.exit(main())
