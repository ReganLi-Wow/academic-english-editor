#!/usr/bin/env python3
"""Flag changed numeric tokens in two UTF-8 excerpts. Always review the meaning."""

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import unicodedata


# Keep decimal precision. Only recognize unambiguous English thousands groups.
NUMBER = re.compile(
    r"(?:(?P<sign>[+±−-])[ \t]*)?"
    r"(?P<value>(?:[0-9]{1,3}(?:,[0-9]{3})+(?![0-9])|[0-9]+)(?:\.[0-9]+)?|\.[0-9]+)"
    r"(?P<exp>[eE][+−-]?[0-9]+)?"
)
# Use simple adjacent labels. Letter case can be consequential (N, n, Q, q).
PREFIX = re.compile(
    r"(?:(?<![a-zA-Z0-9])(?P<label>SD|SE|CI|IQR|OR|RR|HR|\|r\||[PpQqrnN])"
    r"(?:[ \t]*(?:[- ]?[Vv]alue|值))?[ \t]*)?"
    r"(?P<op><=|>=|≤|≥|≠|<|>|=|≈|~)?[ \t]*$"
)
UNITS = (
    (r"percentage[ \t-]+points?(?![a-z])|个百分点", "pp"),
    (r"percent(?![a-z])|%", "%"),
    (r"‰", "‰"),
    (r"times(?![a-z])|倍", "times"),
    (r"days?(?![a-z])|天|日", "d"),
    (r"weeks?(?![a-z])|周", "wk"),
    (r"months?(?![a-z])|个月", "mo"),
    (r"years?(?![a-z])|年", "yr"),
    (r"hours?(?![a-z])|h(?![a-z])|小时", "h"),
    (r"min(?:ute)?s?(?![a-z])|分钟", "min"),
    (r"sec(?:ond)?s?(?![a-z])|s(?![a-z])|秒", "s"),
)
SUFFIX = [(re.compile(pattern, re.I), label) for pattern, label in UNITS]
NOTICE = ("Review all claims in context. Matching tokens cannot establish agreement "
          "of groups, time, wording, units or conclusions.")


def tokens(text):
    """Yield a normalized token and its original one-based line number."""
    for lineno, line in enumerate(text.splitlines(), 1):
        # Normalize full-width digits without converting a superscript into a digit.
        line = "".join(unicodedata.normalize("NFKC", c) if "\uff01" <= c <= "\uff5e"
                       else c for c in line)
        line = line.replace("\u00a0", " ").replace("\u202f", " ")
        for match in NUMBER.finditer(line):
            start, end = match.span()
            sign = (match["sign"] or "").replace("−", "-")
            left = line[max(0, start - 70):start].rstrip()
            if match["sign"] == "-" and start and line[start - 1] in "0123456789%":
                # Only a tight ASCII hyphen is treated as a range separator.
                # Preserve explicit minus signs and negative values in adjacent cells.
                sign = ""
            value = match["value"].replace(",", "")
            if value.startswith("."):
                value = "0" + value
            power = (match["exp"] or "").lower().replace("−", "-")
            pre = PREFIX.search(left)
            label = pre["label"] or ""
            op = {"<=": "≤", ">=": "≥"}.get(pre["op"], pre["op"] or "")
            right = line[end:end + 40].lstrip()
            unit = next((u for rx, u in SUFFIX if rx.match(right)), "")
            yield label + op + sign + value + power + unit, lineno


def index(text):
    positions = defaultdict(list)
    for token, lineno in tokens(text):
        positions[token].append(lineno)
    return positions


def compare(source, revision):
    """Report multiset differences and all possible locations, without raw prose."""
    before, after = index(source), index(revision)
    a = Counter({k: len(v) for k, v in before.items()})
    b = Counter({k: len(v) for k, v in after.items()})

    def describe(delta, positions):
        return [{"token": k, "count": delta[k], "candidate_lines": positions[k]}
                for k in sorted(delta)]

    return {"source_tokens": sum(a.values()), "revision_tokens": sum(b.values()),
            "removed": describe(a - b, before), "added": describe(b - a, after),
            "notice": NOTICE}


def read_text(path):
    if not path.is_file():
        raise ValueError("expected a regular file")
    text = path.read_text(encoding="utf-8-sig")
    if "\x00" in text:
        raise ValueError("expected plain text")
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("revision", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        result = compare(read_text(args.source), read_text(args.revision))
    except (OSError, ValueError):
        parser.error("Both inputs must be readable UTF-8 plain-text files.")
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return
    print(f"Numeric tokens   source {result['source_tokens']}   revision {result['revision_tokens']}")
    for key in ("removed", "added"):
        for item in result[key]:
            lines = ", ".join(map(str, item["candidate_lines"]))
            print(f"{key:7}  {item['token']}  count {item['count']}  candidate lines {lines}")
    if not result["removed"] and not result["added"]:
        print("No numeric token differences detected.")
    print(NOTICE)


if __name__ == "__main__":
    main()
