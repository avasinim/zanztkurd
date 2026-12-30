#!/usr/bin/env python3
"""Build a deterministic, test-only Markdown-to-HTML preview for Avasin Laki lessons.

This tool never writes to the repository, Supabase, or the live lesson platform.
The output is a review artifact, not a database import or activation package.
"""
from __future__ import annotations

import argparse
import hashlib
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "laki" / "course-content-manifest.json"
ALLOWED_TAGS = {
    "h1", "h2", "h3", "h4", "h5", "h6", "p", "ul", "ol", "li",
    "blockquote", "table", "thead", "tbody", "tr", "th", "td",
    "pre", "code", "strong", "em", "del", "a", "hr",
}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def inline(text: str) -> str:
    """Render a deliberately small, safe inline-Markdown subset."""
    escaped = html.escape(text, quote=False)
    code_tokens: list[str] = []

    def hold_code(match: re.Match[str]) -> str:
        code_tokens.append("<code>" + match.group(1) + "</code>")
        return f"@@CODE{len(code_tokens) - 1}@@"

    escaped = re.sub(r"`([^`\n]+)`", hold_code, escaped)
    escaped = re.sub(
        r"\[([^\]]+)\]\((https?://[^\s)]+)\)",
        lambda m: '<a href="' + html.escape(m.group(2), quote=True)
        + '" rel="noopener noreferrer">' + m.group(1) + "</a>",
        escaped,
    )
    escaped = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"~~(.+?)~~", r"<del>\1</del>", escaped)
    escaped = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", escaped)
    for index, token in enumerate(code_tokens):
        escaped = escaped.replace(f"@@CODE{index}@@", token)
    return escaped


def is_table_row(line: str) -> bool:
    return "|" in line and line.strip().startswith("|")


def split_table_row(line: str) -> list[str]:
    """Split a Markdown table row without breaking escaped or code-span pipes."""
    value = line.strip()
    cells: list[str] = []
    current: list[str] = []
    code_ticks = 0
    index = 0
    while index < len(value):
        char = value[index]
        if char == "\\" and index + 1 < len(value):
            following = value[index + 1]
            if following == "|":
                current.append("|")
                index += 2
                continue
            current.extend((char, following))
            index += 2
            continue
        if char == "`":
            run_end = index
            while run_end < len(value) and value[run_end] == "`":
                run_end += 1
            run_length = run_end - index
            if code_ticks == 0:
                code_ticks = run_length
            elif code_ticks == run_length:
                code_ticks = 0
            current.extend(value[index:run_end])
            index = run_end
            continue
        if char == "|" and code_ticks == 0:
            cells.append("".join(current).strip())
            current.clear()
        else:
            current.append(char)
        index += 1
    cells.append("".join(current).strip())
    if cells and cells[0] == "":
        cells.pop(0)
    if cells and cells[-1] == "":
        cells.pop()
    return cells


