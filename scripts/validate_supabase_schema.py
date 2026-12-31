#!/usr/bin/env python3
"""Static guardrails for the tracked Supabase bootstrap schema."""
from pathlib import Path
import re
import sys

SCHEMA = Path("supabase/schema.sql").read_text(encoding="utf-8")
MIGRATIONS_DIR = Path("supabase/migrations")
errors = []

# Migration versions are primary keys in Supabase history; duplicate timestamps
# make the repository migration sequence ambiguous even when filenames differ.
migration_versions = {}
for migration_path in sorted(MIGRATIONS_DIR.glob("*.sql")):
    match = re.fullmatch(r"(\d{14})_(.+)\.sql", migration_path.name)
    if not match:
        errors.append(f"Migration filename does not use YYYYMMDDHHMMSS_name.sql: {migration_path.name}")
        continue
    version = match.group(1)
    if version in migration_versions:
        errors.append(
            f"Duplicate Supabase migration version {version}: "
            f"{migration_versions[version]} and {migration_path.name}"
        )
    else:
        migration_versions[version] = migration_path.name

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
    r"create\s+or\s+replace\s+function\s+public\.enroll_in_course\b([\s\S]*?)revoke\s+all\s+on\s+function\s+public\.enroll_in_course",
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

# Profile rows must be created by the auth trigger, never by client INSERT.
profile_checks = (
    (r"revoke\s+insert\s+on\s+table\s+public\.profiles\s+from\s+public\s*,\s*anon\s*,\s*authenticated\s*;", "profiles must revoke client INSERT"),
    (r"create\s+trigger\s+on_auth_user_created[\s\S]*?execute\s+(?:function|procedure)\s+public\.handle_new_user", "profile creation trigger is missing"),
)
for pattern, message in profile_checks:
    if not re.search(pattern, SCHEMA, re.IGNORECASE):
        errors.append(message)
if re.search(r"create\s+policy\s+[\"']?profiles own insert[\"']?", SCHEMA, re.IGNORECASE):
    errors.append("profiles own insert policy must not be recreated")

# Student-number collisions must retry only the intended unique constraint.
handle = re.search(r"create\s+or\s+replace\s+function\s+public\.handle_new_user\b[\s\S]*?\bas\s*\$\$([\s\S]*?)\$\$;", SCHEMA, re.IGNORECASE)
handle_sql = handle.group(1) if handle else ""
for pattern, message in (
    (r"for\s+attempt\s+in\s+1\.\.5\s+loop", "handle_new_user must bound retries to five"),
    (r"attempt\s*=\s*1\s+then\s+new\.id", "handle_new_user must preserve the original first candidate"),
    (r"pg_catalog\.gen_random_uuid\s*\(\s*\)", "handle_new_user must generate a new retry candidate"),
    (r"on\s+conflict\s*\(\s*id\s*\)\s+do\s+nothing", "handle_new_user must retain ID idempotency"),
    (r"get\s+stacked\s+diagnostics\s+violated_constraint\s*=\s*constraint_name", "handle_new_user must inspect the violated constraint"),
    (r"violated_constraint\s+is\s+distinct\s+from\s+'profiles_student_number_key'\s+or\s+attempt\s*=\s*5\s+then\s+raise", "handle_new_user must rethrow unrelated or exhausted errors"),
):
    if not re.search(pattern, handle_sql, re.IGNORECASE):
        errors.append(message)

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
print(f"- {len(migration_versions)} SQL migration files use unique 14-digit versions.")
