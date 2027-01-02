#!/usr/bin/env python3
"""Static contract checks for the Kurdish grammar enrollment/progress frontend."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
course_dir = ROOT / "courses" / "kurdish-grammar"
dashboard = (ROOT / "student-dashboard.html").read_text(encoding="utf-8")
client = (course_dir / "kurdish-grammar-progress.js").read_text(encoding="utf-8")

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

required_client = (
    'const COURSE_ID="kurdish-grammar-20"',
    'complete_lesson',
    'lesson-',
    'PREVIOUS_LESSON_REQUIRED',
    'NOT_ENROLLED',
)
for token in required_client:
    if token not in client:
        raise SystemExit(f"kurdish-grammar-progress.js: missing {token}")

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
    if html.count("kurdish-grammar-progress.js") != 1:
        raise SystemExit(f"{page.name}: progress client must be loaded exactly once")
    if html.count("گردآوری: سابیر ژاکاو") != 1:
        raise SystemExit(f"{page.name}: compiler credit must remain exactly once")
    if '<html lang="fa" dir="rtl">' not in html:
        raise SystemExit(f"{page.name}: Persian RTL marker changed")

print("KURDISH_GRAMMAR_FRONTEND_STATIC_OK: dashboard contract and 20 lesson integrations verified")