def render_markdown(source: str) -> str:
    """Render headings, paragraphs, lists, quotes, fenced code, rules and tables."""
    lines = source.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    output: list[str] = []
    paragraph: list[str] = []
    index = 0

    def flush_paragraph() -> None:
        if paragraph:
            output.append("<p>" + " ".join(inline(x.strip()) for x in paragraph) + "</p>")
            paragraph.clear()

    while index < len(lines):
        line = lines[index]
        stripped = line.strip()
        if not stripped:
            flush_paragraph()
            index += 1
            continue

        fence = re.match(r"^\s*```", line)
        if fence:
            flush_paragraph()
            language = stripped[3:].strip()
            code_lines: list[str] = []
            index += 1
            while index < len(lines) and not re.match(r"^\s*```\s*$", lines[index]):
                code_lines.append(lines[index])
                index += 1
            if index >= len(lines):
                raise ValueError("Unclosed fenced code block")
            output.append("<pre><code>" + html.escape("\n".join(code_lines)) + "</code></pre>")
            index += 1
            continue

        heading = re.match(r"^\s{0,3}(#{1,6})\s+(.+?)\s*#*\s*$", line)
        if heading:
            flush_paragraph()
            level = len(heading.group(1))
            output.append(f"<h{level}>" + inline(heading.group(2)) + f"</h{level}>")
            index += 1
            continue

        if re.match(r"^\s{0,3}([-*_])(?:\s*\1){2,}\s*$", line):
            flush_paragraph()
            output.append("<hr>")
            index += 1
            continue

        if (index + 1 < len(lines) and is_table_row(line)
                and re.match(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$", lines[index + 1])):
            flush_paragraph()
            headers = split_table_row(line)
            index += 2
            rows: list[list[str]] = []
            while index < len(lines) and is_table_row(lines[index]):
                rows.append(split_table_row(lines[index]))
                index += 1
            output.append("<table><thead><tr>" + "".join("<th>" + inline(cell) + "</th>" for cell in headers) + "</tr></thead>")
            output.append("<tbody>")
            for row in rows:
                output.append("<tr>" + "".join("<td>" + inline(cell) + "</td>" for cell in row) + "</tr>")
            output.append("</tbody></table>")
            continue

        if stripped.startswith(">"):
            flush_paragraph()
            quote_lines: list[str] = []
            while index < len(lines) and lines[index].strip().startswith(">"):
                quote_lines.append(re.sub(r"^\s*>\s?", "", lines[index]))
                index += 1
            output.append("<blockquote><p>" + " ".join(inline(x) for x in quote_lines) + "</p></blockquote>")
            continue

        list_match = re.match(r"^\s{0,3}([-+*]|\d+[.)])\s+(.+)$", line)
        if list_match:
            flush_paragraph()
            ordered = list_match.group(1)[0].isdigit()
            tag = "ol" if ordered else "ul"
            items: list[str] = []
            while index < len(lines):
                item = re.match(r"^\s{0,3}([-+*]|\d+[.)])\s+(.+)$", lines[index])
                if not item or item.group(1)[0].isdigit() != ordered:
                    break
                task = re.match(r"^\[([ xX])\]\s+(.+)$", item.group(2))
                if task:
                    marker = "☑ " if task.group(1).lower() == "x" else "☐ "
                    item_text = marker + task.group(2)
                else:
                    item_text = item.group(2)
                items.append("<li>" + inline(item_text) + "</li>")
                index += 1
            output.append(f"<{tag}>" + "".join(items) + f"</{tag}>")
            continue

        paragraph.append(line)
        index += 1

    flush_paragraph()
    return sanitize_html("\n".join(output))


class Sanitizer(HTMLParser):
    """Allow only renderer-owned tags and a minimal safe link attribute."""
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.stack: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag not in ALLOWED_TAGS:
            return
        if tag == "a":
            href = next((v for k, v in attrs if k == "href"), None)
            if href and re.match(r"^https?://", href, re.I):
                self.parts.append('<a href="' + html.escape(href, quote=True) + '" rel="noopener noreferrer">')
                self.stack.append(tag)
                return
            self.parts.append("<span>")
            self.stack.append("span")
            return
        self.parts.append("<" + tag + ">")
        if tag != "hr":
            self.stack.append(tag)

    def handle_endtag(self, tag: str) -> None:
        if tag == "hr":
            return
        if tag not in ALLOWED_TAGS and tag != "span":
            return
        if not self.stack:
            return
        # Close only the matching most-recent open tag to keep output well formed.
        if self.stack[-1] == tag:
            self.parts.append("</" + self.stack.pop() + ">")

    def handle_data(self, data: str) -> None:
        self.parts.append(html.escape(data))

    def handle_entityref(self, name: str) -> None:
        self.parts.append("&amp;" + name + ";")

    def handle_charref(self, name: str) -> None:
        self.parts.append("&#" + name + ";")


def sanitize_html(fragment: str) -> str:
    parser = Sanitizer()
    parser.feed(fragment)
    parser.close()
    while parser.stack:
        parser.parts.append("</" + parser.stack.pop() + ">")
    return "".join(parser.parts)


def validate_assessment(path: Path, source_name: str) -> tuple[dict, bytes]:
    raw = path.read_bytes()
    data = json.loads(raw.decode("utf-8"))
    if data.get("schemaVersion") != 1 or data.get("lessonFile") != source_name:
        raise ValueError(f"{path}: schemaVersion/lessonFile does not match {source_name}")
    if data.get("status") != "unscored_practice_only" or data.get("scoringEnabled") is not False:
        raise ValueError(f"{path}: practice bank must be explicitly unscored")
    questions = data.get("questions")
    if not isinstance(questions, list) or not questions:
        raise ValueError(f"{path}: expected a non-empty practice question list")
    forbidden = {"correctOption", "explanation", "answerKey", "correctAnswer", "gradingExplanation"}
    def has_forbidden(value: object) -> bool:
        if isinstance(value, dict):
            return any(key in forbidden or has_forbidden(item) for key, item in value.items())
        if isinstance(value, list):
            return any(has_forbidden(item) for item in value)
        return False
    seen_ids: set[str] = set()
    for question in questions:
        if not isinstance(question, dict):
            raise ValueError(f"{path}: every practice question must be an object")
        if has_forbidden(question):
            raise ValueError(f"{path}: practice bank contains retired answer-key or grading fields")
        qid = question.get("id")
        options = question.get("options")
        if not isinstance(qid, str) or qid in seen_ids:
            raise ValueError(f"{path}: question IDs must be unique strings")
        seen_ids.add(qid)
        if not isinstance(options, list) or len(options) < 2:
            raise ValueError(f"{path}: each question needs at least two options")
        option_ids = [option.get("id") for option in options if isinstance(option, dict)]
        if len(option_ids) != len(options) or len(option_ids) != len(set(option_ids)):
            raise ValueError(f"{path}: invalid or duplicate option IDs")
        if not all(isinstance(option.get("text"), str) for option in options):
            raise ValueError(f"{path}: option text must be strings")
        if not isinstance(question.get("prompt"), str) or not question["prompt"].strip():
            raise ValueError(f"{path}: prompt must be a non-empty string")
    return data, raw

def build(output_dir: Path) -> dict:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if manifest.get("schemaVersion") != 1 or manifest.get("status") != "content_inventory_only_not_runtime_activation":
        raise ValueError("Unexpected content manifest state; refusing to build")
    output_dir.mkdir(parents=True, exist_ok=True)
    records: list[dict] = []
    counts: dict[str, int] = {}
    for course in manifest.get("courses", []):
        course_key = course["courseKey"]
        expected = course["numberedLessonCount"]
        lessons = course["lessons"]
        if len(lessons) != expected:
            raise ValueError(f"{course_key}: manifest lesson count mismatch")
        numbers = [lesson["number"] for lesson in lessons]
        if numbers != list(range(1, expected + 1)):
            raise ValueError(f"{course_key}: lesson numbering is not continuous")
        counts[course_key] = len(lessons)
        for lesson in lessons:
            if lesson.get("runtimeCourseId") is not None or lesson.get("runtimeLessonKey") is not None:
                raise ValueError(f"{course_key} lesson {lesson['number']}: runtime identifiers must remain unset")
            source_path = (ROOT / lesson["sourceFile"]).resolve()
            assessment_path = (ROOT / lesson["assessmentFile"]).resolve()
            if ROOT not in source_path.parents or ROOT not in assessment_path.parents:
                raise ValueError("Manifest path escaped repository root")
            source_raw = source_path.read_bytes()
            source = source_raw.decode("utf-8")
            assessment, assessment_raw = validate_assessment(assessment_path, source_path.name)
            content_html = render_markdown(source)
            if not content_html.strip():
                raise ValueError(f"{source_path}: rendered HTML is empty")
            key = f"{course_key}-lesson-{lesson['number']:02d}.html"
            record = {
                "candidateCourseId": course_key,
                "candidateLessonKey": key,
                "content_html": content_html,
                "provenance": {
                    "sourceFile": lesson["sourceFile"],
                    "sourceSha256": sha256(source_raw),
                    "practiceFile": lesson["assessmentFile"],
                    "practiceSha256": sha256(assessment_raw),
                    "practiceSchemaVersion": assessment["schemaVersion"],
                    "practiceQuestionCount": len(assessment["questions"]),
                    "practiceIncludedInContentHtml": False,
                    "renderer": "scripts/build_laki_runtime_preview.py",
                    "rendererVersion": 1,
                    "sourceFormat": "Markdown",
                    "outputFormat": "sanitized HTML",
                    "runtimeActivation": False,
                },
            }
            records.append(record)
    if counts != {"laki-course-1": 9, "laki-course-2": 40} or len(records) != 49:
        raise ValueError(f"Unexpected pathway inventory: {counts}")
    payload = {
        "schemaVersion": 1,
        "status": "test_only_preview_unscored_practice_not_database_import",
        "warning": "Candidate identifiers are not registered course IDs. Do not upload or deploy this file.",
        "counts": counts,
        "lessons": records,
    }
    output_path = output_dir / "candidate_lesson_content.preview.json"
    output_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    summary = {
        "status": payload["status"],
        "courseCounts": counts,
        "lessonCount": len(records),
        "practiceBankCount": len(records),
        "practiceQuestionCount": sum(item["provenance"]["practiceQuestionCount"] for item in records),
        "output": str(output_path),
        "htmlBytes": sum(len(item["content_html"].encode("utf-8")) for item in records),
    }
    (output_dir / "preview-summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", required=True, type=Path, help="External temporary directory for preview artifacts")
    args = parser.parse_args()
    output_dir = args.output_dir.resolve()
    if output_dir == ROOT or ROOT in output_dir.parents:
        parser.error("--output-dir must be outside the repository to prevent accidental publication")
    try:
        summary = build(output_dir)
    except (OSError, UnicodeError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
