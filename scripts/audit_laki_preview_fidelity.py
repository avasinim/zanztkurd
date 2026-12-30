#!/usr/bin/env python3
"""Compare Markdown source structure with isolated Laki HTML preview output.

This is a structural fidelity check only; it does not judge linguistic accuracy.
"""
from __future__ import annotations

import argparse
from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_laki_runtime_preview import MANIFEST, is_table_row, split_table_row  # noqa: E402
from sanitize_laki_learner_drafts import sanitize  # noqa: E402

HEADING = re.compile(r"^\s{0,3}(#{1,6})\s+(.+?)\s*#*\s*$")
LIST_ITEM = re.compile(r"^\s{0,3}([-+*]|\d+[.)])\s+(.+)$")
TABLE_SEPARATOR = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$")
FENCE = re.compile(r"^\s*```")


def source_metrics(source: str) -> dict:
    lines = source.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    counts = Counter()
    index = 0
    while index < len(lines):
        line = lines[index]
        if not line.strip():
            index += 1
            continue
        heading = HEADING.match(line)
        if heading:
            counts[f"h{len(heading.group(1))}"] += 1
            index += 1
            continue
        if FENCE.match(line):
            counts["pre"] += 1
            index += 1
            while index < len(lines) and not re.match(r"^\s*```\s*$", lines[index]):
                index += 1
            index += 1
            continue
        if (index + 1 < len(lines) and is_table_row(line)
                and TABLE_SEPARATOR.match(lines[index + 1])):
            counts["table"] += 1
            header = split_table_row(line)
            counts["th"] += len(header)
            index += 2
            while index < len(lines) and is_table_row(lines[index]):
                counts["td"] += len(split_table_row(lines[index]))
                index += 1
            continue
        if re.match(r"^\s{0,3}([-*_])(?:\s*\1){2,}\s*$", line):
            counts["hr"] += 1
            index += 1
            continue
        if line.strip().startswith(">"):
            counts["blockquote"] += 1
            while index < len(lines) and lines[index].strip().startswith(">"):
                index += 1
            continue
        item = LIST_ITEM.match(line)
        if item:
            ordered = item.group(1)[0].isdigit()
            tag = "ol" if ordered else "ul"
            counts[tag] += 1
            while index < len(lines):
                current = LIST_ITEM.match(lines[index])
                if not current or current.group(1)[0].isdigit() != ordered:
                    break
                counts["li"] += 1
                index += 1
            continue
        index += 1
    return dict(counts)


