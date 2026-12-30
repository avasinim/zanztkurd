#!/usr/bin/env python3
"""Fail-closed consistency audit for the proposed Laki protected runtime contract.

Repository-only checks. No Supabase connection, course registration, content import,
or learner activation is performed.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {"laki-course-1": 9, "laki-course-2": 40}


def read_json(path: Path, errors: list[str]):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        errors.append(f"{path}: cannot read JSON: {exc}")
        return None


def audit(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    manifest = read_json(root / "laki/course-content-manifest.json", errors)
    candidate = read_json(root / "laki/runtime-integration-candidate.json", errors)
    if not isinstance(manifest, dict) or not isinstance(candidate, dict):
        return errors or ["Manifest and candidate must be JSON objects."]

    if manifest.get("schemaVersion") != 1 or manifest.get("status") != "content_inventory_only_not_runtime_activation":
        errors.append("Manifest must remain explicitly inventory-only until activation is reviewed.")
    if candidate.get("schemaVersion") != 1 or candidate.get("status") != "proposal_only_not_active":
        errors.append("Runtime candidate must remain proposal-only; this audit cannot authorize activation.")

    contract = candidate.get("runtimeContract", {})
    if contract.get("contentTable") != "public.lesson_content" or contract.get("contentKeyColumn") != "lesson_key":
        errors.append("Candidate content contract does not match the protected lesson content table.")
    if contract.get("courseForeignKeyColumn") != "course_id" or contract.get("htmlColumn") != "content_html":
        errors.append("Candidate course/content columns do not match the protected lesson schema.")
    if contract.get("assessmentRuntime") != "disabled_public_keys_retired_server_scoring_not_implemented":
        errors.append("Assessment runtime must remain disabled after public key retirement.")

    manifest_courses = manifest.get("courses")
    candidate_courses = candidate.get("courses")
    if not isinstance(manifest_courses, list) or not isinstance(candidate_courses, list):
        return errors + ["Both manifests must contain course arrays."]

    manifest_by_key = {c.get("courseKey"): c for c in manifest_courses if isinstance(c, dict)}
    candidate_by_key = {c.get("courseKey"): c for c in candidate_courses if isinstance(c, dict)}
    if set(manifest_by_key) != set(EXPECTED) or set(candidate_by_key) != set(EXPECTED):
        errors.append("Manifest and candidate must contain exactly the two expected Laki course keys.")

    for course_key, count in EXPECTED.items():
        course = manifest_by_key.get(course_key)
        proposed = candidate_by_key.get(course_key)
        if not course or not proposed:
            continue
        lessons = course.get("lessons", [])
        if course.get("numberedLessonCount") != count or len(lessons) != count:
            errors.append(f"{course_key}: manifest count must be exactly {count}.")
        if course.get("runtimeCourseId") is not None:
            errors.append(f"{course_key}: manifest runtimeCourseId must remain null before registration.")
        if proposed.get("candidateCourseId") != course_key:
            errors.append(f"{course_key}: candidate course ID must match the stable route namespace.")
        if proposed.get("lessonCount") != count or proposed.get("lessonKeyPattern") != f"{course_key}-lesson-{{NN}}.html":
            errors.append(f"{course_key}: candidate lesson count/key pattern mismatch.")
        for number, lesson in enumerate(lessons, start=1):
            if not isinstance(lesson, dict) or lesson.get("number") != number:
                errors.append(f"{course_key}: lesson sequence must be contiguous at {number}.")
                continue
            if lesson.get("runtimeCourseId") is not None or lesson.get("runtimeLessonKey") is not None:
                errors.append(f"{course_key} lesson {number}: runtime IDs must remain null until registered.")
            if not lesson.get("sourceFile") or "assessmentFile" in lesson:
                errors.append(f"{course_key} lesson {number}: source provenance is required and public assessment linkage is forbidden.")
            if lesson.get("publicationState") != "public_sorani_draft":
                errors.append(f"{course_key} lesson {number}: unexpected publication state.")

    script_path = root / "script.js"
    controller_path = root / "laki/laki-runtime.js"
    shell_builder_path = root / "scripts/build_laki_protected_shell_preview.py"
    preview_builder_path = root / "scripts/build_laki_runtime_preview.py"
    for path in (script_path, controller_path, shell_builder_path, preview_builder_path):
        if not path.is_file():
            errors.append(f"Missing runtime contract source: {path.relative_to(root)}")
    if errors:
        return errors

    script = script_path.read_text(encoding="utf-8")
    controller = controller_path.read_text(encoding="utf-8")
    shell_builder = shell_builder_path.read_text(encoding="utf-8")
    preview_builder = preview_builder_path.read_text(encoding="utf-8")

    for course_key in EXPECTED:
        route = f'if(/^{course_key}-lesson-\\d{{2}}\\.html$/.test(target)) return "{course_key}";'
        if route not in script:
            errors.append(f"script.js: course route does not resolve {course_key} before legacy fallback.")
    if r"/^laki-course-[12]-lesson-\d{2}\.html$/.test(path)" not in script:
        errors.append("script.js: Laki lesson pages are not covered by the protected destination gate.")
    if r"/^laki-course-[12]-lesson-\d{2}\.html$/.test(target)" not in script:
        errors.append("script.js: Laki links are not recognized as protected lesson targets.")
    for count, course_key in ((9, "laki-course-1"), (40, "laki-course-2")):
        expected = f'if(/^{course_key}-lesson-\\d{{2}}\\.html$/.test(target)){{' + "\n      return Array.from({length:" + str(count) + "}"
        if expected not in script:
            errors.append(f"script.js: {course_key} lesson order must contain {count} keys.")

    if 'sb.rpc("complete_lesson"' not in script or "async function markLessonComplete(courseId, lessonKey)" not in script:
        errors.append("script.js: completion must use the existing server-authoritative complete_lesson RPC.")
    if '.eq("lesson_key",lessonKey)' not in script or 'select("content_html")' not in script:
        errors.append("script.js: protected content loader must query the canonical lesson_key/content_html contract.")
    if "window.markLessonComplete(courseId, lessonKey)" not in controller:
        errors.append("Laki completion controller must delegate persistence to the server RPC.")
    if "localStorage" in controller or "sessionStorage" in controller:
        errors.append("Laki completion controller must not create client-authoritative progress.")
    if "runtimeRegistration" not in shell_builder or "databaseWrites" not in shell_builder:
        errors.append("Protected shell preview must explicitly report its non-registered, no-write status.")
    if "runtimeCourseId" not in shell_builder or "runtimeLessonKey" not in shell_builder:
        errors.append("Protected shell generator must refuse manifest runtime IDs before registration.")
    if "assessmentFile" in preview_builder or "correctOption" in preview_builder or '"publicAssessmentSourceCount": 0' not in preview_builder:
        errors.append("Preview builder must not load or expose public assessment JSON or answer keys.")
    if "runtimeActivation" not in preview_builder or "False" not in preview_builder:
        errors.append("Markdown preview must explicitly remain non-activated.")

    return errors


def main() -> int:
    errors = audit()
    if errors:
        print("\n".join(f"FAIL: {item}" for item in errors), file=sys.stderr)
        return 1
    print("PASS: 49 Laki lesson IDs, source-only preview, protected routes, sequence lengths, and proposal-only safeguards are consistent.")
    print("NOTE: This repository audit does not prove that Supabase has registered either course or supports Laki completion.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
