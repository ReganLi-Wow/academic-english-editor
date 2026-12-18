#!/usr/bin/env python3
"""Search the bundled decision bank locally. No text is submitted or rewritten."""

import argparse
import json
from pathlib import Path
import re
import unicodedata

BANK = Path(__file__).resolve().parents[1] / "references"
FILES = {"term": "terms.json", "pattern": "patterns.json"}
PROFILES = (
    "general", "methods", "prediction", "statistics",
    "quantities", "evidence", "writing", "reporting",
)
NOTICE = "Check the current manuscript definition before choosing an expression."


def normalize(text):
    """Normalize width, spacing and dash variants without stripping symbols."""
    value = unicodedata.normalize("NFKC", text).casefold()
    value = " ".join(re.sub("[‐‑‒–—−]", "-", value).split())
    # Chinese editorial copy often adds spaces at Latin and numeral boundaries.
    return re.sub(r"(?<=[\u3400-\u9fff]) +| +(?=[\u3400-\u9fff])", "", value)


def _matcher(value):
    """Match whole Latin tokens while allowing substrings of Chinese phrases."""
    left = r"(?<![a-z0-9])" if re.match("[a-z0-9]", value) else ""
    right = r"(?![a-z0-9])" if re.search("[a-z0-9]$", value) else ""
    return re.compile(left + re.escape(value) + right)


def _rank(entry, query, contains):
    if normalize(entry["id"]) == query:
        return 120
    head = [normalize(entry[k]) for k in ("zh", "en")]
    aliases = [normalize(s) for s in entry["aliases"]]
    if query in head:
        return 100
    if query in aliases:
        return 95
    if any(contains(v) for v in head):
        return 80
    if any(contains(v) for v in aliases):
        return 60
    # A single letter is useful as a defined symbol, rarely in ordinary prose.
    if re.fullmatch("[a-z]", query):
        return 0
    fields = ("when", "avoid", "example", "pattern", "why")
    if any(contains(normalize(entry[k])) for k in fields if k in entry):
        return 30
    if any(normalize(s) == query for s in entry["basis"]):
        return 15
    return 0


def lookup(query, profile=None, kind="term"):
    """Return ranked entries, optionally restricted to one task profile."""
    if profile is not None and profile not in PROFILES:
        raise ValueError("unknown profile")
    if kind not in (*FILES, "all"):
        raise ValueError("unknown kind")
    phrase = normalize(query)
    if not phrase:
        return []
    contains = _matcher(phrase).search
    results = []
    for label, name in FILES.items():
        if kind not in (label, "all"):
            continue
        entries = json.loads((BANK / name).read_text(encoding="utf-8"))
        for entry in entries:
            if profile is not None and entry["profile"] != profile:
                continue
            rank = _rank(entry, phrase, contains)
            if rank:
                results.append((rank, entry))
    results.sort(key=lambda pair: (-pair[0], pair[1]["id"]))
    return [entry for _, entry in results]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query", required=True, help="word, phrase, entry ID or basis ID")
    parser.add_argument("--kind", choices=(*FILES, "all"), default="term")
    parser.add_argument("--profile", choices=PROFILES, help="filter to exactly one profile")
    parser.add_argument("--limit", type=int, default=12, help="maximum entries shown")
    parser.add_argument("--json", action="store_true", help="emit structured output")
    args = parser.parse_args()
    if not normalize(args.query):
        parser.error("--query must contain visible text")
    if args.limit <= 0:
        parser.error("--limit must be positive")
    try:
        rows = lookup(args.query, args.profile, args.kind)
    except (OSError, ValueError, KeyError, TypeError):
        parser.error("Could not read the decision bank. Check the skill resources.")
    shown = rows[:args.limit]
    if args.json:
        report = dict(query=args.query, profile=args.profile, kind=args.kind,
                      matches=len(rows), items=shown, notice=NOTICE)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return
    print(f"{len(rows)} matches. Showing {len(shown)}. {NOTICE}")
    if not rows:
        print("Try another term or remove the profile filter. No automatic substitution.")
    for row in shown:
        print(f"\n{row['id']} [{row['profile']}] {row['zh']} — {row['en']}")
        if "pattern" in row:
            print("  Structure  " + row["pattern"])
            print("  Reason     " + row["why"])
            print("  Check      " + row["when"])
        else:
            print("  Use        " + row["when"])
            print("  Caution    " + row["avoid"])
            print("  Example    " + row["example"])
        print("  Basis      " + " ".join(row["basis"]))


if __name__ == "__main__":
    main()
