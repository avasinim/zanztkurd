#!/usr/bin/env python3
"""Static regression checks for the Laki course catalog and reader boundaries."""
from html.parser import HTMLParser
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[2]

class CourseLinks(HTMLParser):
    def __init__(self, course):
        super().__init__()
        self.course = str(course)
        self.stack = []
        self.sections = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("ol", "ul"):
            self.stack.append(tag)
            self.current = []
            self.sections.append(self.current)
        elif tag == "a" and self.current is not None:
            href = attrs.get("href", "")
            match = re.search(r"laki/reader\\.html\\?course=(\\d)&file=([^&\"]+)", href)
            if match and match.group(1) == self.course:
                from urllib.parse import unquote
                self.current.append(unquote(match.group(2)))

    def handle_endtag(self, tag):
        if tag in ("ol", "ul") and self.stack:
            self.stack.pop()
            self.current = None

def check_course(course, expected_sections, manifest):
    page = ROOT / f"laki-course-{course}.html"
    parser = CourseLinks(course)
    parser.feed(page.read_text(encoding="utf-8"))
    sections = [items for items in parser.sections if items]
    counts = [len(items) for items in sections]
    assert counts == expected_sections, f"course {course}: expected {expected_sections}, got {counts}"
    listed = [name for items in sections for name in items]
    assert len(listed) == len(set(listed)), f"course {course}: duplicate reader links"
    for name in listed:
        source = ROOT / "laki" / "learner-drafts" / name
        assert source.is_file(), f"course {course}: missing learner draft {name}"
    course_entry = next(c for c in manifest["courses"] if c["courseKey"] == f"laki-course-{course}")
    manifest_names = [Path(item["sourceFile"]).name for item in course_entry["lessons"]]
    assert len(manifest_names) == expected_sections[0], f"course {course}: manifest count mismatch"
    assert set(manifest_names).issubset(set(sections[0])), f"course {course}: manifest lesson missing from first catalog section"
    print(f"course {course}: section counts {counts}; {len(listed)} linked files exist")

def main():
    manifest = json.loads((ROOT / "laki/course-content-manifest.json").read_text(encoding="utf-8"))
    reader = (ROOT / "laki/reader.html").read_text(encoding="utf-8")
    assert 'current.anchor.closest("ol,ul")' in reader, "reader navigation is not scoped to the current list"
    assert "file not listed in its section" in reader, "reader section membership guard missing"
    assert 'DOMPurify.sanitize' in reader, "reader sanitizer missing"
    assert "تاقیکردنەوەی نمرەدار" in reader, "assessment retirement notice missing"
    check_course(1, [9, 11], manifest)
    check_course(2, [40, 5], manifest)
    print("Laki reader/catalog static regression checks passed.")

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
