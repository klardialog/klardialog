#!/usr/bin/env python3
"""Check or synchronize the public KlarDialog text copies."""
import argparse
from pathlib import Path

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
mode = parser.add_mutually_exclusive_group(required=True)
mode.add_argument("--check", action="store_true")
mode.add_argument("--write", action="store_true")
args = parser.parse_args()
source = (root / "SKILL.md").read_bytes()
targets = [root / "KlarDialog-Start.txt", root / "docs" / "KlarDialog-Start.txt"]
if not source.strip():
    raise SystemExit("SKILL.md is empty")
if args.write:
    for target in targets:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(source)
mismatches = [str(p.relative_to(root)) for p in targets if not p.is_file() or p.read_bytes() != source]
if mismatches:
    raise SystemExit("Outdated or missing: " + ", ".join(mismatches))
print("Both starter files match SKILL.md exactly.")
