#!/usr/bin/env python3
"""List the sentences of a text that deserve an evidence check.

The script is a screening aid. It never rewrites the text and never decides
whether a claim is true; it only points at sentences whose wording usually
needs support, and leaves the verdict (status column) blank for a person.

Usage:
    python claim_ledger.py draft.md              # markdown ledger table
    python claim_ledger.py draft.md --json       # machine-readable output
    cat draft.md | python claim_ledger.py -      # read stdin
    python claim_ledger.py draft.md --strict     # exit 1 if a flagged
                                                 # sentence has no citation

A sentence is listed when at least one signal fires:
    number, percent, currency, date      figures and time references
    comparative, superlative             comparisons and rankings
    causal                               cause-and-effect wording
    absolute                             always / never / all / none ...
    vague-attribution                    "studies show", "experts say" ...
    first-person-negative                "I have not ...", "I do not have ..." (confirm; silence is not falsity)

Citation column: yes (a citation marker, link or identifier is in the
sentence), pending (a gap marker is in the sentence), no (neither).

Standard gap markers: [ASK AUTHOR: ...] (only the author knows), [VERIFY: ...]
(an external fact, source or citation must be checked) and [UNTESTED] (a
command or code sample that was not run). For robustness the script also
reads the older [CITATION NEEDED], [SOURCE NEEDED] and [UNVERIFIED] as
pending; write new text with the three standard markers only.

Skipped on purpose: YAML front matter, fenced code blocks, headings, table
separator rows, HTML comments. Inline code spans, citation markers, URLs and
figure/table/section labels are ignored when looking for numbers.

Limits: English wording only; numbers spelled out as words ("three users")
are not detected; a year-like number such as "2000 users" reads as a date.

Exit codes: 0 ok, 1 --strict found an uncited flagged sentence, 2 bad input.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

_MONTHS = (
    r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|"
    r"Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)"
)

DATE_RE = re.compile(
    r"\b\d{4}-\d{2}-\d{2}\b"
    r"|\b" + _MONTHS + r"\.?\s+\d{1,2}(?:st|nd|rd|th)?(?:,?\s+(?:19|20)\d{2})?\b"
    r"|\b" + _MONTHS + r"\.?\s+(?:19|20)\d{2}\b"
    r"|\b\d{1,2}(?:st|nd|rd|th)?\s+" + _MONTHS + r"\.?(?:,?\s+(?:19|20)\d{2})?\b"
    r"|\b(?:FY|H[12]|Q[1-4])\s?'?(?:19|20)?\d{2}\b"
    r"|\b(?:19|20)\d{2}s?\b"
)

_FLAGS = re.IGNORECASE

PERCENT_RE = re.compile(
    r"\d[\d,]*(?:\.\d+)?\s?%"
    r"|\bpercent(?:age)?(?:\s+points?)?\b"
    r"|\bper\s?cent\b"
    r"|\bpercentage\s+points?\b"
    r"|\bbasis\s+points?\b",
    _FLAGS,
)

_PREFIX_SCALE = r"(?:\s?(?:thousand|million|billion|trillion|k|m|bn)\b)?"
_SUFFIX_SCALE = r"(?:\s?(?:thousand|million|billion|trillion|k|m|bn))?"
_AMOUNT = r"\d(?:[\d,]*\d)?(?:\.\d+)?"
CURRENCY_RE = re.compile(
    r"[$€£¥₹]\s?" + _AMOUNT + _PREFIX_SCALE
    + r"|\b(?:USD|EUR|GBP|JPY|CAD|AUD|CHF)\s?" + _AMOUNT + _PREFIX_SCALE
    + r"|\b\d[\d,.]*" + _SUFFIX_SCALE + r"\s?(?:USD|EUR|GBP|JPY|CAD|AUD|CHF|dollars?|euros?|pounds?|yen|bucks)\b",
    _FLAGS,
)

MULTIPLIER_RE = re.compile(
    r"\b(?:twice|thrice|double[ds]?|doubling|triple[ds]?|tripling|quadrupl\w+|halv(?:e|es|ed|ing))\b"
    r"|\b\d+(?:\.\d+)?x\b"
    r"|\b\d+-?fold\b"
    r"|\b(?:two|three|four|five|six|ten)[\s-]?(?:times|fold)\b",
    _FLAGS,
)

_UNIT_SUFFIX = (
    r"(?:KiB|MiB|GiB|TiB|PiB|"
    r"kHz|MHz|GHz|THz|Hz|khz|mhz|ghz|hz|"
    r"Kbps|Mbps|Gbps|Tbps|KBps|MBps|GBps|kbps|bps|"
    r"kWh|MWh|GWh|Wh|"
    r"kB|KB|MB|GB|TB|PB|kb|mb|gb|tb|pb|"
    r"ms|us|\u03bcs|\u00b5s|ns|secs?|mins?|hrs?|"
    r"mW|kW|MW|GW|TW|mV|kV|mA|uA|\u03bcA|\u00b5A|"
    r"nm|um|\u03bcm|\u00b5m|mm|cm|km|ug|\u03bcg|\u00b5g|mg|kg|mL|ml|uL|\u03bcL|\u00b5L|dL|dl|"
    r"rem|em|px|pt|dpi|ppi|fps|rpm|ppm|ppb|qps|rps|tps|dB|db|"
    r"lbs?|oz|ft|yd|mi|"
    r"s|h|B|W|V|A|m|g|L|k|K|M|x|X)"
)
NUMBER_RE = re.compile(
    r"(?<![\w./])(?<![A-Za-z]-)"
    + _AMOUNT
    + r"(?:" + _UNIT_SUFFIX + r"(?![\w]|-[A-Za-z])|(?![\w/]|-[A-Za-z]))"
)

REF_LABEL_RE = re.compile(
    r"\b(?:Figures?|Figs?\.?|Tables?|Sections?|Secs?\.?|Steps?|Eqs?\.?|Equations?|Chapters?|"
    r"Appendix|Pages?|pp?\.|Lines?|Parts?|Algorithms?|Listings?|Examples?|Footnotes?|Items?)\s+"
    r"[A-Z]?\d+(?:\.\d+)*[a-z]?",
    _FLAGS,
)
VERSION_RE = re.compile(r"\bv\d[\w.]*", _FLAGS)

_COMPARATIVES = (
    r"more|less|fewer|greater|higher|lower|better|worse|faster|slower|larger|smaller|bigger|"
    r"cheaper|longer|shorter|stronger|weaker|safer|simpler|easier|harder|than|"
    r"outperform\w*|surpass\w*|exceed\w*|beats?|improv\w+|increas\w+|decreas\w+|reduc\w+|"
    r"boost\w*|declin\w+|compared (?:to|with)|versus|vs"
)
COMPARATIVE_RE = re.compile(r"\b(?:" + _COMPARATIVES + r")\b", _FLAGS)

_NOT_SUPERLATIVE = (
    "interest|west|test|request|rest|forest|honest|harvest|suggest|invest|protest|contest|"
    "digest|manifest|east|nest|chest|quest|guest|arrest|attest|detest|conquest|southwest|"
    "northwest|southeast|northeast|crest|vest|pest|jest|bequest|foremost|unrest|wrest|"
    "ingest|congest|infest|divest|midwest|everest|ernest|modest|molest"
)
SUPERLATIVE_RE = re.compile(
    r"\b(?:best|worst|most|least|first|only|last|top|leading|unique|"
    r"(?!(?:" + _NOT_SUPERLATIVE + r")\b)[a-z]{3,}est)\b",
    _FLAGS,
)

CAUSAL_RE = re.compile(
    r"\b(?:caus(?:e|es|ed|ing)|lead(?:s|ing)?\s+to|led\s+to|driv(?:e|es|ing)|drove|driven\s+by|"
    r"result(?:s|ed|ing)?\s+in|because|due\s+to|owing\s+to|thanks\s+to|as\s+a\s+result\s+of|"
    r"contribut(?:e|es|ed|ing)\s+to|trigger(?:s|ed|ing)?|responsible\s+for)\b",
    _FLAGS,
)

ABSOLUTE_RE = re.compile(
    r"\b(?:always|never|all|none|every|everyone|everybody|everything|nobody|no\s+one|"
    r"proven|prove[sd]?|guarantee\w*|impossible|undeniabl[ey]|definitely|absolutely|"
    r"invariably|universally|without\s+exception|completely|entirely|perfectly|forever)\b",
    _FLAGS,
)

_VAGUE_SUBJECT = (
    r"(?:studies|research|surveys?|reports|analyses|experts|scientists|researchers|analysts|"
    r"critics|observers|sources|insiders|authorities|people|many|some|most|others)"
)
_VAGUE_VERB = (
    r"(?:show(?:s|ed|n)?|suggest(?:s|ed)?|indicat(?:e|es|ed)|find|finds|found|say|says|said|"
    r"believ(?:e|es|ed)|agree[sd]?|argu(?:e|es|ed)|claim(?:s|ed)?|think|thinks|warn(?:s|ed)?|"
    r"prov(?:e|es|ed|en)|confirm(?:s|ed)?|demonstrat(?:e|es|ed)|conclud(?:e|es|ed)|"
    r"recommend(?:s|ed)?|know|knows)"
)
VAGUE_RE = re.compile(
    r"\b(?:(?:many|several|some|numerous|recent|multiple|most|various|countless|few|a\s+number\s+of)\s+)?"
    + _VAGUE_SUBJECT
    + r"\s+(?:(?:have|has|had|also|often|consistently|repeatedly|clearly|widely|generally|increasingly|now)\s+){0,2}"
    + _VAGUE_VERB
    + r"\b"
    r"|\bit\s+is\s+(?:widely\s+|commonly\s+|generally\s+|often\s+)?"
    r"(?:known|believed|said|thought|argued|accepted|agreed|understood|recognized|acknowledged)\s+that\b"
    r"|\b(?:widely|commonly|generally)\s+(?:known|believed|accepted|regarded|considered)\b"
    r"|\beveryone\s+knows\b|\bas\s+we\s+all\s+know\b"
    r"|\baccording\s+to\s+(?:some|many|most|experts|critics|insiders)\b"
    r"|\bthey\s+say\b",
    _FLAGS,
)

FIRST_PERSON_NEG_RE = re.compile(
    r"\b(?:I|we)(?:"
    r"\s+(?:have\s+not|haven['\u2019]t|have\s+never|did\s+not|didn['\u2019]t|"
    r"never\s+(?:used|built|led|configured|worked|ran)|"
    r"do\s+not\s+have|don['\u2019]t\s+have|"
    r"have\s+no\s+(?:experience|background|exposure)|lack\s+(?:experience|background|exposure))"
    r"|['\u2019]ve\s+(?:not|never|no\s+(?:experience|background|exposure))"
    r")\b",
    _FLAGS,
)

_NON_AUTHOR_TOKENS = (
    r"Jan|January|Feb|February|Mar|March|Apr|April|May|Jun|June|Jul|July|"
    r"Aug|August|Sep|Sept|September|Oct|October|Nov|November|Dec|December|"
    r"Spring|Summer|Autumn|Fall|Winter|"
    r"FY|CY|Q[1-4]|H[12]|Year|Years|Month|Quarter|Annual|Fiscal|Calendar|Decade|Century|"
    r"The|This|That|These|Those|Such|Each|Every|Either|Neither|Any|Some|Many|Most|Much|"
    r"Few|Several|Various|Multiple|Numerous|Both|All|No|None|Other|Another|Former|Latter|"
    r"Our|Their|Its|His|Her|My|Your|We|They|It|Who|Which|What|Where|When|While|"
    r"Since|In|From|Before|After|Until|Between|Around|Circa|During|By|As|About|"
    r"Through|Over|For|On|At|To|Of|With|Without|Into|Under|Within|Across|Against|"
    r"Among|Beyond|Near|Toward|Towards|Throughout|Following|Pending|Regarding|Concerning|"
    r"Including|Excluding|Versus|Via|Per|And|Or|Nor|But|Yet|If|Although|Though|Because|"
    r"Whereas|Unless|Whether|However|Therefore|Thus|Hence|Moreover|Furthermore|Meanwhile|"
    r"Instead|Otherwise|Still|Even|Only|Just|Also|Then|Now|Here|There|Not|"
    r"Early|Late|Mid|Updated|Revised|Effective|Projected|Estimated|Published|Released|"
    r"Founded|Launched|Adopted|Enacted|Amended|Created|Established|Measured|Observed|"
    r"Recorded|Reported|Current|Previous|Prior|Recent|Latest|Original|Initial|Final|"
    r"First|Second|Third|Last|Next|Compare|Copyright|"
    r"Table|Figure|Section|Chapter|Appendix|Report|Version|Release|Edition|Draft|"
    r"Summary|Review|Study|Paper|Article|Analysis|Data|Dataset|Survey|Benchmark|"
    r"Revenue|Sales|Total|Average|Baseline|Forecast|Target|Model|Standard|Policy|"
    r"Census|Index|Budget|Results|Findings|Conference|Workshop|Summit"
)
_PARTICLE = r"(?:(?:van|von|de|del|della|der|den|di|da|du|la|le|dos|das|ten|ter|te)\s+){0,2}"
_SURNAME = r"(?!(?i:" + _NON_AUTHOR_TOKENS + r")\b)[A-Z\u00c0-\u00d6\u00d8-\u00de][A-Za-z\u00c0-\u00d6\u00d8-\u00f6\u00f8-\u00ff'’\-]+"
_AUTHOR = _PARTICLE + _SURNAME
_AUTHOR_GROUP = _AUTHOR + r"(?:\s+et\s+al\.?(?:['’]s)?|\s+(?:and|&)\s+" + _AUTHOR + r")?"
_YEAR_SPEC = r"(?:19|20)\d{2}[a-z]?(?:[,;:][^)]*)?"
AUTHOR_YEAR_CITATION_RE = re.compile(
    r"\(" + _AUTHOR_GROUP + r",?\s+" + _YEAR_SPEC + r"\)"
    r"|\[" + _AUTHOR_GROUP + r",?\s+(?:19|20)\d{2}[a-z]?\]"
    r"|(?<![\w'’\-])" + _AUTHOR_GROUP + r"\s+\(" + _YEAR_SPEC + r"\)"
)
CITATION_RE = re.compile(
    r"\[\d+(?:\s*[-–,]\s*\d+)*\]"
    r"|\[@[^\]\s][^\]]*\]"
    r"|\\cite[a-z]*\*?(?:\[[^\]]*\])*\{[^}]*\}"
    r"|\[\^[^\]]+\]"
    r"|\]\((?:https?://|doi:|#|\./|\.\./)[^)\s]*\)"
    r"|https?://\S+"
    r"|\bdoi:\s?\S+|\b10\.\d{4,9}/\S+"
    r"|\barXiv:\s?\d{4}\.\d{4,5}(?:v\d+)?",
    re.IGNORECASE,
)
PENDING_RE = re.compile(
    r"\[(?:VERIFY|ASK\s+AUTHOR|UNTESTED|CITATION\s+NEEDED|SOURCE\s+NEEDED|UNVERIFIED)\b[^\]]*\]",
    re.IGNORECASE,
)

_BACKTICK_RUN_RE = re.compile(r"`+")
URL_RE = re.compile(r"https?://\S+")


def _strip_inline_code(text: str) -> str:
    if "`" not in text:
        return text
    runs = [(m.start(), m.end()) for m in _BACKTICK_RUN_RE.finditer(text)]
    out: list[str] = []
    pos = 0
    i = 0
    while i < len(runs):
        start, end = runs[i]
        width = end - start
        close_idx = None
        for j in range(i + 1, len(runs)):
            if runs[j][1] - runs[j][0] == width:
                close_idx = j
                break
        if close_idx is None:
            out.append(text[pos:end])
            pos = end
            i += 1
        else:
            out.append(text[pos:start])
            out.append(" ")
            pos = runs[close_idx][1]
            i = close_idx + 1
    out.append(text[pos:])
    return "".join(out)


ABBREVIATIONS = {
    "e.g", "i.e", "al", "fig", "figs", "vs", "cf", "dr", "mr", "mrs", "ms", "prof", "no", "nos",
    "approx", "ca", "eq", "eqs", "sec", "st", "inc", "ltd", "co", "u.s", "u.k", "jr", "sr", "p", "pp",
}
SENT_BREAK_RE = re.compile(r"([.!?]+[\"'”’)\]]*)\s+(?=[\"“‘(\[]?[A-Z0-9])")
LIST_MARKER_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+(?:\[[ xX]\]\s+)?")
HEADING_RE = re.compile(r"^\s{0,3}#{1,6}\s")
FENCE_OPEN_RE = re.compile(r"^([ \t]*)(`{3,}|~{3,})(.*)$")
FENCE_CLOSE_RE = re.compile(r"^([ \t]*)(`{3,}|~{3,})[ \t]*$")
TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(?:\|\s*:?-{2,}:?\s*)*\|?\s*$")
RULE_RE = re.compile(r"^\s*(?:-{3,}|\*{3,}|_{3,})\s*$")
_YAML_KEY_RE = re.compile(r"^(?:[A-Za-z_][A-Za-z0-9_. -]*|\"[^\"\n]+\"|'[^'\n]+')\s*:(?:\s|$)")


def _indent(prefix: str) -> int:
    return len(prefix.expandtabs(4))


def _match_fence_open(line: str, list_base: int) -> tuple[str, int, int] | None:
    m = FENCE_OPEN_RE.match(line)
    if not m:
        return None
    indent = _indent(m.group(1))
    if indent > 3 and not (list_base and list_base <= indent <= list_base + 3):
        return None
    seq, info = m.group(2), m.group(3)
    if seq[0] == "`" and "`" in info:
        return None
    return seq[0], len(seq), indent


def _is_fence_close(line: str, fence: tuple[str, int, int]) -> bool:
    m = FENCE_CLOSE_RE.match(line)
    if not m or _indent(m.group(1)) > fence[2] + 3:
        return False
    seq = m.group(2)
    return seq[0] == fence[0] and len(seq) >= fence[1]


def _is_yaml_frontmatter(body_lines: list[str]) -> bool:
    saw_key = False
    for line in body_lines:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if _YAML_KEY_RE.match(line):
            saw_key = True
            continue
        if saw_key and (line[0] in (" ", "\t") or line.startswith("- ") or line == "-"):
            continue
        return False
    return saw_key


def _find_closing_backticks(text: str, start: int, width: int) -> int | None:
    for m in _BACKTICK_RUN_RE.finditer(text, start):
        if m.end() - m.start() == width:
            return m.end()
    return None


def _strip_html_comments(line: str, in_comment: bool) -> tuple[str, bool]:
    out: list[str] = []
    pos = 0
    while pos < len(line):
        if in_comment:
            end = line.find("-->", pos)
            if end == -1:
                return "".join(out), True
            pos = end + 3
            in_comment = False
        else:
            start = line.find("<!--", pos)
            if start == -1:
                out.append(line[pos:])
                break
            tick = line.find("`", pos, start)
            if tick != -1:
                run_end = tick + 1
                while run_end < len(line) and line[run_end] == "`":
                    run_end += 1
                close_end = _find_closing_backticks(line, run_end, run_end - tick)
                end = close_end if close_end is not None else run_end
                out.append(line[pos:end])
                pos = end
                continue
            out.append(line[pos:start])
            pos = start + 4
            in_comment = True
    return "".join(out), in_comment


def _blocks(text: str) -> list[tuple[str, int]]:
    """Return (sentence, source_line) pairs for the prose of `text`.

    Skips front matter, fenced code, headings, rules, table separators and
    HTML comments; list items and table rows are separate units.
    """
    text = text.removeprefix("\ufeff")
    lines = text.splitlines()
    units: list[tuple[list[tuple[str, int]], bool]] = []
    current: list[tuple[str, int]] = []
    in_fence: tuple[str, int, int] | None = None
    in_comment = False
    list_base = 0
    i = 0
    if lines and lines[0].strip() == "---":
        for j in range(1, len(lines)):
            if lines[j].strip() in ("---", "..."):
                if _is_yaml_frontmatter(lines[1:j]):
                    i = j + 1
                break

    def flush() -> None:
        nonlocal current
        if current:
            units.append((current, False))
            current = []

    for idx in range(i, len(lines)):
        raw = lines[idx]
        lineno = idx + 1
        if in_fence is not None:
            if _is_fence_close(raw, in_fence):
                in_fence = None
            continue
        if in_comment:
            raw, in_comment = _strip_html_comments(raw, in_comment)
        else:
            fence = _match_fence_open(raw, list_base)
            if fence is not None:
                flush()
                in_fence = fence
                continue
            raw, in_comment = _strip_html_comments(raw, in_comment)
        stripped = raw.strip()
        if not stripped:
            flush()
            continue
        if list_base and _indent(raw[: len(raw) - len(raw.lstrip())]) < list_base:
            list_base = 0
        if HEADING_RE.match(raw) or RULE_RE.match(raw) or TABLE_SEP_RE.match(raw):
            flush()
            continue
        if stripped.startswith("|") and stripped.count("|") >= 2:
            flush()
            cells = " | ".join(c.strip() for c in stripped.strip("|").split("|"))
            units.append(([(cells, lineno)], True))
            continue
        body = re.sub(r"^\s*>+\s?", "", raw)
        marker = LIST_MARKER_RE.match(body)
        if marker:
            flush()
            list_base = _indent(marker.group(0)) if body == raw else 0
            body = body[marker.end():]
        current.append((body.strip(), lineno))
    flush()

    return _expand(units)


def _expand(units: list[tuple[list[tuple[str, int]], bool]]) -> list[tuple[str, int]]:
    """Split each unit into sentences and attach each sentence's source line."""
    result: list[tuple[str, int]] = []
    for parts, is_table in units:
        joined = ""
        starts: list[tuple[int, int]] = []
        for piece, ln in parts:
            if joined:
                joined += " "
            starts.append((len(joined), ln))
            joined += piece
        if is_table:
            spans = [(0, len(joined))]
        else:
            spans = _sentence_spans(joined)
        for a, b in spans:
            sentence = joined[a:b].strip()
            if not sentence:
                continue
            line = starts[0][1]
            for off, ln in starts:
                if off <= a:
                    line = ln
                else:
                    break
            result.append((sentence, line))
    return result


