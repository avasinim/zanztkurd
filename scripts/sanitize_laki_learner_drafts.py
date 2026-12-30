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
    r"کلیلی[\s‌]*(?:وەڵام|کۆکراوەی[\s‌]*تاقیکردنەوە|هەڵسەنگاندن|پێوەری[\s‌]*کار)|کلیلەوەڵام|"
    r"وەڵامی[\s‌]*(?:[A-D]|[١-٤])(?=[\s‌،.:)]|$)|وەڵامی[\s‌]*(?:ڕاست|چاوەڕوانکراو|نموونەیی|نموونە|ڕاهێنان|ڕێنمایی|شیکاری|تاقیکردنەوە)|"
    r"وەڵامەکان|"
    r"answer[\s_-]*(?:key|section)|correct[\s_-]*answers?|model[\s_-]*answers?"
)
QUIZ_KEY_SEQUENCE = r"(?:[٠-٩0-9]+\s*[-.)]\s*(?:[A-Ea-e]|ڕاست|هەڵە)\s*(?:[،,;؛]\s*)?){2,}"
QUIZ_KEY_LINE = re.compile(
    r"^\s*(?:(?:\*{1,3}|_{1,3})\s*)?(?:تاقیکردنەوە|quiz(?:\s+answers?)?|assessment(?:\s+answers?)?)"
    r"\s*(?:(?:\*{1,3}|_{1,3})\s*)?[:：]\s*" + QUIZ_KEY_SEQUENCE,
    re.I,
)
QUESTION_KEY_LINE = re.compile(r"(?i)\bq[1-9]\s*[:=]\s*[A-E]\b")
ASSESSMENT_KEY_VALUE_MARKERS = re.compile(
    r"(?i)\bq[1-9]\s*[:=]\s*[A-E]\b" +
    r"|" + QUIZ_KEY_SEQUENCE +
    r"|وەڵامی\s*(?:ڕاست|هەڵە|ڕێنمایی|[A-E])\s*[:：]" +
    r"|وەڵامی\s*ڕاست\s*(?:هەر\s*)?[A-E]\b" +
    r"|وەڵامی\s*[A-E]\s*(?:بوو|[:：،.(]|$)" +
    r"|وەڵامی\s*هەڵە\s*دروستە" +
    r"|(?:answer[\s_-]*key|correct[\s_-]*answer|right[\s_-]*answer|key)\s*(?:is\s*)?[:：=]?\s*[A-E]\b" +
    r"|کلیل(?:ی\s*وەڵام|ەوەڵام)?\s*[:：=]?\s*[A-E]\b" +
    r"|^\s*[0-9٠-٩]+[.)]\s*.+[—–-]\s*(?:ڕاست|هەڵە|true|false)\s*[.]?$",
    re.I | re.M,
)
HEADING_KEY = re.compile(
    r"^\s*(?:(?:\d+|[٠-٩]+)(?:[.)](?:\d+|[٠-٩]+))*[.)]?\s*)?(?:" + KEY_TERMS + r"|وەڵام\s*[:：]?)", re.I
)
LINE_KEY = re.compile(
    r"^\s*(?:(?:[-*+]|\d+[.)])\s*)?(?:\*{1,3}|_{1,3})?\s*(?:" + KEY_TERMS + r"|وەڵام|پاسخ|الإجابة(?:\s+الصحيحة)?|answer)\s*[:：]?|correctOption|grading[\s_-]*explanation",
    re.I,
)
BOLD_KEY_HEADING = re.compile(
    r"^\s*(?:[-*+]\s*)?\*\*(?:کلیلی[\s‌]*[^*]*|کلیلەوەڵام|وەڵامەکان|وەڵامی[\s‌]*ڕێنمایی[^*]*|answer[\s_-]*(?:key|section)[^*]*)\*\*\s*$", re.I
)
BOLD_SECTION_BOUNDARY = re.compile(r"^\s*(?:[-*+]\s*)?\*\*[^*]{2,}\*\*(?:\s+.*)?\s*$")
CLOSING_ATTRIBUTION = re.compile(r"^\s*گردەکۆ و کۆکردنەوە.*سابیر ژاکاو\s*$")
KEY_REFERENCE = re.compile(
    r"کلیلی|کلیلەوەڵام|وەڵامی\s*(?:ڕاست|ڕێنمایی)|answer[\s_-]*(?:key|section)|correctOption|grading[\s_-]*explanation",
    re.I,
)
PLAIN_KEY_HEADING = re.compile(
    r"^\s*(?:کلیلی[\s‌]*[^*]*|کلیلەوەڵام|answer[\s_-]*(?:key|section))\s*[:：]?\s*$", re.I
)
SOURCE_KEY_MARKERS = re.compile(
    r"(?:" + KEY_TERMS + r")|(?:\*{1,3}|_{1,3})?\s*(?:وەڵام|پاسخ|الإجابة(?:\s+الصحيحة)?|answer)\s*[:：](?:\*{1,3}|_{1,3})?|correctOption|correct[\s_-]*answer|answer[\s_-]*key|"
    r"grading[\s_-]*explanation",
    re.I,
)
PUBLIC_KEY_MARKERS = re.compile(
    r"^\s*(?:(?:[-*+]|\d+[.)])\s*)?(?:\*{1,3}|_{1,3})?\s*(?:" + KEY_TERMS + r"|وەڵام|پاسخ|الإجابة(?:\s+الصحيحة)?|answer)\s*[:：]?|correctOption|correct[\s_-]*answer|answer[\s_-]*key|grading[\s_-]*explanation" +
    r"|" + QUIZ_KEY_SEQUENCE +
    r"|\bq[1-9]\s*[:=]\s*[A-E]\b" +
    r"|وەڵامی\s*(?:ڕاست|هەڵە|ڕێنمایی|[A-E])\s*[:：]" +
    r"|وەڵامی\s*ڕاست\s*(?:هەر\s*)?[A-E]\b" +
    r"|وەڵامی\s*[A-E]\s*(?:بوو|[:：،.(]|$)|وەڵامی\s*هەڵە\s*دروستە" +
    r"|(?:answer[\s_-]*key|correct[\s_-]*answer|right[\s_-]*answer|key)\s*(?:is\s*)?[:：=]?\s*[A-E]\b" +
    r"|کلیل(?:ی\s*وەڵام|ەوەڵام)?\s*[:：=]?\s*[A-E]\b" +
    r"|^\s*[0-9٠-٩]+[.)]\s*.+[—–-]\s*(?:ڕاست|هەڵە|true|false)\s*[.]?$",
    re.I | re.M,
)


