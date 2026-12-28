#!/usr/bin/env python3
"""Audit public Laki assessment answer-key exposure and learner-HTML separation.

The assessment JSON files live in a public GitHub repository. This audit makes
that exposure explicit and verifies that the generated learner lesson HTML
does not embed the assessment answer-key structure. It does not make the
assessment keys private or authorize scored quiz deployment.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def audit(root: Path, preview_path: Path) -> dict:
    manifest_path = root / "laki/course-content-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    preview = json.loads(preview_path.read_text(encoding="utf-8"))

    if manifest.get("status") != "content_inventory_only_not_runtime_activation":
        raise ValueError("Unexpected manifest status; refusing security audit.")
    if preview.get("status") != "test_only_preview_not_database_import":
        raise ValueError("Preview is not explicitly test-only; refusing security audit.")

    assessments = []
    for course in manifest.get("courses", []):
        for lesson in course.get("lessons", []):
            path = (root / lesson["assessmentFile"]).resolve()
            if root.resolve() not in path.parents:
                raise ValueError("Assessment path escaped repository root.")
            data = json.loads(path.read_text(encoding="utf-8"))
            questions = data.get("questions")
            if not isinstance(questions, list):
                raise ValueError(f"{path}: questions must be an array.")
            key_count = sum(
                1 for question in questions
                if isinstance(question, dict) and isinstance(question.get("correctOption"), str)
            )
            explanation_count = sum(
                1 for question in questions
                if isinstance(question, dict) and isinstance(question.get("explanation"), str)
                and question["explanation"].strip()
            )
            if key_count != len(questions):
                raise ValueError(f"{path}: every question must have one answer key for this audit.")
            if explanation_count != len(questions):
                raise ValueError(f"{path}: every question must have one explanation for this audit.")
            assessments.append({
                "path": lesson["assessmentFile"],
                "questionCount": len(questions),
                "answerKeyCount": key_count,
                "gradingExplanationCount": explanation_count,
            })

    preview_lessons = preview.get("lessons", [])
    if len(assessments) != 49 or len(preview_lessons) != 49:
        raise ValueError("Expected exactly 49 assessment sources and 49 learner previews.")

    html_leaks = []
    for lesson in preview_lessons:
        fragment = lesson.get("content_html", "")
        if not isinstance(fragment, str):
            raise ValueError("Preview content_html must be a string.")
        if "correctOption" in fragment or '"questions"' in fragment or '"explanation"' in fragment:
            html_leaks.append(lesson.get("candidateLessonKey", "unknown"))

    key_total = sum(item["answerKeyCount"] for item in assessments)
    question_total = sum(item["questionCount"] for item in assessments)
    explanation_total = sum(item["gradingExplanationCount"] for item in assessments)
    report = {
        "schemaVersion": 1,
        "status": "security_review_only_not_scored_quiz_ready",
        "publicRepositoryAssessmentFiles": len(assessments),
        "assessmentQuestionCount": question_total,
        "answerKeyFieldsInPublicSource": key_total,
        "publicSourceContainsAnswerKeys": key_total > 0,
        "gradingExplanationFieldsInPublicSource": explanation_total,
        "publicSourceContainsGradingMaterial": key_total > 0 or explanation_total > 0,
        "learnerHtmlAnswerKeyStructureLeaks": html_leaks,
        "learnerHtmlAnswerKeyStructureLeakCount": len(html_leaks),
        "scoredQuizSafeToDeploy": False,
        "assessmentRuntime": "not_integrated",
        "requiredBeforeScoredQuiz": [
            "Move correctOption and grading explanations out of the public repository and purge them from reachable Git history before any scored quiz release.",
            "Store answer keys in a server-only schema or equivalent private service.",
            "Implement server-side answer validation and scoring with authenticated enrollment checks.",
            "Return only learner-safe question prompts/options to the browser.",
            "Add authorization, RLS, abuse/rate-limit, and synthetic end-to-end tests before activation."
        ],
        "limitations": [
            "This audit proves source-key presence and checks generated lesson HTML only.",
            "It does not prove that every deployment artifact or historical Git commit is free of answer keys.",
            "It does not change repository visibility, remove Git history, or make answer keys private."
        ]
    }
    if html_leaks:
        raise ValueError("Assessment answer-key structure leaked into learner HTML: " + ", ".join(html_leaks))
    if key_total == 0:
        raise ValueError("No answer keys found; expected the current public-source risk to be explicit.")
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    report = audit(root, args.preview.resolve())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in (
        "status", "publicRepositoryAssessmentFiles", "assessmentQuestionCount",
        "answerKeyFieldsInPublicSource", "gradingExplanationFieldsInPublicSource",
        "learnerHtmlAnswerKeyStructureLeakCount",
        "scoredQuizSafeToDeploy"
    )}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
