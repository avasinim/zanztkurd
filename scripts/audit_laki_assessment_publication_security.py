#!/usr/bin/env python3
"""Audit that public Laki practice banks contain no scoring keys or grading material.

Known residual exposure is recorded separately: old keys remain in public Git
history, and nine teacher/research key drafts are present on open public PR
#144. The old question wording/options are retired for scored use.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

FORBIDDEN_FIELDS = {"correctOption", "explanation", "answerKey", "correctAnswer", "gradingExplanation"}


def forbidden_fields(value) -> set[str]:
    found: set[str] = set()
    if isinstance(value, dict):
        for key, item in value.items():
            if key in FORBIDDEN_FIELDS:
                found.add(key)
            found.update(forbidden_fields(item))
    elif isinstance(value, list):
        for item in value:
            found.update(forbidden_fields(item))
    return found


def validate_assessment(data: dict, path: Path) -> dict:
    if data.get("status") != "unscored_practice_only" or data.get("scoringEnabled") is not False:
        raise ValueError(f"{path}: practice bank must be explicitly unscored.")
    questions = data.get("questions")
    if not isinstance(questions, list) or not questions:
        raise ValueError(f"{path}: questions must be a non-empty array.")
    question_ids = set()
    for index, question in enumerate(questions, start=1):
        if not isinstance(question, dict):
            raise ValueError(f"{path}: question {index} must be an object.")
        if forbidden_fields(question):
            raise ValueError(f"{path}: question {index} contains retired answer-key or grading fields.")
        question_id = question.get("id")
        if not isinstance(question_id, str) or not question_id.strip():
            raise ValueError(f"{path}: question {index} has no stable ID.")
        if question_id in question_ids:
            raise ValueError(f"{path}: duplicate question ID {question_id!r}.")
        question_ids.add(question_id)
        if not isinstance(question.get("prompt"), str) or not question["prompt"].strip():
            raise ValueError(f"{path}: question {question_id} has no prompt.")
        options = question.get("options")
        if not isinstance(options, list) or len(options) < 2:
            raise ValueError(f"{path}: question {question_id} must have at least two options.")
        option_ids = set()
        for option in options:
            if not isinstance(option, dict):
                raise ValueError(f"{path}: question {question_id} contains a malformed option.")
            option_id = option.get("id")
            if not isinstance(option_id, str) or not option_id.strip():
                raise ValueError(f"{path}: question {question_id} has an option without an ID.")
            if option_id in option_ids:
                raise ValueError(f"{path}: question {question_id} has duplicate option ID {option_id!r}.")
            option_ids.add(option_id)
            if not isinstance(option.get("text"), str) or not option["text"].strip():
                raise ValueError(f"{path}: question {question_id} has an option without text.")
    return {"questionCount": len(questions), "answerKeyFieldCount": 0, "gradingExplanationFieldCount": 0}


def audit(root: Path, preview_path: Path) -> dict:
    manifest_path = root / "laki/course-content-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    preview = json.loads(preview_path.read_text(encoding="utf-8"))
    if manifest.get("status") != "content_inventory_only_not_runtime_activation":
        raise ValueError("Unexpected manifest status; refusing security audit.")
    if preview.get("status") != "test_only_preview_unscored_practice_not_database_import":
        raise ValueError("Preview is not explicitly an unscored test-only preview; refusing security audit.")

    banks = []
    for course in manifest.get("courses", []):
        for lesson in course.get("lessons", []):
            path = (root / lesson["assessmentFile"]).resolve()
            if root.resolve() not in path.parents:
                raise ValueError("Practice bank path escaped repository root.")
            data = json.loads(path.read_text(encoding="utf-8"))
            counts = validate_assessment(data, path)
            banks.append({"path": lesson["assessmentFile"], **counts})

    preview_lessons = preview.get("lessons", [])
    if len(banks) != 49 or len(preview_lessons) != 49:
        raise ValueError("Expected exactly 49 practice banks and 49 learner previews.")
    html_leaks = []
    for lesson in preview_lessons:
        fragment = lesson.get("content_html", "")
        if not isinstance(fragment, str):
            raise ValueError("Preview content_html must be a string.")
        if any(token in fragment for token in ('"correctOption"', '"questions"', '"explanation"', "gradingExplanation")):
            html_leaks.append(lesson.get("candidateLessonKey", "unknown"))
    if html_leaks:
        raise ValueError("Practice-bank structure leaked into learner HTML: " + ", ".join(html_leaks))

    question_total = sum(item["questionCount"] for item in banks)
    report = {
        "schemaVersion": 1,
        "status": "current_practice_banks_key_free_historical_exposure_remains",
        "publicRepositoryPracticeFiles": len(banks),
        "practiceQuestionCount": question_total,
        "answerKeyFieldsInCurrentPracticeBanks": 0,
        "gradingExplanationFieldsInCurrentPracticeBanks": 0,
        "currentPracticeBanksContainAnswerKeys": False,
        "currentPracticeBanksContainGradingMaterial": False,
        "learnerHtmlAnswerKeyStructureLeaks": html_leaks,
        "learnerHtmlAnswerKeyStructureLeakCount": 0,
        "knownPublicTeacherResearchKeyDraftCount": 9,
        "publicTeacherResearchKeyExposure": "present_on_open_public_PR_144_branch",
        "relatedPublicPR": 144,
        "historicalAnswerKeyExposure": "known_compromised_public_git_history",
        "scoredQuizSafeToDeploy": False,
        "assessmentRuntime": "not_integrated",
        "requiredBeforeScoredQuiz": [
            "Do not reuse the retired question wording or options in scored assessments; their answer keys were publicly exposed in earlier Git commits.",
            "Author fresh question wording and fresh option sets grounded in reviewed lesson content.",
            "Keep new answer keys and grading explanations in server-only storage, never public Git, static JSON, HTML, JavaScript, or build artifacts.",
            "Implement server-authoritative scoring with verified user identity, enrollment checks, and restricted result writes.",
            "Preserve or privately archive the nine teacher/research key drafts on open public PR #144 before any later removal from public refs.",
        ],
        "limitations": [
            "This audit checks the current 49 public practice JSON files and the generated learner HTML preview.",
            "It does not purge Git history, clean the nine research drafts on PR #144, deploy anything, or activate scoring.",
            "A zero-key current practice bank does not reverse historical exposure; scored use remains blocked.",
        ],
    }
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
    print(json.dumps({key: report[key] for key in (
        "status", "publicRepositoryPracticeFiles", "practiceQuestionCount",
        "answerKeyFieldsInCurrentPracticeBanks", "gradingExplanationFieldsInCurrentPracticeBanks",
        "knownPublicTeacherResearchKeyDraftCount", "publicTeacherResearchKeyExposure",
        "historicalAnswerKeyExposure", "learnerHtmlAnswerKeyStructureLeakCount", "scoredQuizSafeToDeploy"
    )}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
