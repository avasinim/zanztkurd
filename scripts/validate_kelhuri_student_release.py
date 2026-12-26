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
    COURSE / f"lesson-{number:02d}.html" for number in range(1, 21)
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
        self.script_sources = set()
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
        if tag == "script":
            self.script_sources.add(attrs.get("src", "").split("?")[0].removeprefix("./"))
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
    mode = sys.argv[1] if len(sys.argv) > 1 else 'pre-release'
    if mode not in ('pre-release', 'active'):
        print('Usage: validate_kelhuri_student_release.py [pre-release|active]')
        return 2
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
            if not re.fullmatch(r"(?:ku(?:-[A-Za-z0-9]{2,8})*|ckb)", page.lang, re.IGNORECASE):
                errors.append(f"Missing Kurdish language metadata (ku or ckb): {path.relative_to(ROOT)}")
            if not page.title or not page.main:
                errors.append(f"Missing nonempty title or main landmark: {path.relative_to(ROOT)}")
            if page.main_count != 1 or not page.main_text:
                errors.append(f"Expected one nonempty main landmark: {path.relative_to(ROOT)}")
            if page.noindex:
                errors.append(f"Student release page is marked noindex: {path.relative_to(ROOT)}")
            if path != PAGES[0] and "kelhuri-progress.js" not in page.script_sources:
                errors.append(f"Missing authenticated progress control: {path.relative_to(ROOT)}")
            if path == PAGES[0]:
                for lesson in PAGES[1:]:
                    relative_lesson = lesson.relative_to(COURSE).as_posix()
                    if relative_lesson not in page.lesson_links:
                        errors.append(f"Missing course navigation link: {relative_lesson}")
    landing = ROOT / "kelhuri-grammar.html"
    learning = ROOT / "learning.html"
    dashboard = ROOT / "dashboard.html"
    if not landing.is_file() or not learning.is_file():
        errors.append("Missing Avasin course landing page or learning catalog")
    else:
        landing_content = landing.read_text(encoding="utf-8")
        learning_content = learning.read_text(encoding="utf-8")
        landing_page = StudentHTML()
        landing_page.feed(landing_content)
        learning_page = StudentHTML()
        learning_page.feed(learning_content)
        if landing_page.lang.lower() != "ckb" or not landing_page.title or not landing_page.main:
            errors.append("Avasin Kelhuri landing page must have ckb metadata, title, and main landmark")
        if "courses/kelhuri-grammar/draft-index.html" not in landing_page.lesson_links:
            errors.append("Avasin Kelhuri landing page is missing its 20-lesson catalog link")
        if "courses/kelhuri-grammar/draft-index.html" not in learning_page.lesson_links:
            errors.append("Avasin learning catalog is not linked directly to the verified 20-lesson catalog")
        if not dashboard.is_file():
            errors.append("Missing Avasin student dashboard")
        else:
            dashboard_content = dashboard.read_text(encoding="utf-8")
            dashboard_page = StudentHTML()
            dashboard_page.feed(dashboard_content)
            required_dashboard_hooks = [
                "kelhuriGrammarCourseCard", "kelhuriGrammarStatus", "kelhuriGrammarBar",
                "kelhuriGrammarText", "kelhuriGrammarEnroll", "kelhuriGrammarLearn",
                "kelhuri-grammar-20", "lessonKeyPrefix:'lesson-'"
            ]
            if "courses/kelhuri-grammar/draft-index.html" not in dashboard_page.lesson_links or any(token not in dashboard_content for token in required_dashboard_hooks):
                errors.append("Avasin student dashboard is missing the Kelhuri enrollment/progress controls")
        progress_script = COURSE / "kelhuri-progress.js"
        if not progress_script.is_file():
            errors.append("Missing authenticated Kelhuri lesson progress script")
        else:
            progress_content = progress_script.read_text(encoding="utf-8")
            for token in ['kelhuri-grammar-20', 'lesson_progress', 'complete_lesson', 'TOTAL=20']:
                if token not in progress_content:
                    errors.append(f"Kelhuri progress script missing required integration: {token}")
        if "Supabase" not in landing_content:
            errors.append("Landing page must describe Supabase integration")
        if mode == "pre-release" and "چالاک نەکراون" not in landing_content:
            errors.append("Pre-release landing page must disclose inactive student progress")
        if mode == "active" and "چالاک نەکراون" in landing_content:
            errors.append("Active landing page still discloses inactive student progress")
    if not GATE.is_file():
        errors.append("Missing student release gate")
    else:
        gate = GATE.read_text(encoding="utf-8")
        current = gate.rsplit("## ١٠٠. بڕیاری ئێستای بڵاوکردنەوە", 1)[-1]
        if current == gate or "APPROVED_CKB_STATIC_RELEASE" not in current:
            errors.append("Missing current explicit Sorani static release approval")
    if errors:
        print("\n".join(f"ERROR: {item}" for item in errors))
        return 1
    print(f"OK: student artifacts pass the {mode} validation checks.")
    print("This check does not independently verify language authenticity or deployment.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
