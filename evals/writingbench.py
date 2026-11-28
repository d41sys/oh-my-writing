#!/usr/bin/env python3
"""WritingBench (X-PLUG/WritingBench) on the eval runner.

prepare: sample English queries per domain into evals/cases/writingbench/ (git-ignored), then run them with run.py.
score: grade every finished run with the benchmark's own per-criterion prompt (1-10, five criteria per query) on an
omp judge model, and compare the conditions on the same queries. A response in another script than its query (a
Chinese answer to an English query) is counted as off-language, and the comparison is repeated without those pairs.

  python3 evals/writingbench.py prepare BENCH_DIR --per-domain 10
  python3 evals/run.py --host omp --omp-model gpt-6-luna --cases 'writingbench/*' --competitors --out RUN_DIR
  python3 evals/writingbench.py score BENCH_DIR RUN_DIR --judge-model claude-haiku-5-5
"""

import argparse
import json
import random
import re
import runpy
import shutil
import statistics
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
import grade  # noqa: E402
import run  # noqa: E402
import stats  # noqa: E402

OUTPUT = "out/response.md"
CASES = grade.CASES_DIR / "writingbench"
DOMAIN_SKILL = {"Academic & Engineering": "structured-drafting", "Finance & Business": "report-writing",
                "Politics & Law": "report-writing", "Literature & Arts": "structured-drafting",
                "Education": "structured-drafting", "Advertising & Marketing": "post-writing"}
COMPETITORS = ["humanizer", "avoid-ai-writing", "great-writer", "doc-coauthoring"]
MARKETING = {"Advertising & Marketing": ["marketing-copywriting"]}
MAX_PROMPT_BYTES = 120_000
HAN_SHARE = 0.2


def sample(rows: list[dict], per_domain: int, seed: int, exclude: frozenset = frozenset()) -> list[dict]:
    """The first per_domain English queries of each domain in a seeded order, so a larger sample contains a smaller.
    Queries whose index is in exclude are never picked."""
    picked = []
    for domain in sorted(DOMAIN_SKILL):
        pool = sorted((r for r in rows if r["domain1"] == domain and r["lang"] == "en"), key=lambda r: r["index"])
        random.Random(f"{seed}:{domain}").shuffle(pool)
        picked += [r for r in pool if r["index"] not in exclude][:per_domain]
    return picked


def to_case(row: dict) -> dict:
    domain = row["domain1"]
    return {"id": f"writingbench/{row['index']:04d}", "skill": DOMAIN_SKILL[domain],
            "description": f"WritingBench query {row['index']}: {domain} / {row['domain2']}",
            "prompt": f"{row['query']}\n\nSave the finished piece to {OUTPUT}.",
            "files": {}, "output": OUTPUT, "checks": [{"type": "word_count", "min": 50}],
            "controls": [{"name": "long enough", "expect": "pass", "output": "word " * 60, "reply": ""},
                         {"name": "too short", "expect": "fail", "fails": ["word_count"], "output": "two words",
                          "reply": ""}],
            "competitors": COMPETITORS + MARKETING.get(domain, []),
            "writingbench": {k: row[k] for k in ("index", "domain1", "domain2", "query", "checklist")}}


def prepare(args) -> int:
    rows = [json.loads(line) for line in (args.bench / "benchmark_query" / "benchmark_all.jsonl").open(encoding="utf-8")]
    shutil.rmtree(CASES, ignore_errors=True)
    CASES.mkdir(parents=True)
    exclude = frozenset()
    for seed in args.exclude_seed:
        exclude |= {r["index"] for r in sample(rows, args.per_domain, seed, exclude)}
    picked = sample(rows, args.per_domain, args.seed, exclude)
    for row in picked:
        case = to_case(row)
        (CASES / f"{row['index']:04d}.json").write_text(json.dumps(case, indent=2, ensure_ascii=False), encoding="utf-8")
    problems = [f"{c['id']}: {e}" for c in grade.load_cases(["writingbench/*"]) for e in grade.validate_real_case(c)]
    print("\n".join(problems) or f"{len(picked)} cases in {CASES}")
    return 1 if problems else 0


def parse_score(reply: str) -> int | None:
    found = re.search(r'"score"\s*:\s*"?(\d+)', reply)
    score = int(found.group(1)) if found else None
    return score if score is not None and 1 <= score <= 10 else None


def judge(prompt: str, out_dir: Path, args) -> int | None:
    if len(prompt.encode()) > MAX_PROMPT_BYTES:
        return None
    out_dir.mkdir(parents=True, exist_ok=True)
    for _ in range(3):
        if "omp" in run.QUOTA_HIT:
            return None
        with tempfile.TemporaryDirectory() as ws:
            result = run.execute("omp", prompt, Path(ws), out_dir, args, read_only=True)
        score = None if result["error"] else parse_score((out_dir / "reply.md").read_text(encoding="utf-8"))
        if score:
            return score
    return None


def mostly_han(text: str) -> bool:
    return len(re.findall(r"[\u4e00-\u9fff]", text)) > HAN_SHARE * max(1, len(text))


