#!/usr/bin/env python3
"""Audit the minimum publication/readiness structure of numbered Laki learner drafts.

This checks document completeness markers and assessment linkage, not linguistic truth.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "laki" / "course-content-manifest.json"
PLACEHOLDER = re.compile(r"\b(?:TODO|TBD|FIXME|PLACEHOLDER)\b", re.I)


def inspect_lesson(course_key: str, lesson: dict) -> dict:
    source_path = ROOT / lesson["sourceFile"]
    assessment_path = ROOT / lesson["assessmentFile"]
    errors: list[str] = []
    if not source_path.is_file():
        return {"course": course_key, "number": lesson["number"], "source": lesson["sourceFile"],
                "status": "fail", "errors": ["learner draft is missing"]}
    source = source_path.read_text(encoding="utf-8")
    lines = [line.strip() for line in source.splitlines() if line.strip()]
    ending = lines[-1] if lines else ""
    normalized_ending = re.sub(r"[*_`]", "", ending).strip()
    if not normalized_ending.startswith("گردەکۆ و کۆکردنەوە") or "سابیر ژاکاو" not in normalized_ending:
        errors.append("final non-empty line must use the Avasin closing attribution")
    if not re.search(r"^#{1,6}\s+.*سەرچاوە", source, re.M) and "سەرچاوە" not in source:
        errors.append("source/bibliography section marker is missing")
    has_status_label = bool(re.search(r"دۆخی\s+(?:دەقی فێرخواز|دەق|وانە)|دۆخ\s*[:：]", source))
    has_learner_status = "فێرخواز" in source and has_status_label
    if not has_learner_status:
        errors.append("learner-draft status disclosure is missing")
    if len(source.strip()) < 1500:
        errors.append("learner draft is unexpectedly short (<1500 characters)")
    if not re.search(r"^#{1,6}\s+", source, re.M):
        errors.append("lesson heading is missing")
    placeholders = [m.group(0) for m in PLACEHOLDER.finditer(source)]
    if placeholders:
        errors.append("unresolved editorial placeholder token: " + ", ".join(sorted(set(placeholders))))
    if not assessment_path.is_file():
        errors.append("matching assessment JSON is missing")
        question_count = 0
    else:
        try:
            assessment = json.loads(assessment_path.read_text(encoding="utf-8"))
            question_count = len(assessment.get("questions", [])) if isinstance(assessment.get("questions"), list) else 0
            if assessment.get("schemaVersion") != 1:
                errors.append("assessment schemaVersion must be 1")
            if assessment.get("lessonFile") != source_path.name:
                errors.append("assessment lessonFile does not match learner draft filename")
            if question_count != 5:
                errors.append(f"assessment question count is {question_count}, expected 5")
        except (UnicodeDecodeError, json.JSONDecodeError):
            question_count = 0
            errors.append("assessment JSON is invalid")
    return {
        "course": course_key,
        "number": lesson["number"],
        "source": lesson["sourceFile"],
        "characters": len(source),
        "closingLine": ending,
        "assessmentQuestionCount": question_count,
        "status": "pass" if not errors else "fail",
        "errors": errors,
    }


def audit() -> dict:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    results = []
    for course in manifest.get("courses", []):
        for lesson in course.get("lessons", []):
            results.append(inspect_lesson(course["courseKey"], lesson))
    failed = sum(item["status"] != "pass" for item in results)
    return {
        "schemaVersion": 1,
        "status": "pass" if len(results) == 49 and failed == 0 else "fail",
        "scope": "document_structure_and_assessment_linkage_not_linguistic_review",
        "lessonCount": len(results),
        "passedLessons": len(results) - failed,
        "failedLessons": failed,
        "courses": {
            key: sum(1 for item in results if item["course"] == key and item["status"] == "pass")
            for key in ("laki-course-1", "laki-course-2")
        },
        "lessons": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    try:
        report = audit()
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    except (OSError, UnicodeError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(json.dumps({key: report[key] for key in ("status", "lessonCount", "passedLessons", "failedLessons", "courses")}, ensure_ascii=False, indent=2))
    for lesson in report["lessons"]:
        if lesson["status"] != "pass":
            print(json.dumps({"course": lesson["course"], "number": lesson["number"],
                              "source": lesson["source"], "errors": lesson["errors"],
                              "closingLine": lesson.get("closingLine")}, ensure_ascii=False))
    return 0 if report["status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