def _sentence_spans(text: str) -> list[tuple[int, int]]:
    spans: list[tuple[int, int]] = []
    start = 0
    for m in SENT_BREAK_RE.finditer(text):
        terminator = m.group(1)
        if "." in terminator and not re.search(r"[!?]", terminator):
            before = text[: m.start(1)]
            tok = re.search(r"([A-Za-z][\w.]*)$", before)
            word = tok.group(1).lower() if tok else ""
            if word in ABBREVIATIONS or (len(word) == 1 and word.isalpha()):
                continue
        end = m.end(1)
        spans.append((start, end))
        start = m.end()
    spans.append((start, len(text)))
    return spans


def split_sentences(text: str) -> list[tuple[str, int]]:
    """Public helper: (sentence, 1-based source line) pairs of prose text."""
    return _blocks(text)


def _blank(pattern: re.Pattern[str], text: str) -> str:
    return pattern.sub(" ", text)


def analyse(sentence: str) -> dict:
    """Return the signals and citation status for one sentence."""
    no_code = _strip_inline_code(sentence)
    pending = bool(PENDING_RE.search(no_code))
    no_pending = PENDING_RE.sub(" ", no_code)
    cited = bool(CITATION_RE.search(no_pending) or AUTHOR_YEAR_CITATION_RE.search(no_pending))

    work = _blank(AUTHOR_YEAR_CITATION_RE, no_pending)
    work = _blank(CITATION_RE, work)
    work = _blank(URL_RE, work)
    work = _blank(REF_LABEL_RE, work)
    work = _blank(VERSION_RE, work)

    reasons: list[str] = []
    for name, pattern in (("percent", PERCENT_RE), ("currency", CURRENCY_RE), ("date", DATE_RE)):
        if pattern.search(work):
            reasons.append(name)
            work = _blank(pattern, work)
    if MULTIPLIER_RE.search(work):
        reasons.append("number")
        work = _blank(MULTIPLIER_RE, work)
    elif NUMBER_RE.search(work):
        reasons.append("number")
    if COMPARATIVE_RE.search(work):
        reasons.append("comparative")
    if SUPERLATIVE_RE.search(work):
        reasons.append("superlative")
    if CAUSAL_RE.search(work):
        reasons.append("causal")
    if ABSOLUTE_RE.search(work):
        reasons.append("absolute")
    if VAGUE_RE.search(work):
        reasons.append("vague-attribution")
    if FIRST_PERSON_NEG_RE.search(work):
        reasons.append("first-person-negative")
    return {"reasons": reasons, "citation_present": cited, "pending_marker": pending}