def _table_cells(line: str) -> list[str]:
    value = line.strip()
    if value.startswith("|"):
        value = value[1:]
    if value.endswith("|"):
        value = value[:-1]
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", value)]


def _answer_table_span(lines: list[str], start: int) -> tuple[int, bool] | None:
    """Return the end and whether an answer-column table contains filled answers."""
    if start + 1 >= len(lines) or not lines[start].lstrip().startswith("|"):
        return None
    headers = _table_cells(lines[start])
    answer_columns = [i for i, cell in enumerate(headers) if re.search(r"وەڵام|answer", cell, re.I)]
    if not answer_columns:
        return None
    separators = _table_cells(lines[start + 1])
    if len(separators) != len(headers) or not all(re.fullmatch(r":?-{3,}:?", cell) for cell in separators):
        return None
    answer_column = answer_columns[0]
    end = start + 2
    has_filled_answer = False
    while end < len(lines) and lines[end].lstrip().startswith("|"):
        cells = _table_cells(lines[end])
        if answer_column < len(cells) and cells[answer_column].strip():
            has_filled_answer = True
        end += 1
    return end, has_filled_answer


def sanitize_with_audit(text: str) -> tuple[str, list[dict[str, int | str]]]:
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    output: list[str] = []
    removed: list[dict[str, int | str]] = []
    dropping_level: int | None = None
    bold_drop = False
    index = 0

    def mark_removed(line_index: int, reason: str) -> None:
        removed.append({"line": line_index + 1, "reason": reason})

    while index < len(lines):
        line = lines[index]
        table_span = _answer_table_span(lines, index)
        if table_span and table_span[1]:
            for line_index in range(index, table_span[0]):
                mark_removed(line_index, "answer_table")
            index = table_span[0]
            continue

        heading = re.match(r"^(#{1,6})\s+(.+?)\s*#*\s*$", line)
        if dropping_level is not None:
            if CLOSING_ATTRIBUTION.match(line):
                # Preserve the required closing credit even when it follows a key block.
                output.append(line)
                dropping_level = None
                index += 1
                continue
            if heading and len(heading.group(1)) <= dropping_level:
                dropping_level = None
            elif (BOLD_SECTION_BOUNDARY.match(line)
                  and not BOLD_KEY_HEADING.match(line)
                  and not LINE_KEY.search(line)
                  and not KEY_REFERENCE.search(line)):
                # Preserve a new bold task/rubric/teacher section inside a key heading block.
                dropping_level = None
            else:
                mark_removed(index, "inside_heading_block")
                index += 1
                continue
        if bold_drop:
            if heading:
                bold_drop = False
            elif BOLD_SECTION_BOUNDARY.match(line) and not BOLD_KEY_HEADING.match(line):
                # A new standalone bold heading (e.g. task, rubric, teacher note)
                # ends the answer block; keep that learner-facing section.
                bold_drop = False
            else:
                mark_removed(index, "inside_bold_answer_block")
                index += 1
                continue

        if heading and HEADING_KEY.search(heading.group(2)):
            mark_removed(index, "answer_heading")
            dropping_level = len(heading.group(1))
            index += 1
            continue

        if BOLD_KEY_HEADING.match(line) or PLAIN_KEY_HEADING.match(line):
            mark_removed(index, "explicit_key_heading")
            bold_drop = True
            index += 1
            continue

        # Remove only a line explicitly labelled as an answer/key/explanation.
        if LINE_KEY.search(line) or QUIZ_KEY_LINE.search(line) or QUESTION_KEY_LINE.search(line) or ASSESSMENT_KEY_VALUE_MARKERS.search(line):
            mark_removed(index, "answer_line")
            index += 1
            continue

        output.append(line)
        index += 1

    cleaned = "\n".join(output).strip() + "\n"
    return cleaned, removed