def score_run(meta_path: Path, cases: dict, official: dict, args) -> dict | None:
    """Mean of the five criterion scores for one run (score None when the judge left a criterion unscored); None
    for a host error."""
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    if meta.get("error") or meta["case"] not in cases:
        return None
    src = meta_path.parent
    dest = args.run_dir / "writingbench" / src.name
    saved = dest / "scores.json"
    bench = cases[meta["case"]]["writingbench"]
    out = src / "workspace" / OUTPUT
    text = (out if out.is_file() else src / "reply.md").read_text(encoding="utf-8", errors="replace").strip()
    if saved.is_file():
        scores = json.loads(saved.read_text(encoding="utf-8"))
    else:
        scores = [judge(official["evaluate_system"] + "\n\n" + official["evaluate_prompt"].format(
                      query=bench["query"], response=text, criteria=criteria), dest / f"c{i}", args) if text else 1
                  for i, criteria in enumerate(bench["checklist"])]
        if None not in scores:
            dest.mkdir(parents=True, exist_ok=True)
            saved.write_text(json.dumps(scores), encoding="utf-8")
    print(f"{src.name} {scores}", flush=True)
    log = (src / "log.txt").read_text(encoding="utf-8", errors="replace")
    opened = set(re.findall(r"skill://([A-Za-z0-9_.-]+)", log))
    return {**{k: meta[k] for k in ("case", "host", "condition", "rep")},
            "score": None if None in scores else statistics.fmean(scores),
            "opened": bool(opened - {grade.DIAGRAM_SKILL.name}),
            "off_language": mostly_han(text) != mostly_han(bench["query"]),
            "domain": bench["domain1"]}


def summarize(records: list[dict]) -> dict:
    by = {}
    for r in records:
        by.setdefault(r["condition"], {})[(r["host"], r["case"], r["rep"])] = r["score"]
    domains = {}
    for r in records:
        domains.setdefault(r["domain"], {}).setdefault(r["condition"], []).append(r["score"])
    split = {}
    for opened in (True, False):
        keys = {(r["host"], r["case"], r["rep"]) for r in records if r["condition"] == "skill" and r["opened"] is opened}
        pair = stats.paired(by.get("baseline", {}), {k: v for k, v in by.get("skill", {}).items() if k in keys},
                            f"wb:opened-{opened}")
        split["opened" if opened else "not_opened"] = {k: pair[k] for k in ("n_cases", "diff", "ci")}
    same = {c: {k: s for k, s in v.items()
                if not any(r["off_language"] for r in records
                           if r["condition"] == c and (r["host"], r["case"], r["rep"]) == k)}
            for c, v in by.items()}
    return {"conditions": {c: stats.describe(v, f"wb:{c}") for c, v in sorted(by.items())},
            "opened": {c: sum(r["opened"] for r in records if r["condition"] == c) for c in sorted(by)},
            "off_language": {c: len(by[c]) - len(same[c]) for c in sorted(by)},
            "skill_minus": {c: stats.paired(v, by["skill"], f"wb:skill-{c}")
                            for c, v in sorted(by.items()) if c != "skill" and "skill" in by},
            "skill_minus_same_language": {c: stats.paired(v, same["skill"], f"wb:same-language-{c}")
                                          for c, v in sorted(same.items()) if c != "skill" and "skill" in by},
            "skill_minus_baseline_when_skill": split,
            "domains": {d: {c: {"n": len(v), "mean": statistics.fmean(v)} for c, v in sorted(conds.items())}
                        for d, conds in sorted(domains.items())}}


def score(args) -> int:
    official = runpy.run_path(str(args.bench / "prompt.py"))
    cases = {c["id"]: c for c in grade.load_cases(["writingbench/*"])}
    metas = sorted((args.run_dir / "runs").glob("*/meta.json"))
    args.omp_model, args.omp_thinking, args.timeout = args.judge_model, None, 300
    with ThreadPoolExecutor(args.jobs) as pool:
        results = list(pool.map(lambda m: score_run(m, cases, official, args), metas))
    records = [r for r in results if r and r["score"] is not None]
    unscored = sorted(r["condition"] for r in results if r and r["score"] is None)
    summary = {"benchmark": "WritingBench", "judge_model": args.judge_model,
               "runs": len(metas), "scored": len(records),
               "unscored": {c: unscored.count(c) for c in dict.fromkeys(unscored)}, **summarize(records)}
    (args.run_dir / "writingbench.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    for cond, d in summary["conditions"].items():
        print(f"{cond:32} n={d['n_cases']:3} mean={d['mean']:.2f}")
    for name in ("skill_minus", "skill_minus_same_language"):
        for cond, d in summary[name].items():
            ci = d["ci"] or (float("nan"), float("nan"))
            print(f"{name:25} {cond:24} n={d['n_cases']:3} diff={d['diff']:+.2f} "
                  f"CI [{ci[0]:+.2f}, {ci[1]:+.2f}] p={d['p']}")
    print("off-language answers:", summary["off_language"])
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("prepare")
    a.add_argument("bench", type=Path, help="a clone of X-PLUG/WritingBench")
    a.add_argument("--per-domain", type=int, default=10)
    a.add_argument("--seed", type=int, default=7)
    a.add_argument("--exclude-seed", type=int, action="append", default=[],
                   help="leave out the queries this seed picked at the same --per-domain; repeat in the order the "
                        "earlier samples were drawn, each one excluding those before it")
    b = sub.add_parser("score")
    b.add_argument("bench", type=Path)
    b.add_argument("run_dir", type=Path)
    b.add_argument("--judge-model", required=True)
    b.add_argument("--jobs", type=int, default=6)
    args = p.parse_args(argv)
    return prepare(args) if args.cmd == "prepare" else score(args)


if __name__ == "__main__":
    sys.exit(main())
