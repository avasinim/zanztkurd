#!/usr/bin/env python3
"""Static contract checks for the Kurdish grammar enrollment/progress frontend."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
course_dir = ROOT / "courses" / "kurdish-grammar"
dashboard = (ROOT / "student-dashboard.html").read_text(encoding="utf-8")
client = (course_dir / "kurdish-grammar-progress.js").read_text(encoding="utf-8")
course_index = (course_dir / "index.html").read_text(encoding="utf-8")
migration = (ROOT / "supabase" / "migrations" / "20270102071116_add_kurdish_grammar_20_progress.sql").read_text(encoding="utf-8")

required_dashboard = (
    'id="kurdishGrammarCourseCard"',
    'id="kurdishGrammarStatus"',
    'id="kurdishGrammarBar"',
    'id="kurdishGrammarText"',
    'id="kurdishGrammarEnroll"',
    "id:'kurdish-grammar-20'",
    "requestedCourse==='kurdish-grammar-20'",
    "lessonKeyPrefix:'lesson-'",
)
for token in required_dashboard:
    if token not in dashboard:
        raise SystemExit(f"student-dashboard.html: missing {token}")

# The two grammar courses deliberately share lesson filenames, but never course IDs.
for key, course_id in (
    ("kelhuriGrammar20", "kelhuri-grammar-20"),
    ("kurdishGrammar20", "kurdish-grammar-20"),
):
    match = re.search(rf"{key}:\{{id:'([^']+)',total:(\d+),", dashboard)
    if not match or match.group(1) != course_id or match.group(2) != "20":
        raise SystemExit(f"student-dashboard.html: {key} must remain an independent 20-lesson course")

if "ELSIF p_course_id IN ('kelhuri-grammar-20', 'kurdish-grammar-20')" not in migration:
    raise SystemExit("migration: both grammar courses must use the explicit 20-lesson order")
if migration.count("'kurdish-grammar-20'") < 3:
    raise SystemExit("migration: Kurdish grammar course missing from seed/order/completion allowlist")

lesson_links = set(re.findall(r'href="lesson-(\d{2})\.html"', course_index))
if lesson_links != {f"{n:02}" for n in range(1, 21)}:
    raise SystemExit(f"course index: expected exactly 20 lesson links, found {sorted(lesson_links)}")

required_client = (
    'const COURSE_ID="kurdish-grammar-20"',
    'complete_lesson',
    'lesson-',
    'PREVIOUS_LESSON_REQUIRED',
)
for token in required_client:
    if token not in client:
        raise SystemExit(f"kurdish-grammar-progress.js: missing {token}")

for token in ('is_site_owner', 'enrollments', 'lesson_progress', 'COURSE_ID="kurdish-grammar-20"'):
    if token not in client:
        raise SystemExit(f"kurdish-grammar-progress.js: missing integration contract {token}")
if 'COURSE_ID="kelhuri-grammar-20"' in client:
    raise SystemExit("kurdish-grammar-progress.js: must not use the Kelhuri course ID")

for number in range(1, 21):
    page = course_dir / f"lesson-{number:02}.html"
    if not page.is_file():
        raise SystemExit(f"missing lesson page: {page.name}")
    html = page.read_text(encoding="utf-8")
    expected_scripts = (
        'src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2"',
        'src="../../supabase-config.js',
        'src="../../script.js',
        'src="kurdish-grammar-progress.js',
    )
    for script in expected_scripts:
        if script not in html:
            raise SystemExit(f"{page.name}: missing {script}")
    positions = [html.find(script) for script in expected_scripts]
    if positions != sorted(positions):
        raise SystemExit(f"{page.name}: Supabase/config/shared/progress scripts are out of order")
    if html.count("kurdish-grammar-progress.js") != 1:
        raise SystemExit(f"{page.name}: progress client must be loaded exactly once")
    if html.count("گردآوری: سابیر ژاکاو") != 1:
        raise SystemExit(f"{page.name}: compiler credit must remain exactly once")
    if '<html lang="fa" dir="rtl">' not in html:
        raise SystemExit(f"{page.name}: Persian RTL marker changed")

print("KURDISH_GRAMMAR_FRONTEND_STATIC_OK: dashboard contract and 20 lesson integrations verified")