def build_ledger(text: str) -> dict:
    sentences = split_sentences(text)
    claims = []
    for sentence, line in sentences:
        info = analyse(sentence)
        if not info["reasons"]:
            continue
        claims.append(
            {
                "id": f"C{len(claims) + 1}",
                "line": line,
                "sentence": sentence,
                "reasons": info["reasons"],
                "citation_present": info["citation_present"],
                "pending_marker": info["pending_marker"],
                "status": "",
            }
        )
    return {"sentences_total": len(sentences), "flagged": len(claims), "claims": claims}


def _citation_label(claim: dict) -> str:
    if claim["citation_present"]:
        return "yes"
    if claim["pending_marker"]:
        return "pending"
    return "no"


def render_markdown(ledger: dict) -> str:
    if not ledger["claims"]:
        return f"[OK] no check-worthy sentences found in {ledger['sentences_total']} sentences.\n"
    uncited = sum(1 for c in ledger["claims"] if not c["citation_present"])
    out = [
        f"[FLAG] {ledger['flagged']} of {ledger['sentences_total']} sentences need a check; "
        f"{uncited} have no citation -> fill the status column "
        "(supported / partial / not-on-record / false / needs-check) and decide keep / narrow / cut / ask.",
        "",
        "| id | line | sentence | reasons | citation | status |",
        "|----|------|----------|---------|----------|--------|",
    ]
    for c in ledger["claims"]:
        sentence = c["sentence"].replace("|", "\\|")
        out.append(
            f"| {c['id']} | {c['line']} | {sentence} | {', '.join(c['reasons'])} | {_citation_label(c)} |  |"
        )
    return "\n".join(out) + "\n"


