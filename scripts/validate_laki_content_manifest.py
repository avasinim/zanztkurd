#!/usr/bin/env python3
"""Validate the public Laki learner-draft manifest without assessment-key dependencies."""
from __future__ import annotations
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "laki" / "course-content-manifest.json"


def validate() -> int:
    errors: list[str] = []
    try:
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        print(f"Cannot read Laki manifest: {exc}", file=sys.stderr)
        return 1
    if not isinstance(manifest, dict) or manifest.get("schemaVersion") != 1:
        print("Manifest must be a schemaVersion 1 JSON object.", file=sys.stderr)
        return 1
    courses = manifest.get("courses")
    if not isinstance(courses, list) or not courses:
        errors.append("Manifest 'courses' must be a non-empty array.")
        courses = []
    seen_course_keys: set[str] = set()
    total_lessons = 0
    for course in courses:
        if not isinstance(course, dict):
            errors.append("Each course entry must be an object.")
            continue
        key = course.get("courseKey")
        if not isinstance(key, str) or not key:
            errors.append("Course is missing a non-empty courseKey.")
            key = "<unknown>"
        elif key in seen_course_keys:
            errors.append(f"Duplicate courseKey: {key}")
        seen_course_keys.add(key)
        lessons = course.get("lessons")
        if not isinstance(lessons, list):
            errors.append(f"{key}: 'lessons' must be an array.")
            continue
        expected_count = course.get("numberedLessonCount")
        if expected_count != len(lessons):
            errors.append(f"{key}: numberedLessonCount={expected_count!r}, but found {len(lessons)} lesson entries.")
        numbers: list[int] = []
        course_runtime_id = course.get("runtimeCourseId")
        for lesson in lessons:
            if not isinstance(lesson, dict):
                errors.append(f"{key}: lesson entry must be an object.")
                continue
            number = lesson.get("number")
            if not isinstance(number, int) or isinstance(number, bool):
                errors.append(f"{key}: lesson has invalid number {number!r}.")
            else:
                numbers.append(number)
            source_name = lesson.get("sourceFile")
            if not isinstance(source_name, str) or not source_name:
                errors.append(f"{key} lesson {number}: missing sourceFile.")
                continue
            if "assessmentFile" in lesson:
                errors.append(f"{key} lesson {number}: public assessment linkage is forbidden.")
            source_path = (ROOT / source_name).resolve()
            if ROOT not in source_path.parents:
                errors.append(f"{key} lesson {number}: source path escaped repository root.")
            elif not source_path.is_file():
                errors.append(f"{key} lesson {number}: source file does not exist: {source_name}")
            elif not source_path.read_text(encoding="utf-8").strip():
                errors.append(f"{key} lesson {number}: source file is empty: {source_name}")
            lesson_runtime_id = lesson.get("runtimeCourseId")
            lesson_runtime_key = lesson.get("runtimeLessonKey")
            if bool(course_runtime_id) != bool(lesson_runtime_id):
                errors.append(f"{key} lesson {number}: course and lesson runtimeCourseId must both be set or both be empty.")
            if bool(lesson_runtime_id) != bool(lesson_runtime_key):
                errors.append(f"{key} lesson {number}: runtimeCourseId and runtimeLessonKey must both be set or both be empty.")
            total_lessons += 1
        if numbers and sorted(numbers) != list(range(1, len(numbers) + 1)):
            errors.append(f"{key}: lesson numbers must be unique and contiguous from 1; found {sorted(numbers)}.")
    assessment_dir = ROOT / "laki" / "assessments"
    public_assessments = list(assessment_dir.rglob("*.json")) if assessment_dir.exists() else []
    if public_assessments:
        errors.append(f"Public Laki assessment JSON must be retired; found {len(public_assessments)} file(s).")
    if errors:
        print("Laki content manifest validation FAILED:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Laki content manifest validation PASSED: {len(courses)} courses, {total_lessons} lessons, zero public assessment JSON files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(validate())
