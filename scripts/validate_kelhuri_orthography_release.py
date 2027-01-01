#!/usr/bin/env python3
"""Validate the public and authenticated release wiring for the 12-lesson Kelhuri orthography course."""
from html.parser import HTMLParser
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
LESSONS = [ROOT / f"kelhuri-orthography-lesson-{n:02d}.html" for n in range(1, 13)]
INDEX = ROOT / "kelhuri-orthography.html"
DASHBOARD = ROOT / "student-dashboard.html"
PROGRESS = ROOT / "courses/kelhuri-orthography/kelhuri-progress.js"
MIGRATION = ROOT / "supabase/migrations/20261230140400_activate_kelhuri_orthography_12_progress.sql"
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.lang = ""
        self.title = False
        self.in_title = False
        self.main_count = 0
        self.depth = 0
        self.main_text = False
        self.main_content = []
        self.noindex = False
        self.links = set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang", "")
        if tag == "title":
            self.in_title = True
        if tag == "main":
            self.main_count += 1
        if (self.depth or tag == "main") and tag not in VOID:
            self.depth += 1
        if tag == "meta" and a.get("name", "").lower() == "robots":
            self.noindex |= "noindex" in a.get("content", "").lower()
        if tag == "a":
            self.links.add(a.get("href", "").split("#")[0].removeprefix("./"))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        if self.depth:
            self.depth -= 1

    def handle_data(self, data):
        if self.in_title and data.strip():
            self.title = True
        if self.depth and data.strip():
            self.main_text = True
            self.main_content.append(data)

def parse(path, errors):
    if not path.is_file():
        errors.append(f"Missing file: {path.relative_to(ROOT)}")
        return "", Page()
    content = path.read_text(encoding="utf-8")
    page = Page()
    page.feed(content)
    if not re.fullmatch(r"(?:ku(?:-[A-Za-z0-9]{2,8})*|ckb)", page.lang, re.I):
        errors.append(f"Missing Kurdish language metadata: {path.relative_to(ROOT)}")
    if not page.title or page.main_count != 1 or not page.main_text:
        errors.append(f"Expected title and exactly one nonempty main: {path.relative_to(ROOT)}")
    if page.noindex:
        errors.append(f"Student page unexpectedly marked noindex: {path.relative_to(ROOT)}")
    return content, page

def main():
    errors = []
    for n, path in enumerate(LESSONS, 1):
        content, page = parse(path, errors)
        if not content:
            continue
        if "courses/kelhuri-orthography/kelhuri-progress.js" not in content:
            errors.append(f"Missing authenticated progress scripts: {path.relative_to(ROOT)}")
        if n > 1 and f"kelhuri-orthography-lesson-{n-1:02d}.html" not in page.links:
            errors.append(f"Missing previous lesson link: lesson {n}")
        if n < 12 and f"kelhuri-orthography-lesson-{n+1:02d}.html" not in page.links:
            errors.append(f"Missing next lesson link: lesson {n}")
        learner_text = "".join(page.main_content)
        if n < 12 and re.search(r"سەرچاوە|کتێب|لاپەڕە", learner_text):
            errors.append(f"Source references must remain in final lesson only: lesson {n}")
        if n == 12 and "سەرچاوەکان" not in learner_text:
            errors.append("Final lesson must retain the course source register")

    index_content, index_page = parse(INDEX, errors)
    for n in range(1, 13):
        if f"kelhuri-orthography-lesson-{n:02d}.html" not in index_page.links:
            errors.append(f"Course index missing lesson {n} link")

    dashboard = DASHBOARD.read_text(encoding="utf-8") if DASHBOARD.is_file() else ""
    if not dashboard:
        errors.append("Missing student dashboard")
    required_dashboard = (
        "kelhuriOrthography12", "kelhuri-orthography-12", "total:12",
        "kelhuriOrthographyEnroll", "kelhuriOrthographyBar",
        "kelhuriOrthographyText", "kelhuriOrthographyLearn",
        "enroll_in_course", "lesson_progress", "kelhuri-orthography-lesson-"
    )
    if dashboard and "سەرەتا ئیمەیڵ یان ژمارەی مۆبایلەکەت پشت‌ڕاست بکەوە." not in dashboard:\n        errors.append("Student dashboard must explain that email or phone verification is accepted")\n    if dashboard and not all(x in dashboard for x in required_dashboard):
        errors.append("Dashboard is missing the 12-lesson course enrollment/progress integration")

    progress = PROGRESS.read_text(encoding="utf-8") if PROGRESS.is_file() else ""
    if not progress:
        errors.append("Missing Kelhuri orthography progress client")
    required_progress = (
        'const COURSE_ID="kelhuri-orthography-12"', "const TOTAL=12;",
        'sb.rpc("complete_lesson"', "lesson_progress",
        r"kelhuri-orthography-lesson-(0[1-9]|1[0-2])"
    )
    if progress and "پێویستە ئیمەیڵ یان ژمارەی مۆبایلەکەت پشتڕاست بکەیتەوە." not in progress:\n        errors.append("Progress client must explain that email or phone verification is accepted")\n    if progress and not all(x in progress for x in required_progress):
        errors.append("Progress client course ID, 12-lesson key pattern, RPC, or progress query is missing")

    migration = MIGRATION.read_text(encoding="utf-8") if MIGRATION.is_file() else ""
    if not migration:
        errors.append("Missing production migration source for the 12-lesson course")
    required_sql = (
        "'kelhuri-orthography-12'", "generate_series(1,12)",
        "public.complete_lesson", "PREVIOUS_LESSON_REQUIRED",
        "REVOKE ALL ON FUNCTION public.complete_lesson(text,text) FROM PUBLIC",
        "GRANT EXECUTE ON FUNCTION public.complete_lesson(text,text) TO authenticated"
    )
    if migration and not all(x in migration for x in required_sql):
        errors.append("Migration is missing course registration, 12-lesson sequence, or protected completion RPC")

    if errors:
        print("\n".join("ERROR: " + e for e in errors))
        return 1
    print("OK: 12 public lesson pages, navigation, source placement, dashboard enrollment, progress client, and migration source are consistent.")
    print("This static check does not execute Supabase or verify an authenticated learner session.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
