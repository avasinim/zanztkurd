#!/usr/bin/env python3
"""Create local learner-only Markdown copies for the curated Pages artifact.

This is a publication filter, not a way to make the public Git source/history
confidential. It removes explicitly labelled answer-key sections and lines,
then fails closed if any configured key marker remains.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys

KEY_TERMS = (
    r"کلیلی[\s‌]*وەڵام|کلیلەوەڵام|"
    r"وەڵامی[\s‌]*(?:ڕاست|چاوەڕوانکراو|نموونەیی|نموونە|ڕاهێنان|شیکاری|تاقیکردنەوە)|"
    r"وەڵامەکان|"
    r"answer[\s_-]*(?:key|section)|correct[\s_-]*answers?|model[\s_-]*answers?"
)
HEADING_KEY = re.compile(KEY_TERMS + r"|^\s*وەڵام\s*[:：]?\s*$", re.I)
LINE_KEY = re.compile(
    r"(?:" + KEY_TERMS + r")|(?:\*{1,3}|_{1,3})?\s*(?:وەڵام|پاسخ|الإجابة(?:\s+الصحيحة)?|answer)\s*[:：](?:\*{1,3}|_{1,3})?|correctOption|grading[\s_-]*explanation",
    re.I,
)
BOLD_KEY_HEADING = re.compile(
    r"^\s*\*\*(?:" + KEY_TERMS + r"|وەڵام)\s*[:：]?\*\*\s*$", re.I
)
ANSWER_TABLE_HEADER = re.compile(r"^\s*\|.*(?:وەڵام|answer).*\|\s*$", re.I)
SOURCE_KEY_MARKERS = re.compile(
    r"(?:" + KEY_TERMS + r")|(?:\*{1,3}|_{1,3})?\s*(?:وەڵام|پاسخ|الإجابة(?:\s+الصحيحة)?|answer)\s*[:：](?:\*{1,3}|_{1,3})?|correctOption|correct[\s_-]*answer|answer[\s_-]*key|"
    r"grading[\s_-]*explanation",
    re.I,
)


def sanitize(text: str) -> str:
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    output: list[str] = []
    dropping_level: int | None = None
    bold_drop = False
    dropping_answer_table = False
    current_heading_level = 0

    for line in lines:
        if dropping_answer_table:
            if line.strip().startswith('|'):
                continue
            dropping_answer_table = False
        if ANSWER_TABLE_HEADER.match(line):
            dropping_answer_table = True
            continue
        heading = re.match(r"^(#{1,6})\s+(.+?)\s*#*\s*$", line)
        if dropping_level is not None:
            if heading and len(heading.group(1)) <= dropping_level:
                dropping_level = None
            else:
                continue
        if bold_drop:
            if heading:
                bold_drop = False
            else:
                continue

        if heading:
            current_heading_level = len(heading.group(1))
            if HEADING_KEY.search(heading.group(2)):
                dropping_level = current_heading_level
                continue

        if BOLD_KEY_HEADING.match(line):
            bold_drop = True
            continue

        # Remove any line explicitly labelled as an answer/key/explanation.
        # This deliberately prefers omission over accidentally publishing a key.
        if LINE_KEY.search(line):
            continue

        output.append(line)

    cleaned = "\n".join(output).strip() + "\n"
    return cleaned


def build(source: Path, destination: Path, expected_count: int) -> dict:
    files = sorted(source.glob("*.md"))
    if len(files) != expected_count:
        raise ValueError(f"expected {expected_count} source drafts, found {len(files)}")
    destination.mkdir(parents=True, exist_ok=True)

    source_exposed = 0
    leftovers: list[str] = []
    empty: list[str] = []
    for path in files:
        original = path.read_text(encoding="utf-8")
        if SOURCE_KEY_MARKERS.search(original):
            source_exposed += 1
        cleaned = sanitize(original)
        if not cleaned.strip():
            empty.append(path.name)
        if SOURCE_KEY_MARKERS.search(cleaned):
            hits = [
                f"{path.name}:{number}:{line.strip()}"
                for number, line in enumerate(cleaned.splitlines(), 1)
                if SOURCE_KEY_MARKERS.search(line)
            ]
            leftovers.extend(hits[:5])
        (destination / path.name).write_text(cleaned, encoding="utf-8")

    output_files = sorted(destination.glob("*.md"))
    if len(output_files) != expected_count:
        raise ValueError(f"expected {expected_count} sanitized drafts, found {len(output_files)}")
    if empty or leftovers:
        raise ValueError(
            f"sanitization failed; empty={empty[:5]}; remaining key markers={leftovers[:10]}"
        )
    return {
        "status": "sanitized_learner_copy_only_not_source_remediation",
        "sourceDraftCount": len(files),
        "sanitizedDraftCount": len(output_files),
        "sourceFilesWithKeyMarkers": source_exposed,
        "remainingKeyMarkerCount": 0,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path("laki/learner-drafts"))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--expected-count", type=int, default=66)
    args = parser.parse_args()
    try:
        import json
        report = build(args.source, args.output, args.expected_count)
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
