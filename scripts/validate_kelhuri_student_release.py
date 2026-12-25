#!/usr/bin/env python3
"""Check student release artifacts; never infer language approval from file presence."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
GATE = ROOT / "courses/kelhuri-grammar/STUDENT_RELEASE_GATE.md"
PAGES = ["kelhuri-grammar.html"] + [
    f"kelhuri-grammar-lesson-{number:02d}.html" for number in range(1, 20)
]

def main():
    errors = []
    for name in PAGES:
        path = ROOT / name
        if not path.is_file():
            errors.append(f"Missing student page: {name}")
        elif not path.read_text(encoding="utf-8").strip():
            errors.append(f"Empty student page: {name}")
    if not GATE.is_file():
        errors.append("Missing student release gate")
    else:
        gate = GATE.read_text(encoding="utf-8")
        if "BLOCKED" in gate or "پەسەند نەکراوە" in gate:
            errors.append("Language or release approval remains blocked in STUDENT_RELEASE_GATE.md")
        if re.search(r"^\\s*[-*] \\[ \\]", gate, re.MULTILINE):
            errors.append("Unchecked student release requirements remain")
    if errors:
        print("\n".join(f"ERROR: {item}" for item in errors))
        return 1
    print("OK: student pages exist and the release gate has no explicit blocker.")
    print("This check does not independently verify language authenticity or deployment.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
