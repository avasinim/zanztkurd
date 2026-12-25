#!/usr/bin/env python3
"""Check student release artifacts; never infer language approval from file presence."""
from pathlib import Path
from html.parser import HTMLParser
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
GATE = ROOT / "courses/kelhuri-grammar/STUDENT_RELEASE_GATE.md"
COURSE = ROOT / "courses" / "kelhuri-grammar"
PAGES = [COURSE / "draft-index.html"] + [
    COURSE / f"lesson-{number:02d}.html" for number in range(1, 20)
]

VOID_ELEMENTS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}

class StudentHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.lang = ""
        self.title = False
        self.main = False
        self.main_count = 0
        self._main_depth = 0
        self.main_text = False
        self.noindex = False
        self.lesson_links = set()
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html":
            self.lang = attrs.get("lang", "")
        if tag == "title":
            self._in_title = True
        if tag == "main":
            self.main = True
            self.main_count += 1
        if (self._main_depth or tag == "main") and tag not in VOID_ELEMENTS:
            self._main_depth += 1
        if tag == "meta" and attrs.get("name", "").lower() == "robots":
            self.noindex |= "noindex" in attrs.get("content", "").lower()
        if tag == "a":
            self.lesson_links.add(attrs.get("href", "").split("#")[0].removeprefix("./"))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID_ELEMENTS:
            self.handle_endtag(tag)

    def handle_data(self, data):
        if self._in_title and data.strip():
            self.title = True
        if self._main_depth and data.strip():
            self.main_text = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if self._main_depth:
            self._main_depth -= 1

def main():
    errors = []
    for name in PAGES:
        path = name
        if not path.is_file():
            errors.append(f"Missing student page: {path.relative_to(ROOT)}")
        else:
            content = path.read_text(encoding="utf-8")
            if not content.strip():
                errors.append(f"Empty student page: {path.relative_to(ROOT)}")
                continue
            page = StudentHTML()
            page.feed(content)
            if not re.fullmatch(r"ku(?:-[A-Za-z0-9]{2,8})*", page.lang, re.IGNORECASE):
                errors.append(f"Missing generic Kurdish language metadata (ku): {path.relative_to(ROOT)}")
            if not page.title or not page.main:
                errors.append(f"Missing nonempty title or main landmark: {path.relative_to(ROOT)}")
            if page.main_count != 1 or not page.main_text:
                errors.append(f"Expected one nonempty main landmark: {path.relative_to(ROOT)}")
            if page.noindex:
                errors.append(f"Student release page is marked noindex: {path.relative_to(ROOT)}")
            if path == PAGES[0]:
                for lesson in PAGES[1:]:
                    relative_lesson = lesson.relative_to(COURSE).as_posix()
                    if relative_lesson not in page.lesson_links:
                        errors.append(f"Missing course navigation link: {relative_lesson}")
    if not GATE.is_file():
        errors.append("Missing student release gate")
    else:
        gate = GATE.read_text(encoding="utf-8")
        if "BLOCKED" in gate or "پەسەند نەکراوە" in gate:
            errors.append("Language or release approval remains blocked in STUDENT_RELEASE_GATE.md")
        if re.search(r"^\s*[-*] \[ \]", gate, re.MULTILINE):
            errors.append("Unchecked student release requirements remain")
    if errors:
        print("\n".join(f"ERROR: {item}" for item in errors))
        return 1
    print("OK: student pages exist and the release gate has no explicit blocker.")
    print("This check does not independently verify language authenticity or deployment.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
