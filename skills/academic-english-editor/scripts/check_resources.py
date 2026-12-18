#!/usr/bin/env python3
"""Check the public resource files and representative tool behavior offline."""

import json
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
from compare_numbers import compare
from lookup_terms import lookup, PROFILES

ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "references"
SLUG = "academic-english-editor"
TITLE = "Academic English Editor"
COUNT = {"terms": 180, "patterns": 48, "review_cases": 36, "cases": 60, "sources": 32}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def rows(name, prefix, width, fields):
    data = json.loads((REF / (name + ".json")).read_text(encoding="utf-8"))
    require(len(data) == COUNT[name], f"count mismatch for {name}")
    for pos, entry in enumerate(data, 1):
        key = prefix + str(pos).zfill(width)
        require(entry.get("id") == key, f"bad ID or order at {key}")
        require(set(entry) == set(fields.split()), f"invalid fields at {key}")
        for field, value in entry.items():
            if field in ("aliases", "basis"):
                require(isinstance(value, list) and value and
                        all(isinstance(v, str) and v.strip() for v in value), f"bad {key}.{field}")
            else:
                require(isinstance(value, str) and value.strip(), f"empty {key}.{field}")
    return data


def check_version():
    skill = read("SKILL.md")
    ui = read("agents/openai.yaml")
    require(skill.startswith("---\nname: " + SLUG + "\n"), "check the skill name")
    version = re.search(r'^  version: "(\d+\.\d+\.\d+)"$', skill.split("---\n")[1], re.M)
    require(version, "missing version metadata")
    v = version.group(1)
    require(f"# {TITLE} v{v}\n" in skill and f'display_name: "{TITLE} v{v}"' in ui,
            "version or display name mismatch")
    require("$" + SLUG in ui and "allow_implicit_invocation: true" in ui,
            "check the UI invocation")
    require(f"**v{v}**" in read("README.md"), "check the release in README")
    for key, label in (("terms", "term decisions"), ("patterns", "patterns"),
                       ("sources", "source notes"), ("cases", "practice cases")):
        require(f"{COUNT[key]} {label}" in read("README.md"), "stale count in README for " + key)
    first = re.search(r"^## ([0-9.]+) · ", read("CHANGELOG.md"), re.M)
    require(first and first.group(1) == v, "check the first changelog entry")
    return v


