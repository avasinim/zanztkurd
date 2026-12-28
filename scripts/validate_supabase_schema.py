#!/usr/bin/env python3
"""Static guardrails for the tracked Supabase bootstrap schema."""
from pathlib import Path
import re
import sys

SCHEMA = Path("supabase/schema.sql").read_text(encoding="utf-8")
errors = []

functions = list(re.finditer(
    r"create\s+or\s+replace\s+function\b([\s\S]*?)\bas\s+(\$\$|\$[A-Za-z_][A-Za-z0-9_]*\$)",
    SCHEMA,
    re.IGNORECASE,
))
if not functions:
    errors.append("No function definitions with valid dollar-quote delimiters were found.")

helper = re.search(
    r"create\s+or\s+replace\s+function\s+public\.student_has_enrollment\b([\s\S]*?)"
    r"revoke\s+all\s+on\s+function\s+public\.student_has_enrollment",
    SCHEMA,
    re.IGNORECASE,
)
if not helper or not re.search(r"\bas\s+\$\$[\s\S]*?\$\$;", helper.group(0), re.IGNORECASE):
    errors.append("student_has_enrollment must use a valid $$ ... $$; function body.")

definers = []
for match in functions:
    header = match.group(1)
    if re.search(r"security\s+definer", header, re.IGNORECASE):
        definers.append(header)
        if not re.search(r"set\s+search_path\s*(?:to\s*)?=\s*''", header, re.IGNORECASE):
            errors.append("A SECURITY DEFINER function does not pin search_path to empty.")
if len(definers) != 6:
    errors.append(f"Expected 6 SECURITY DEFINER functions in schema.sql; found {len(definers)}.")

enroll_fn = re.search(
    r"create\\s+or\\s+replace\\s+function\\s+public\\.enroll_in_course\\b([\\s\\S]*?)revoke\\s+all\\s+on\\s+function\\s+public\\.enroll_in_course",
    SCHEMA, re.IGNORECASE,
)
if not enroll_fn or not all(
    fragment in enroll_fn.group(1).lower()
    for fragment in (
        "when public.enrollments.status='withdrawn' then 'active' else public.enrollments.status",
        "when public.enrollments.status='withdrawn' then null else public.enrollments.completed_at",
    )
):
    errors.append("enroll_in_course must preserve active/completed enrollment state and only reactivate withdrawn rows.")

course_row = re.search(
    r"\('phonetics-phonology-kurdik'[^\n]*?,\s*(\d+)\)",
    SCHEMA,
    re.IGNORECASE,
)
if not course_row or int(course_row.group(1)) != 32:
    errors.append("phonetics-phonology-kurdik total_lessons must be 32 in the bootstrap seed.")

complete_fn = re.search(
    r"create\s+or\s+replace\s+function\s+public\.complete_lesson\b([\s\S]*?)"
    r"revoke\s+all\s+on\s+function\s+public\.complete_lesson",
    SCHEMA,
    re.IGNORECASE,
)
keys = re.findall(r"'course-2-(\d{2})\.html'", complete_fn.group(1) if complete_fn else "", re.IGNORECASE)
if keys != [f"{n:02d}" for n in range(1, 33)]:
    errors.append("complete_lesson must contain the ordered course-2-01.html through course-2-32.html sequence.")

kelhuri_course_row = re.search(
    r"\('kelhuri-grammar-20'[^\n]*?,\s*(\d+)\)",
    SCHEMA,
    re.IGNORECASE,
)
if not kelhuri_course_row or int(kelhuri_course_row.group(1)) != 20:
    errors.append("kelhuri-grammar-20 total_lessons must be 20 in the bootstrap seed.")

kelhuri_branch = re.search(
    r"elsif\s+p_course_id\s*=\s*'kelhuri-grammar-20'\s+then([\s\S]*?)elsif\s+p_course_id",
    complete_fn.group(1) if complete_fn else "",
    re.IGNORECASE,
)
if not kelhuri_branch or not re.search(r"generate_series\s*\(\s*1\s*,\s*20\s*\)", kelhuri_branch.group(1), re.IGNORECASE):
    errors.append("complete_lesson baseline must include the ordered 20-lesson Kelhuri sequence.")

orthography_course_row = re.search(
    r"\('orthography-kurdik'[^\n]*?,\s*(\d+)\)",
    SCHEMA,
    re.IGNORECASE,
)
if not orthography_course_row or int(orthography_course_row.group(1)) != 26:
    errors.append("orthography-kurdik total_lessons must be 26 in the bootstrap seed.")

orthography_branch = re.search(
    r"if\s+p_course_id\s*=\s*'orthography-kurdik'\s+then([\s\S]*?)elsif\s+p_course_id\s*=\s*'kelhuri-grammar-20'",
    complete_fn.group(1) if complete_fn else "",
    re.IGNORECASE,
)
if not orthography_branch:
    errors.append("complete_lesson baseline must include the orthography-kurdik branch.")
else:
    expected_groups = (
        "'038.html','039.html','040.html','041.html','042.html','043.html','044.html'",
        "'046.html','047.html','048.html','049.html','050.html','051.html'",
        "'052.html','053.html','054.html','055.html','056.html','057.html'",
    )
    for group in expected_groups:
        if group not in orthography_branch.group(1):
            errors.append(f"Orthography logical lesson grouping is missing: {group}")
    if not re.search(r"completed_count\s*>=\s*total_count", complete_fn.group(1) if complete_fn else "", re.IGNORECASE):
        errors.append("complete_lesson must compare logical completed_count with courses.total_lessons.")

if errors:
    print("Supabase bootstrap schema validation failed:")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("Supabase bootstrap schema validation passed:")
print(f"- {len(functions)} function definitions use valid dollar-quote delimiters.")
print(f"- {len(definers)} SECURITY DEFINER functions pin an empty search_path.")
print("- student_has_enrollment uses valid $$ ... $$; quoting.")
print("- phonetics-phonology-kurdik seed and completion sequence both contain 32 lessons.")