class HtmlMetrics(HTMLParser):
    VOID = {"hr"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.counts = Counter()
        self.stack: list[str] = []
        self.errors: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.counts[tag] += 1
        if tag not in self.VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.counts[tag] += 1

    def handle_endtag(self, tag: str) -> None:
        if tag in self.VOID:
            self.errors.append(f"void tag has closing tag: {tag}")
        elif not self.stack or self.stack[-1] != tag:
            self.errors.append(f"unexpected closing tag: {tag}; stack={self.stack[-4:]}")
        else:
            self.stack.pop()


def html_metrics(fragment: str) -> tuple[dict, list[str]]:
    parser = HtmlMetrics()
    parser.feed(fragment)
    parser.close()
    if parser.stack:
        parser.errors.append(f"unclosed tags: {parser.stack[-8:]}")
    return dict(parser.counts), parser.errors


def source_inline_metrics(source: str) -> dict:
    """Count the inline Markdown constructs supported by the preview renderer."""
    counts = Counter()
    in_fence = False
    table_mode = False
    for raw_line in source.replace("\r\n", "\n").replace("\r", "\n").split("\n"):
        line = raw_line
        if FENCE.match(line):
            if not in_fence:
                counts["code"] += 1
            in_fence = not in_fence
            table_mode = False
            continue
        if in_fence or not line.strip():
            continue
        if line.strip().startswith("|") and TABLE_SEPARATOR.match(line):
            table_mode = True
            continue
        if table_mode and is_table_row(line):
            fragments = split_table_row(line)
        else:
            table_mode = False
            heading = HEADING.match(line)
            if heading:
                line = heading.group(2)
            elif line.strip().startswith(">"):
                line = re.sub(r"^\s*>\s?", "", line)
            else:
                item = LIST_ITEM.match(line)
                if item:
                    line = item.group(2)
                elif re.match(r"^\s{0,3}([-*_])(?:\s*\1){2,}\s*$", line):
                    continue
            fragments = [line]
        for fragment in fragments:
            code_pattern = r"(?<!\x60)\x60[^\x60\n]+\x60(?!\x60)"
            code_spans = re.findall(code_pattern, fragment)
            counts["code"] += len(code_spans)
            visible = re.sub(code_pattern, "", fragment)
            link_pattern = r"\[[^\]]+\]\(https?://[^\s)]+\)"
            links = re.findall(link_pattern, visible)
            counts["a"] += len(links)
            visible = re.sub(r"\[([^\]]+)\]\(https?://[^\s)]+\)", r"\1", visible)
            for tag, pattern in (
                ("strong", r"\*\*(.+?)\*\*"),
                ("del", r"~~(.+?)~~"),
                ("em", r"(?<!\*)\*([^*\n]+)\*(?!\*)"),
            ):
                matches = re.findall(pattern, visible)
                counts[tag] += len(matches)
                visible = re.sub(pattern, r"\1", visible)
    return dict(counts)


def compare_metrics(source: dict, rendered: dict) -> list[str]:
    keys = [*(f"h{i}" for i in range(1, 7)), "table", "th", "td",
            "ul", "ol", "li", "blockquote", "pre", "hr", "strong", "em", "del", "a", "code"]
    return [f"{key}: source={source.get(key, 0)} html={rendered.get(key, 0)}"
            for key in keys if source.get(key, 0) != rendered.get(key, 0)]


def audit(preview_path: Path) -> dict:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    preview = json.loads(preview_path.read_text(encoding="utf-8"))
    if preview.get("status") != "test_only_preview_not_database_import":
        raise ValueError("Refusing to audit a preview without test-only status")
    records = {(item["candidateCourseId"], item["candidateLessonKey"]): item
               for item in preview.get("lessons", [])}
    results = []
    aggregate = Counter()
    for course in manifest["courses"]:
        course_key = course["courseKey"]
        for lesson in course["lessons"]:
            key = f"{course_key}-lesson-{lesson['number']:02d}.html"
            record = records.get((course_key, key))
            if record is None:
                results.append({"lesson": key, "status": "fail", "errors": ["missing preview record"]})
                continue
            source_path = ROOT / lesson["sourceFile"]
            source = sanitize(source_path.read_text(encoding="utf-8"))
            expected = source_metrics(source)
            expected.update(source_inline_metrics(source))
            actual, html_errors = html_metrics(record["content_html"])
            differences = compare_metrics(expected, actual)
            errors = html_errors + differences
            results.append({
                "lesson": key,
                "status": "pass" if not errors else "fail",
                "source": expected,
                "html": {k: actual.get(k, 0) for k in expected.keys() | actual.keys()},
                "errors": errors,
            })
            for metric, value in expected.items():
                aggregate[f"source_{metric}"] += value
            for metric, value in actual.items():
                aggregate[f"html_{metric}"] += value
    failed = sum(item["status"] != "pass" for item in results)
    return {
        "schemaVersion": 1,
        "status": "pass" if failed == 0 and len(results) == 49 else "fail",
        "scope": "structural_sanitized_learner_source_to_html_comparison_not_linguistic_review",
        "lessonCount": len(results),
        "passedLessons": len(results) - failed,
        "failedLessons": failed,
        "aggregate": dict(sorted(aggregate.items())),
        "lessons": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    try:
        report = audit(args.preview)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    except (OSError, UnicodeError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(json.dumps({k: report[k] for k in ("status", "lessonCount", "passedLessons", "failedLessons", "aggregate")}, ensure_ascii=False, indent=2))
    return 0 if report["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
