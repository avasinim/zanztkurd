#!/usr/bin/env python3
"""Verify public Laki assessment JSON retirement and source-only learner previews.

This audit checks the current repository tree and generated learner HTML. It does
not purge or prove the absence of answer keys in historical Git commits.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path


def audit(root: Path, preview_path: Path) -> dict:
    manifest = json.loads((root / "laki/course-content-manifest.json").read_text(encoding="utf-8"))
    preview = json.loads(preview_path.read_text(encoding="utf-8"))
    if manifest.get("status") != "content_inventory_only_not_runtime_activation":
        raise ValueError("Unexpected manifest status; refusing security audit.")
    if preview.get("status") != "test_only_preview_not_database_import":
        raise ValueError("Preview is not explicitly test-only; refusing security audit.")
    assessment_dir = root / "laki/assessments"
    public_assessments = list(assessment_dir.rglob("*.json")) if assessment_dir.exists() else []
    if public_assessments:
        raise ValueError(f"Public assessment JSON remains in the repository: {len(public_assessments)} file(s).")
    for course in manifest.get("courses", []):
        for lesson in course.get("lessons", []):
            if "assessmentFile" in lesson:
                raise ValueError("Public manifest still links an assessment file.")
    lessons = preview.get("lessons", [])
    if len(lessons) != 49:
        raise ValueError(f"Expected 49 learner previews, found {len(lessons)}.")
    leaks = []
    for lesson in lessons:
        fragment = lesson.get("content_html", "")
        if not isinstance(fragment, str):
            raise ValueError("Preview content_html must be a string.")
        if any(token in fragment for token in ("correctOption", '"questions"', '"explanation"')):
            leaks.append(lesson.get("candidateLessonKey", "unknown"))
    if leaks:
        raise ValueError("Answer-key structure leaked into learner HTML: " + ", ".join(leaks))
    return {
        "schemaVersion": 1,
        "status": "public_assessment_sources_retired_historical_git_exposure_remains",
        "publicRepositoryAssessmentFiles": 0,
        "learnerPreviewCount": len(lessons),
        "learnerHtmlAnswerKeyStructureLeakCount": 0,
        "publicSourceContainsAnswerKeys": False,
        "historicalGitExposure": "not_purged_or_verified",
        "scoredQuizSafeToDeploy": False,
        "assessmentRuntime": "disabled_public_keys_retired_server_scoring_not_implemented",
        "limitations": [
            "This audit checks the current repository tree and generated learner HTML only.",
            "Previously committed answer keys may remain accessible in Git history, forks, caches, or clones.",
            "This audit does not implement server-side scoring or authorize scored quiz activation."
        ]
    }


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
        "status", "publicRepositoryAssessmentFiles", "learnerPreviewCount",
        "learnerHtmlAnswerKeyStructureLeakCount", "historicalGitExposure",
        "scoredQuizSafeToDeploy"
    )}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
