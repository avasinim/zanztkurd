#!/usr/bin/env python3
"""Validate the Laki learner-draft manifest and linked assessment JSON files.

Run from the repository root:
    python3 scripts/validate_laki_content_manifest.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "laki" / "course-content-manifest.json"


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def read_json(path: Path, errors: list[str]) -> Any | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail(errors, f"Missing file: {path.relative_to(ROOT)}")
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        fail(errors, f"Invalid UTF-8/JSON in {path.relative_to(ROOT)}: {exc}")
    return None


def validate() -> int:
    errors: list[str] = []
    manifest = read_json(MANIFEST, errors)
    if not isinstance(manifest, dict):
        print("\n".join(errors) or "Manifest must be a JSON object.", file=sys.stderr)
        return 1

    courses = manifest.get("courses")
    if not isinstance(courses, list) or not courses:
        fail(errors, "Manifest 'courses' must be a non-empty array.")
        courses = []

    seen_course_keys: set[str] = set()
    total_lessons = 0

    for course in courses:
        if not isinstance(course, dict):
            fail(errors, "Each course entry must be an object.")
            continue

        key = course.get("courseKey")
        if not isinstance(key, str) or not key:
            fail(errors, "Course is missing a non-empty courseKey.")
            key = "<unknown>"
        elif key in seen_course_keys:
            fail(errors, f"Duplicate courseKey: {key}")
        seen_course_keys.add(key)

        lessons = course.get("lessons")
        if not isinstance(lessons, list):
            fail(errors, f"{key}: 'lessons' must be an array.")
            continue

        expected_count = course.get("numberedLessonCount")
        if expected_count != len(lessons):
            fail(errors, f"{key}: numberedLessonCount={expected_count!r}, but found {len(lessons)} lesson entries.")

        numbers: list[int] = []
        course_runtime_id = course.get("runtimeCourseId")
        for lesson in lessons:
            if not isinstance(lesson, dict):
                fail(errors, f"{key}: lesson entry must be an object.")
                continue

            number = lesson.get("number")
            if not isinstance(number, int) or isinstance(number, bool):
                fail(errors, f"{key}: lesson has invalid number {number!r}.")
            else:
                numbers.append(number)

            source_name = lesson.get("sourceFile")
            assessment_name = lesson.get("assessmentFile")
            if not isinstance(source_name, str) or not source_name:
                fail(errors, f"{key} lesson {number}: missing sourceFile.")
                continue
            if not isinstance(assessment_name, str) or not assessment_name:
                fail(errors, f"{key} lesson {number}: missing assessmentFile.")
                continue

            source_path = ROOT / source_name
            assessment_path = ROOT / assessment_name
            if not source_path.is_file():
                fail(errors, f"{key} lesson {number}: source file does not exist: {source_name}")
            elif not source_path.read_text(encoding="utf-8").strip():
                fail(errors, f"{key} lesson {number}: source file is empty: {source_name}")

            assessment = read_json(assessment_path, errors)
            if not isinstance(assessment, dict):
                continue
            if assessment.get("lessonFile") != Path(source_name).name:
                fail(errors, f"{key} lesson {number}: practice bank lessonFile does not match sourceFile basename.")
            if assessment.get("status") != "unscored_practice_only" or assessment.get("scoringEnabled") is not False:
                fail(errors, f"{key} lesson {number}: practice bank must be explicitly unscored.")

            questions = assessment.get("questions")
            if not isinstance(questions, list) or not questions:
                fail(errors, f"{key} lesson {number}: assessment must contain a non-empty questions array.")
                continue

            question_ids: set[str] = set()
            for index, question in enumerate(questions, start=1):
                label = f"{key} lesson {number} question {index}"
                if not isinstance(question, dict):
                    fail(errors, f"{label}: question must be an object.")
                    continue
                qid = question.get("id")
                if not isinstance(qid, str) or not qid:
                    fail(errors, f"{label}: missing non-empty id.")
                elif qid in question_ids:
                    fail(errors, f"{label}: duplicate question id {qid!r}.")
                else:
                    question_ids.add(qid)
                if not isinstance(question.get("prompt"), str) or not question["prompt"].strip():
                    fail(errors, f"{label}: missing prompt.")

                options = question.get("options")
                if not isinstance(options, list) or len(options) < 2:
                    fail(errors, f"{label}: must have at least two options.")
                    continue
                option_ids = [option.get("id") for option in options if isinstance(option, dict)]
                if len(option_ids) != len(options) or any(not isinstance(oid, str) or not oid for oid in option_ids):
                    fail(errors, f"{label}: every option must be an object with a non-empty id.")
                elif len(set(option_ids)) != len(option_ids):
                    fail(errors, f"{label}: option ids must be unique.")
                if any(field in question for field in ("correctOption", "explanation", "answerKey", "correctAnswer", "gradingExplanation")):
                    fail(errors, f"{label}: public practice bank must not contain answer keys or grading explanations.")

            lesson_runtime_id = lesson.get("runtimeCourseId")
            lesson_runtime_key = lesson.get("runtimeLessonKey")
            if bool(course_runtime_id) != bool(lesson_runtime_id):
                fail(errors, f"{key} lesson {number}: course and lesson runtimeCourseId must both be set or both be empty.")
            if bool(lesson_runtime_id) != bool(lesson_runtime_key):
                fail(errors, f"{key} lesson {number}: runtimeCourseId and runtimeLessonKey must both be set or both be empty.")

            total_lessons += 1

        if numbers and sorted(numbers) != list(range(1, len(numbers) + 1)):
            fail(errors, f"{key}: lesson numbers must be unique and contiguous from 1; found {sorted(numbers)}.")

    if errors:
        print("Laki content manifest validation FAILED:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Laki content manifest validation PASSED: {len(courses)} courses, {total_lessons} lessons, all linked practice banks explicitly unscored and key-free.")
    return 0


if __name__ == "__main__":
    raise SystemExit(validate())
