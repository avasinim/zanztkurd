#!/usr/bin/env python3
"""Validate the separate Avasin Laki draft publication manifest.

Uses only the Python standard library. This is intentionally a structural
validator; it does not approve linguistic content or authorize publication.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "laki" / "publication-manifest.draft-template.json"
SCHEMA = ROOT / "laki" / "schemas" / "publication-manifest.schema.json"


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def main() -> int:
    errors: list[str] = []
    try:
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"FAIL: cannot read schema/manifest JSON: {exc}")
        return 1

    if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
        fail(errors, "Schema must declare JSON Schema draft 2020-12")
    if manifest.get("schemaVersion") != 1 or manifest.get("language") != "lki":
        fail(errors, "Manifest schemaVersion/language mismatch")
    if manifest.get("status") not in {"draft", "review", "approved-for-publication"}:
        fail(errors, "Manifest status is not an allowed lifecycle value")
    if not isinstance(manifest.get("publicationPolicy"), str) or not manifest["publicationPolicy"].strip():
        fail(errors, "publicationPolicy must be a non-empty string")

    courses = manifest.get("courses")
    expected = {"laki-orthography": 1, "laki-morphology": 2}
    if not isinstance(courses, list) or len(courses) != 2:
        fail(errors, "Manifest must contain exactly two course objects")
        courses = []

    seen_ids: set[str] = set()
    for course in courses:
        if not isinstance(course, dict):
            fail(errors, "Each course must be an object")
            continue
        cid = course.get("id")
        if cid not in expected:
            fail(errors, f"Unexpected course id: {cid!r}")
            continue
        if cid in seen_ids:
            fail(errors, f"Duplicate course id: {cid}")
        seen_ids.add(cid)
        if course.get("number") != expected[cid]:
            fail(errors, f"{cid}: incorrect course number")
        for field in ("title", "status"):
            if not isinstance(course.get(field), str) or not course[field].strip():
                fail(errors, f"{cid}: {field} must be a non-empty string")
        count = course.get("lessonCount")
        lessons = course.get("lessons")
        if count is not None and (not isinstance(count, int) or isinstance(count, bool) or count < 0):
            fail(errors, f"{cid}: lessonCount must be a non-negative integer or null")
        if not isinstance(lessons, list):
            fail(errors, f"{cid}: lessons must be an array")
            continue
        numbers: set[int] = set()
        for lesson in lessons:
            if not isinstance(lesson, dict):
                fail(errors, f"{cid}: each lesson must be an object")
                continue
            number = lesson.get("number")
            if not isinstance(number, int) or isinstance(number, bool) or number < 1:
                fail(errors, f"{cid}: lesson number must be a positive integer")
            elif number in numbers:
                fail(errors, f"{cid}: duplicate lesson number {number}")
            else:
                numbers.add(number)
            for field in ("title", "status"):
                if not isinstance(lesson.get(field), str) or not lesson[field].strip():
                    fail(errors, f"{cid}: lesson {number!r} has empty/invalid {field}")
            if lesson.get("pagePath") is not None and not isinstance(lesson.get("pagePath"), str):
                fail(errors, f"{cid}: lesson {number!r} pagePath must be string or null")
            refs = lesson.get("sourceRefs", [])
            if not isinstance(refs, list) or not all(isinstance(x, str) and x.strip() for x in refs):
                fail(errors, f"{cid}: lesson {number!r} sourceRefs must be non-empty strings")
            progression = lesson.get("progressionStatus")
            if progression is not None and progression not in {
                "not-assessed", "draft", "source-reviewed", "speaker-reviewed",
                "learner-tested", "approved"
            }:
                fail(errors, f"{cid}: lesson {number!r} has invalid progressionStatus")

        # A draft register must not claim publication approval or a live page.
        if manifest.get("status") == "draft":
            if count is not None:
                fail(errors, f"{cid}: draft manifest must leave lessonCount null until confirmed")
            for lesson in lessons:
                if isinstance(lesson, dict) and lesson.get("pagePath") is not None:
                    fail(errors, f"{cid}: draft lesson {lesson.get('number')} cannot have pagePath")

    if seen_ids != set(expected):
        fail(errors, "Both canonical Laki course IDs must be present exactly once")

    if errors:
        print("FAIL: Laki publication manifest validation")
        for error in errors:
            print(f"- {error}")
        return 1

    print("OK: draft manifest structure and publication safeguards passed.")
    print("NOTE: this does not validate JSON Schema formally or approve lesson content.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
