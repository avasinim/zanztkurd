#!/usr/bin/env python3
"""Check student release artifacts; never infer language approval from file presence."""
from pathlib import Path
from html.parser import HTMLParser
import re
import sys
import argparse

ROOT = Path(__file__).resolve().parents[1]
GATE = ROOT / "courses/kelhuri-grammar/STUDENT_RELEASE_GATE.md"
COURSE = ROOT / "courses" / "kelhuri-grammar"
PAGES = [COURSE / "index.html"] + [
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
    parser = argparse.ArgumentParser()
    parser.add_argument('--mode', choices=['active','pre-release'], default='active')
    args = parser.parse_args()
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
            if path != PAGES[0]:
                if "supabase-config.js" not in content or "kelhuri-progress.js" not in content:
                    errors.append(f"Missing authenticated progress client scripts: {path.relative_to(ROOT)}")
            if path == PAGES[0]:
                for lesson in PAGES[1:]:
                    relative_lesson = lesson.relative_to(COURSE).as_posix()
                    if relative_lesson not in page.lesson_links:
                        errors.append(f"Missing course navigation link: {relative_lesson}")
    landing = ROOT / "kelhuri-grammar.html"
    learning = ROOT / "learning.html"
    dashboard = ROOT / "student-dashboard.html"
    legacy_dashboard = ROOT / "dashboard.html"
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
        if "courses/kelhuri-grammar/index.html" not in landing_page.lesson_links:
            errors.append("Avasin Kelhuri landing page is missing its 20-lesson catalog link")
        if "courses/kelhuri-grammar/index.html" not in learning_page.lesson_links:
            errors.append("Avasin learning catalog is not linked directly to the verified 20-lesson catalog")
        if not dashboard.is_file():
            errors.append("Missing Avasin student dashboard")
        else:
            dashboard_content = dashboard.read_text(encoding="utf-8")
            dashboard_page = StudentHTML()
            dashboard_page.feed(dashboard_content)
            if not dashboard_page.noindex:
                errors.append("Authenticated student dashboard must be marked noindex,nofollow")
            if "kelhuriGrammarCourseCard" not in dashboard_content or "courses/kelhuri-grammar/index.html" not in dashboard_page.lesson_links:
                errors.append("Avasin student dashboard is missing the released 20-lesson Kelhuri course card")
            if args.mode == "pre-release":
                if "تۆمارکردن و شوێنکەوتنی پێشکەوتنی ئەم کۆرسە" not in dashboard_content:
                    errors.append("Student dashboard must disclose inactive tracking")
            if "سەرەتا ئیمەیڵ یان ژمارەی مۆبایلەکەت پشت‌ڕاست بکەوە." not in dashboard_content:
                errors.append("Student dashboard must explain that email or phone verification is accepted")
            if args.mode != "pre-release" and not all(marker in dashboard_content for marker in ("kelhuriGrammarEnroll", "kelhuriGrammarBar", "kelhuriGrammar20", "lessonKeyPrefix", "enroll_in_course", "lesson_progress", "kelhuri-grammar-20")):
                errors.append("Student dashboard is missing the Kelhuri enrollment/progress integration")
        if not legacy_dashboard.is_file():
            errors.append("Missing legacy dashboard compatibility route")
        else:
            legacy_content = legacy_dashboard.read_text(encoding="utf-8")
            if 'location.replace("student-dashboard.html"+location.search+location.hash)' not in legacy_content:
                errors.append("Legacy dashboard route must preserve query/hash and redirect to the Avasin student dashboard")
        progress_script = COURSE / "kelhuri-progress.js"
        if not progress_script.is_file():
            errors.append("Missing authenticated Kelhuri lesson-progress client")
        else:
            progress_content = progress_script.read_text(encoding="utf-8")
            if not all(marker in progress_content for marker in (
                'const COURSE_ID="kelhuri-grammar-20"',
                'const TOTAL=20;',
                'sb.rpc("complete_lesson"',
                'lesson_progress',
                'lesson-' + '(0[1-9]|1\\d|20)',
            )):
                errors.append("Kelhuri progress client is missing its 20-lesson course ID, key pattern, completion RPC, or progress query")
            if "پێویستە ئیمەیڵ یان ژمارەی مۆبایلەکەت پشتڕاست بکەیتەوە." not in progress_content:
                errors.append("Kelhuri progress client must explain that email or phone verification is accepted")
            if not re.search(r'const\s+TOTAL\s*=\s*20\s*;', progress_content):
                errors.append("Kelhuri progress client total must remain exactly 20")
        progress_migration = ROOT / "supabase/migrations/20261226124934_enable_kelhuri_grammar_progress.sql"
        if not progress_migration.is_file():
            errors.append("Missing reconstructed Kelhuri progress migration source")
        else:
            migration_content = progress_migration.read_text(encoding="utf-8")
            required_sql = (
                "'kelhuri-grammar-20'",
                "generate_series(1,20)",
                "public.complete_lesson",
                "PREVIOUS_LESSON_REQUIRED",
                "REVOKE ALL ON FUNCTION public.complete_lesson(text,text) FROM PUBLIC",
                "GRANT EXECUTE ON FUNCTION public.complete_lesson(text,text) TO authenticated",
            )
            if not all(marker in migration_content for marker in required_sql):
                errors.append("Kelhuri progress migration is missing the 20-lesson sequence or least-privilege completion RPC")
        if 'id="kelhuriStudentProgressActive"' not in landing_content or "لە کۆددا جێبەجێ کراوە" not in landing_content or "هێشتا پشتڕاست نەکراوەتەوە" not in landing_content:
            errors.append("Landing page must accurately disclose implemented progress controls and pending live learner verification")
    if not GATE.is_file():
        errors.append("Missing student release gate")
    else:
        gate = GATE.read_text(encoding="utf-8")
        header = gate.split("## تۆماری مێژوویی", 1)[0]
        if "دۆخی ئێستا: APPROVED_CKB_STATIC_RELEASE" not in header or "هەموو ٢٠ وانە" not in header:
            errors.append("Current release gate header must identify the approved 20-lesson Sorani static release")
        current = gate.rsplit("## ١٠٠. بڕیاری ئێستای بڵاوکردنەوە", 1)[-1]
        if current == gate or "APPROVED_CKB_STATIC_RELEASE" not in current:
            errors.append("Missing current explicit Sorani static release approval")
    if errors:
        print("\n".join(f"ERROR: {item}" for item in errors))
        return 1
    print("OK: student pages exist and the release gate has no explicit blocker.")
    print("This check does not independently verify language authenticity or deployment.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