def sanitize(text: str) -> str:
    """Return a learner-safe copy; use sanitize_with_audit for deletion provenance."""
    return sanitize_with_audit(text)[0]


def build(source: Path, destination: Path, expected_count: int) -> dict:
    files = sorted(source.glob("*.md"))
    if len(files) != expected_count:
        raise ValueError(f"expected {expected_count} source drafts, found {len(files)}")
    destination.mkdir(parents=True, exist_ok=True)

    source_exposed = 0
    leftovers: list[str] = []
    empty: list[str] = []
    file_audit: list[dict] = []
    total_removed = 0
    total_removed_by_reason: dict[str, int] = {}
    for path in files:
        original = path.read_text(encoding="utf-8")
        if SOURCE_KEY_MARKERS.search(original):
            source_exposed += 1
        cleaned, removed = sanitize_with_audit(original)
        if not cleaned.strip():
            empty.append(path.name)
        if PUBLIC_KEY_MARKERS.search(cleaned):
            hits = [
                f"{path.name}:{number}:{line.strip()}"
                for number, line in enumerate(cleaned.splitlines(), 1)
                if PUBLIC_KEY_MARKERS.search(line)
            ]
            leftovers.extend(hits[:5])

        reason_counts: dict[str, int] = {}
        ranges: list[dict[str, int | str]] = []
        for item in removed:
            reason = str(item["reason"])
            line_number = int(item["line"])
            reason_counts[reason] = reason_counts.get(reason, 0) + 1
            if ranges and ranges[-1]["reason"] == reason and int(ranges[-1]["end"]) + 1 == line_number:
                ranges[-1]["end"] = line_number
            else:
                ranges.append({"start": line_number, "end": line_number, "reason": reason})
        file_audit.append({
            "file": path.name,
            "sourceLineCount": len(original.splitlines()),
            "sanitizedLineCount": len(cleaned.splitlines()),
            "removedLineCount": len(removed),
            "removedReasonCounts": reason_counts,
            "removedLineRanges": ranges,
        })
        total_removed += len(removed)
        for reason, count in reason_counts.items():
            total_removed_by_reason[reason] = total_removed_by_reason.get(reason, 0) + count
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
        "totalRemovedLineCount": total_removed,
        "removedLineReasonTotals": total_removed_by_reason,
        "perFileDiffAudit": file_audit,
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
