#!/usr/bin/env python3
"""Verify public Laki assessment JSON retirement and source-only learner previews.

This audit checks the current repository tree and generated learner HTML. It does
not purge or prove the absence of answer keys in historical Git commits.
"""
from __future__ import annotations
import argparse
import html
import json
import re
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))
from sanitize_laki_learner_drafts import (  # noqa: E402
    PUBLIC_KEY_MARKERS,
    ASSESSMENT_KEY_VALUE_MARKERS,
)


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
    source_key_pattern = re.compile(
        r"(?i)\b(?:correctOption|answer[\s_-]*key|correct[\s_-]*answer|right[\s_-]*answer)\b"
        r"|کلیلی\s*وەڵام|وەڵامی\s*ڕاست|پاسخ\s*صحیح|گزینه\s*صحیح"
    )
    source_leaks = []
    archive_key_leaks = []
    public_sources = set()
    for course in manifest.get("courses", []):
        for lesson in course.get("lessons", []):
            if "assessmentFile" in lesson:
                raise ValueError("Public manifest still links an assessment file.")
            source_name = lesson.get("sourceFile")
            if not isinstance(source_name, str) or not source_name:
                raise ValueError("Every public lesson must identify its Markdown source file.")
            source_path = (root / source_name).resolve()
            if root.resolve() not in source_path.parents or not source_path.is_file():
                raise ValueError(f"Public lesson source is missing or escapes repository root: {source_name}")
            public_sources.add(source_path)
    learner_draft_dir = root / "laki/learner-drafts"
    if learner_draft_dir.is_dir():
        public_sources.update(learner_draft_dir.glob("*.md"))
    for source_path in sorted(public_sources):
        source_text = source_path.read_text(encoding="utf-8")
        if source_key_pattern.search(source_text) or ASSESSMENT_KEY_VALUE_MARKERS.search(source_text):
            source_leaks.append(str(source_path.relative_to(root)))
    archive_dir = root / "laki/archive"
    if archive_dir.is_dir():
        for archive_path in sorted(archive_dir.glob("*.md")):
            archive_text = archive_path.read_text(encoding="utf-8")
            if ASSESSMENT_KEY_VALUE_MARKERS.search(archive_text):
                archive_key_leaks.append(str(archive_path.relative_to(root)))
    if source_leaks or archive_key_leaks:
        details = source_leaks + archive_key_leaks
        raise ValueError("Answer-key values remain in public learner/archive Markdown: " + ", ".join(details))
    lessons = preview.get("lessons", [])
    if len(lessons) != 49:
        raise ValueError(f"Expected 49 learner previews, found {len(lessons)}.")
    leaks = []
    text_leaks = []
    for lesson in lessons:
        fragment = lesson.get("content_html", "")
        if not isinstance(fragment, str):
            raise ValueError("Preview content_html must be a string.")
        lesson_key = lesson.get("candidateLessonKey", "unknown")
        if any(token in fragment for token in ("correctOption", '"questions"', '"explanation"')):
            leaks.append(lesson_key)
        visible_text = html.unescape(re.sub(r"<[^>]*>", "\\n", fragment))
        marker_lines = [line.strip() for line in visible_text.splitlines() if PUBLIC_KEY_MARKERS.search(line)]
        if marker_lines:
            text_leaks.append(lesson_key)
    if leaks or text_leaks:
        raise ValueError("Answer-key structure/text leaked into learner HTML: " + ", ".join(leaks + text_leaks))
    return {
        "schemaVersion": 1,
        "status": "public_assessment_sources_retired_historical_git_exposure_remains",
        "publicRepositoryAssessmentFiles": 0,
        "learnerPreviewCount": len(lessons),
        "learnerHtmlAnswerKeyStructureLeakCount": 0,
        "learnerHtmlAnswerKeyTextLeakCount": 0,
        "publicSourceContainsAnswerKeys": False,
        "publicSourceAnswerKeyMarkerCount": 0,
        "historicalGitExposure": "not_purged_or_verified",
        "scoredQuizSafeToDeploy": False,
        "assessmentRuntime": "disabled_public_keys_retired_server_scoring_not_implemented",
        "limitations": [
            "This audit checks the current repository tree, learner Markdown sources, public archive Markdown, and generated learner HTML only.",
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
        "learnerHtmlAnswerKeyStructureLeakCount", "learnerHtmlAnswerKeyTextLeakCount",
        "historicalGitExposure", "scoredQuizSafeToDeploy"
    )}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