def check_links():
    count = 0
    for file in list(ROOT.glob("*.md")) + list(REF.glob("*.md")):
        content = file.read_text(encoding="utf-8")
        for href in re.findall(r"\[[^\]\n]+\]\(([^)\n]+)\)", content):
            if href.startswith("https://"):
                continue
            loc, _, anchor = href.partition("#")
            target = (file.parent / loc).resolve() if loc else file.resolve()
            require(ROOT in target.parents and target.is_file(), f"{file.name} broken link {href}")
            if anchor:
                section = target.read_text(encoding="utf-8")
                names = set()
                for heading in re.findall(r"^#+ (.+)$", section, re.M):
                    names.add(re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-"))
                require(anchor in names, f"{file.name} broken anchor {href}")
            count += 1
    return count


def check_case_facts(block):
    """Catch new literal quantities and locators in the worked editing decisions."""
    key = block.split()[0]
    source, right = block.split("**Decision**", 1)
    source = source.split("**Given facts**", 1)[1]
    draft = right.split("**Why it helps**", 1)[0]
    locator = r"\b(?:Table|Figure|Fig\.|Appendix|Section|Panel)\s+(?:\d+(?:\.\d+)*[A-Za-z]?|[A-Z])\b"
    anchors = lambda s: {x.casefold() for x in re.findall(locator, s)}
    require(anchors(draft) <= anchors(source), "unintroduced display or section in " + key)
    numeric = r"(?<![\w.])[+−-]?\d+(?:\.\d+)?%?"
    values = lambda s: set(re.findall(numeric, s.replace("−", "-")))
    allowed = values(source)
    if key == "C46":
        # This exercise explicitly asks for exact percentages from supplied counts.
        pairs = re.findall(r"(\d+) of (\d+)", source)
        require(len(pairs) == 2, "check counts in C46")
        derived = []
        for part, total in pairs:
            require(int(total) > 0 and int(part) <= int(total), "check denominator in C46")
            value, remainder = divmod(int(part) * 100, int(total))
            require(remainder == 0, "C46 expects exact integer percentages")
            derived.append(str(value) + "%")
        require(re.findall(r"\d+%", draft) == derived, "check percentage ordering in C46")
        allowed.update(derived)
    require(values(draft) <= allowed, "unintroduced numeric quantity in " + key)


def check_resources():
    terms = rows("terms", "T", 3, "id profile zh en when avoid example basis aliases")
    patterns = rows("patterns", "S", 2, "id profile zh en pattern why when basis aliases")
    tests = rows("review_cases", "R", 2, "id group prompt check fail basis")
    cases = read("references/cases.md")
    evidence = read("references/evidence.md")
    case_ids = re.findall(r"^### (C\d+) · ", cases, re.M)
    sources = re.findall(r"^### (L\d+)$", evidence, re.M)
    for ids, name, prefix in ((case_ids, "cases", "C"), (sources, "sources", "L")):
        require(ids == [f"{prefix}{i:02d}" for i in range(1, COUNT[name] + 1)],
                f"missing, duplicate or out-of-order {name}")
    for block in re.split(r"^### (?=C\d+ · )", cases, flags=re.M)[1:]:
        for key in ("Given facts", "Draft", "Decision", "Why it helps", "When to reconsider"):
            require(block.count("**" + key + "**") == 1, "incomplete case card")
        check_case_facts(block)
    links = re.findall(r"^### L\d+\n\n\[[^\n]+\]\((https://[^\n]+)\)", evidence, re.M)
    require(len(links) == len(set(links)) == len(sources), "check source URLs")
    allow = set(case_ids + sources)
    for item in terms + patterns + tests:
        require(set(item["basis"]).issubset(allow), "unknown evidence at " + item["id"])
    table = read("references/choices.md")
    tests_md = read("references/evaluation.md")
    for item in terms + patterns:
        require(item["profile"] in PROFILES, "unknown profile at " + item["id"])
        fields = ("when", "avoid", "example") if "example" in item else ("pattern", "why", "when")
        row = [item[k] for k in ("id", "zh", "en") + fields] + [" ".join(item["basis"])]
        section = table.split("\n## " + item["profile"] + "\n", 1)[-1].split("\n## ", 1)[0]
        require(section.count("| " + " | ".join(row) + " |") == 1, "table drift " + item["id"])
    for item in tests:
        row = [item[k] for k in ("id", "prompt", "check", "fail")]
        require(tests_md.count("| " + " | ".join(row) + " |") == 1, "test drift " + item["id"])
    known = allow | {row["id"] for row in terms + patterns + tests}
    for md in list(ROOT.glob("*.md")) + list(REF.glob("*.md")):
        ids = set(re.findall(r"\b[CLTSR]\d{2,3}\b", md.read_text(encoding="utf-8")))
        require(ids <= known, f"unknown cross-reference in {md.name}: {ids - known}")


def check_lookups():
    # Required leading senses and excluded senses, including ambiguity.
    trials = [
        ("CI", None, "term", {"T040", "T065"}, {"T041"}),
        ("ＣＩ", "methods", "term", {"T040"}, {"T065"}),
        ("ci", "statistics", "term", {"T065"}, {"T040"}),
        ("效果", None, "term", {"T013", "T014", "T015", "T041"}, set()),
        ("效果", "prediction", "term", {"T041"}, {"T014", "T015"}),
        ("验证", "prediction", "term", {"T049", "T050", "T051", "T052"}, {"T037"}),
        ("一致性", None, "term", {"T032", "T033", "T034"}, set()),
        ("percentage points", None, "term", {"T090"}, set()),
        ("p‑value", None, "term", {"T070"}, set()),
        ("r", None, "term", {"T073"}, {"T031"}),
        ("  T100  ", None, "term", {"T100"}, set()),
        ("比较", None, "pattern", {"S12", "S16"}, set()),
        ("C20", None, "all", {"S15", "T073"}, set()),
        ("external validation", None, "term", {"T051"}, set()),
        ("P 值", None, "term", {"T070"}, set()),
        ("校正后 Ｐ 值", None, "term", {"T071"}, {"T070"}),
        ("性能", None, "term", {"T041"}, set()),
        ("not significant", None, "term", {"T063"}, {"T061"}),
        ("可信区间", None, "term", {"T161", "T065"}, set()),
        ("a number of", None, "term", {"T170"}, set()),
        ("|r|", "statistics", "term", {"T073"}, set()),
        ("95% CI", None, "term", {"T065"}, {"T040"}),
        ("xyzzzz-nonexistent-443", None, "all", set(), set()),
        ("  ", None, "term", set(), set()),
    ]
    for query, profile, kind, wanted, excluded in trials:
        results = lookup(query, profile, kind)
        found = {r["id"] for r in results}
        require(wanted <= found and not (found & excluded), f"unexpected results for {query}: {found}")
        if not wanted:
            require(not found, f"unexpected hit for {query}")
        if profile:
            require(all(r["profile"] == profile for r in results), f"out-of-scope hit for {query}")
    return len(trials)


def check_numbers():
    # Each pair's expected *surface* change. The last pair is deliberately ambiguous.
    examples = [
        ("32%", "32 percentage points", True),
        ("20%", "20％", False),
        ("P < .05", "P < 0.05", False),
        ("P < 0.05", "P ≤ 0.05", True),
        ("P = .01 Q = .12", "P = .12 Q = .01", True),
        ("P=0.02", "P=0.020", True),
        ("r=−0.4", "r=-0.4", False),
        ("r=−0.4", "r=0.4", True),
        ("|r| > 0.3", "r > 0.3", True),
        ("10–14", "10-14", False),
        ("10–14", "1014", True),
        ("8 -0.3", "8 0.3", True),
        ("42 42", "42", True),
        ("1,234", "1234", False),
        ("2.1e−3", "2.1e-3", False),
        ("5 min", "5 days", True),
        ("4天", "4 days", False),
        ("mean 1.4 ± 0.2", "mean 1.4 ± 0.4", True),
        ("A 31 and B 42", "A 42 and B 31", False),
    ]
    for original, revision, expected in examples:
        diff = compare(original, revision)
        require(bool(diff["removed"] or diff["added"]) == expected, f"numeric probe {original}")
    diff = compare("n=12\nn=12", "n=12")
    require(diff["removed"] == [{"token": "n=12", "count": 1, "candidate_lines": [1, 2]}],
            "mismatch in repeated token count or location")
    return len(examples) + 1


def main():
    version = check_version()
    check_resources()
    print(json.dumps({
        "version": version,
        "resources": COUNT,
        "internal_links": check_links(),
        "retrieval_probes": check_lookups(),
        "numeric_probes": check_numbers(),
        "scope": "Offline integrity and tool checks only. Behavioral tasks require separate review."
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
