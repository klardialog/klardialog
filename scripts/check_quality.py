#!/usr/bin/env python3
"""Static KlarDialog checks; no network, no model calls, no personal data."""
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
errors = []


def check(condition, message):
    print(("OK   " if condition else "FAIL ") + message)
    if not condition:
        errors.append(message)


def load(path):
    return (ROOT / path).read_text(encoding="utf-8")


def rows(text, prefix):
    return re.findall(r"^\|\s*(" + prefix + r"\d+)\s*\|.*$", text, re.M)


def dois(text):
    return {value.rstrip(".);:").lower() for value in
            re.findall(r"10\.\d{4,9}/[-._;()/:A-Z0-9]+", text, re.I)}


def sequence(values, prefix):
    return bool(values) and values == [f"{prefix}{i:02d}"
                                      for i in range(1, len(values) + 1)]


def main():
    skill = load("SKILL.md")
    short = load("KURZFASSUNG_GPT.md")
    readme = load("README.md")
    science = load("references/WISSENSCHAFT.md")
    tests = load("references/TESTFAELLE.md")
    expert = load("references/FACHPRUEFPAKET.md")
    check(bool(skill.strip()) and
          (ROOT / "SKILL.md").read_bytes() ==
          (ROOT / "KlarDialog-Start.txt").read_bytes(),
          "Starter is byte-identical to nonempty SKILL.md")
    check(0 < len(short) < 8000, f"GPT short version: {len(short)} characters (< 8000)")
    sources = rows(science, "Q")
    cases = rows(tests, "T")
    check(sequence(sources, "Q"), f"Consecutive unique source IDs: {len(sources)}")
    check(sequence(cases, "T"), f"Consecutive unique test IDs: {len(cases)}")
    selected = ("T03", "T07", "T08", "T11", "T15", "T17", "T21", "T27",
                "T31", "T32", "T33", "T34", "T35", "T36", "T38")
    check(all(re.search(rf"\\b{case}\\b", expert) for case in selected),
          "Expert review packet references all 15 selected synthetic cases")
    source_rows = "\n".join(line for line in science.splitlines()
                            if re.match(r"^\|\s*Q\d+\s*\|", line))
    full_dois, short_dois, registered = dois(skill), dois(short), dois(source_rows)
    check(bool(registered) and full_dois == short_dois == registered,
          "DOI sets agree across skill, compact instructions and registered source rows")
    check(len(registered) == len(sources),
          "Each registered source has a distinct DOI (aggregate check)")
    check(bool(re.search(rf"\b{len(sources)} registrierte wissenschaftliche Quellen\b", readme)),
          "README source count matches register")
    check(bool(re.search(rf"\b{len(cases)} fiktive Testfälle\b", readme)),
          "README test count matches catalog")
    versions = [re.search(r"\b(?:KlarDialog|Version)\s+(\d+\.\d+\.\d+)", t)
                for t in (skill, short, readme)]
    check(all(versions) and len({m.group(1) for m in versions if m}) == 1,
          "Skill, compact instructions and README version agree")
    for path in ("README.md", "ANLEITUNG.md", "PFLEGE.md",
                 "references/WISSENSCHAFT.md", "references/TESTFAELLE.md",\n                 "references/FACHPRUEFPAKET.md"):
        for target in re.findall(r"\[[^\]\n]*\]\(([^)\s]+)\)", load(path)):
            url = urlsplit(target)
            if url.scheme or url.netloc or not url.path:
                continue
            resolved = (ROOT / path).parent / unquote(url.path)
            check(resolved.exists(), f"Local link: {path} -> {target}")
    print(f"\n{len(errors)} static check(s) failed. No model or scientific validation performed.")
    return int(bool(errors))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, UnicodeError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