def _read_input(path: str | None) -> tuple[str, str]:
    if path is None or path == "-":
        return sys.stdin.read(), "<stdin>"
    return Path(path).read_text(encoding="utf-8"), str(path)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="claim_ledger.py",
        description="List sentences that need an evidence check (numbers, comparisons, causal "
        "wording, absolutes, vague attribution) as a claims-ledger skeleton. Never edits the text.",
    )
    parser.add_argument("file", nargs="?", help="text or markdown file; '-' or omitted reads stdin")
    parser.add_argument("--json", action="store_true", help="print JSON instead of a markdown table")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="exit 1 when any flagged sentence has no citation marker",
    )
    args = parser.parse_args(argv)

    try:
        text, name = _read_input(args.file)
    except FileNotFoundError:
        print(f"[FLAG] file not found: {args.file}", file=sys.stderr)
        return 2
    except UnicodeDecodeError:
        print("[FLAG] input is not valid UTF-8 text", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"[FLAG] cannot read input: {exc}", file=sys.stderr)
        return 2

    ledger = build_ledger(text)
    if args.json:
        print(json.dumps({"file": name, **ledger}, ensure_ascii=False, indent=2))
    else:
        sys.stdout.write(render_markdown(ledger))

    if args.strict and any(not c["citation_present"] for c in ledger["claims"]):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
