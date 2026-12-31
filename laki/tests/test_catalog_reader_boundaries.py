#!/usr/bin/env python3
"""Static regression checks for the Laki course catalog and reader boundaries."""
from html.parser import HTMLParser
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[2]

class CourseLinks(HTMLParser):
    def __init__(self, course):
        super().__init__()
        self.course = str(course)
        self.stack = []
        self.sections = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("ol", "ul"):
            self.stack.append(tag)
            self.current = []
            self.sections.append(self.current)
        elif tag == "a" and self.current is not None:
            href = attrs.get("href", "")
            match = re.search(r"laki/reader\.html\?course=(\d)&file=([^&\"]+)", href)
            if match and match.group(1) == self.course:
                from urllib.parse import unquote
                self.current.append(unquote(match.group(2)))

    def handle_endtag(self, tag):
        if tag in ("ol", "ul") and self.stack:
            self.stack.pop()
            self.current = None

def check_course(course, expected_sections, manifest):
    page = ROOT / f"laki-course-{course}.html"
    parser = CourseLinks(course)
    parser.feed(page.read_text(encoding="utf-8"))
    sections = [items for items in parser.sections if items]
    counts = [len(items) for items in sections]
    assert counts == expected_sections, f"course {course}: expected {expected_sections}, got {counts}"
    listed = [name for items in sections for name in items]
    assert len(listed) == len(set(listed)), f"course {course}: duplicate reader links"
    for name in listed:
        source = ROOT / "laki" / "learner-drafts" / name
        assert source.is_file(), f"course {course}: missing learner draft {name}"
    course_entry = next(c for c in manifest["courses"] if c["courseKey"] == f"laki-course-{course}")
    manifest_names = [Path(item["sourceFile"]).name for item in course_entry["lessons"]]
    assert len(manifest_names) == expected_sections[0], f"course {course}: manifest count mismatch"
    assert set(manifest_names).issubset(set(sections[0])), f"course {course}: manifest lesson missing from first catalog section"
    print(f"course {course}: section counts {counts}; {len(listed)} linked files exist")

def check_runtime_inventory(manifest):
    candidate = json.loads((ROOT / "laki/runtime-integration-candidate.json").read_text(encoding="utf-8"))
    assert manifest["status"] == "content_inventory_only_not_runtime_activation"
    assert candidate["status"] == "proposal_only_not_active"
    assert candidate["runtimeContract"]["assessmentRuntime"] == "disabled_public_keys_retired_server_scoring_not_implemented"
    expected = {1: 9, 2: 40}
    for number, count in expected.items():
        key = f"laki-course-{number}"
        entry = next(c for c in manifest["courses"] if c["courseKey"] == key)
        proposal = next(c for c in candidate["courses"] if c["courseKey"] == key)
        assert entry["runtimeCourseId"] is None, f"{key}: runtime course ID must remain unset before activation"
        assert entry["numberedLessonCount"] == count
        assert len(entry["lessons"]) == count
        assert proposal["candidateCourseId"] == key
        assert proposal["lessonCount"] == count
        assert proposal["publicationGate"], f"{key}: publication gate missing"
        for index, lesson in enumerate(entry["lessons"], 1):
            assert lesson["number"] == index, f"{key}: numbered lesson sequence has a gap"
            assert lesson["runtimeCourseId"] is None and lesson["runtimeLessonKey"] is None, f"{key}: runtime key unexpectedly populated"
            assert lesson["publicationState"] == "public_sorani_draft", f"{key}: unexpected publication state"
            source = ROOT / lesson["sourceFile"]
            assert source.is_file(), f"{key}: manifest source missing: {source}"
            learner_text = source.read_text(encoding="utf-8")
            closing_signature = "گردەکۆ و کۆکردنەوە: سابیر ژاکاو"
            assert learner_text.count(closing_signature) == 1, (
                f"{key} lesson {index}: expected exactly one closing signature, "
                f"got {learner_text.count(closing_signature)}"
            )
        for relative in entry.get("supplementaryResources", []):
            assert (ROOT / relative).is_file(), f"{key}: supplementary source missing: {relative}"
    print("Laki runtime inventory: 49 numbered sources, proposal-only IDs, all source files present; assessments disabled.")

def check_public_course_disclosures():
    course1 = (ROOT / "laki-course-1.html").read_text(encoding="utf-8")
    course2 = (ROOT / "laki-course-2.html").read_text(encoding="utf-8")
    required_course1 = [
        "٩ وانەی ژمارەدار",
        "سیلابسی تەواوی",
        "هەرسین",
        "نمرەدان چالاک نییە",
        "پێشنیار و ڕێنماییی پرۆژەیی",
    ]
    for phrase in required_course1:
        assert phrase in course1, f"course 1 public scope disclosure missing: {phrase}"
    required_course2 = [
        "٢٤ بابەتی پێشنیارکراو",
        "٤٠ ڕەشنووسی ئێستا",
        "٣٥–٧٧",
        "ژمارەی فەرمی",
        "نمرەدان چالاک نییە",
    ]
    for phrase in required_course2:
        assert phrase in course2, f"course 2 public scope disclosure missing: {phrase}"
    print("Public course pages: syllabus limits, dialect scope, draft/history distinction, and disabled scoring disclosures present.")


def check_course1_evidence_audit():
    audit_path = ROOT / "laki/archive/Course1_Nine_Lessons_Source_Locator_and_Evidence_Audit_2026-12-31.md"
    assert audit_path.is_file(), "course 1 source/evidence audit archive missing"
    audit = audit_path.read_text(encoding="utf-8")
    required = [
        "1 — Sound, letter, phoneme, grapheme",
        "2 — Harsin vowel system",
        "3 — Harsin consonant system",
        "4 — Syllable structure",
        "5 — Short /i/ deletion",
        "6 — Vowel coalescence",
        "7 — /n/ insertion/retention",
        "8 — Stress",
        "9 — /t/ and /a/ in imperative/clitic contexts",
        "`māl` and `siɫm`",
        "They do **not** constitute a complete introductory Laki orthography course.",
        "does not certify",
        "printed Table 4 image was checked",
        "printed p.63 image and text layer both support `qwi.rān.xwan`",
    ]
    for phrase in required:
        assert phrase in audit, f"course 1 evidence audit missing boundary or lesson: {phrase}"
    print("Course 1 evidence audit: nine lesson scopes, reconciled printed source forms, and release limits recorded.")

def check_course1_lesson04_printed_example():
    lesson = ROOT / "laki/learner-drafts/Course1_Lesson04_Harsin_Syllable_Structure_Learner_Draft_2026-12-21.md"
    source = lesson.read_text(encoding="utf-8")
    assert "کام فۆرم لە وێنەی چاپکراوی لاپەڕەی 63" in source
    assert "ب) `gwi.rān.xwan`" in source
    assert "فۆرمی `qwi.rān.xwan` لە text layer دەردەکەوێت" not in source
    archive = ROOT / "laki/archive/Course1_Lesson04_Syllable_Source_TextLayer_Crosscheck_2026-12-29.md"
    evidence = archive.read_text(encoding="utf-8")
    assert "فۆرمی چاپکراو بە ڕوونی `qwi.rān.xwan`" in evidence
    assert "دەقی text layer کە `qwi.rān.xwan` دەردەخات" in evidence
    assert "`māl` و `siɫm` پارێزراون" in evidence
    print("Course 1 lesson 04: printed p.63 example qwi.rān.xwan and Table 6 forms are source-checked and guarded.")


def check_course1_lesson08_09_printed_image_checks():
    audit = (ROOT / "laki/archive/Course1_Nine_Lessons_Source_Locator_and_Evidence_Audit_2026-12-31.md").read_text(encoding="utf-8")
    lesson8 = (ROOT / "laki/learner-drafts/Course1_Lesson08_Harsin_Stress_Learner_Draft_2026-12-21.md").read_text(encoding="utf-8")
    lesson9 = (ROOT / "laki/learner-drafts/Course1_Lesson09_Harsin_T_in_Imperative_Learner_Draft_2026-12-21.md").read_text(encoding="utf-8")
    assert "## Lesson 8 printed-page image check" in audit
    assert "## Lesson 9 printed-page image check" in audit
    assert "No WAV listening or speaker approval is claimed." in audit
    assert "پشکنینی وێنەی چاپکراو" in lesson8
    assert "[5:21]" in lesson8 and "[6:147]" in lesson8
    assert "پشکنینی وێنەی چاپکراو" in lesson9
    assert "[2:16]" in lesson9 and "`EU?`" in lesson9
    assert lesson8.count("گردەکۆ و کۆکردنەوە: سابیر ژاکاو") == 1
    assert lesson9.count("گردەکۆ و کۆکردنەوە: سابیر ژاکاو") == 1
    print("Course 1 lessons 08–09: printed-image evidence notes and explicit audio limits are present.")


def check_course1_supplementary_draft_quality():
    relative_paths = [
        "laki/learner-drafts/Course1_Intro_Language_Variety_and_Research_Method_Learner_Draft_2026-12-22.md",
        "laki/learner-drafts/Course1_Writing_Systems_and_Avasin_Project_Orthography_Learner_Draft_2026-12-22.md",
        "laki/learner-drafts/Course1_Proposed_Topic06_Grapheme_Evidence_and_Inventory_Method_Learner_Draft_2026-12-23.md",
        "laki/learner-drafts/Course1_Proposed_Topic15_Sound_Writing_Correspondence_Evidence_Learner_Draft_2026-12-23.md",
        "laki/learner-drafts/Course1_Morphological_Boundaries_Hyphen_Clitic_Equals_Harsini_Learner_Draft_2026-12-22.md",
        "laki/learner-drafts/Course1_Word_Boundaries_Spacing_and_Half_Space_Avasin_Draft_2026-12-22.md",
        "laki/learner-drafts/Course1_Punctuation_and_Editorial_Conventions_Avasin_Learner_Draft_2026-12-22.md",
        "laki/learner-drafts/Course1_Proposed_Topic20_Compounds_and_Nominal_Structure_Evidence_Learner_Draft_2026-12-23.md",
        "laki/learner-drafts/Course1_Text_Composition_Revision_and_Editorial_Checklist_Avasin_Learner_Draft_2026-12-22.md",
        "laki/learner-drafts/Course1_Proposed_Topic24_Evidence_Based_Reading_and_Writing_Laki_Examples_Learner_Draft_2026-12-23.md",
        "laki/learner-drafts/Course1_Proposed_Topic25_Final_Capstone_Evidence_Based_Laki_Writing_Learner_Draft_2026-12-23.md",
    ]
    signature = "گردەکۆ و کۆکردنەوە: سابیر ژاکاو"
    for relative in relative_paths:
        path = ROOT / relative
        assert path.is_file(), f"supplementary draft missing: {relative}"
        content = path.read_text(encoding="utf-8")
        assert content.count(signature) == 1, f"{relative}: closing signature must occur exactly once"
        assert content.rstrip().endswith(signature), f"{relative}: closing signature must be the final line"
        assert any(line.startswith("#") and "سەرچاوە" in line for line in content.splitlines()), f"{relative}: source section missing"
        assert "ڕەشنووسی" in content or "مۆدیولی" in content, f"{relative}: learner draft/module status is not explicit"
    print("Course 1 supplementary pathway: all 11 drafts exist, retain draft/module status, cite a source section, and end with exactly one closing signature.")


def check_course1_learning_path():
    page = (ROOT / "laki-course-1.html").read_text(encoding="utf-8")
    assert 'id="course1-learning-path"' in page, "Course 1 learner pathway section missing"
    for phase in ["قۆناغی ١", "قۆناغی ٢", "قۆناغی ٣", "قۆناغی ٤", "قۆناغی ٥"]:
        assert phase in page, f"Course 1 pathway phase missing: {phase}"
    linked_files = re.findall(r'laki/reader\.html\?course=1&amp;file=([^"&]+)', page)
    if not linked_files:
        linked_files = re.findall(r'laki/reader\.html\?course=1&file=([^"&]+)', page)
    unique_files = set(linked_files)
    assert len(unique_files) == 20, f"expected 20 unique course 1 reader links, got {len(unique_files)}"
    for filename in unique_files:
        source = ROOT / "laki/learner-drafts" / filename
        assert source.is_file(), f"Course 1 pathway link target missing: {filename}"
    assert "ژمارەی فەرمیی وانە دروست ناکات" in page, "pathway must not imply official lesson numbering"
    print("Course 1 learner pathway: five phases, 20 unique reader links, all targets exist; proposal numbering is disclosed.")

def main():
    manifest = json.loads((ROOT / "laki/course-content-manifest.json").read_text(encoding="utf-8"))
    reader = (ROOT / "laki/reader.html").read_text(encoding="utf-8")
    assert 'current.anchor.closest("ol,ul")' in reader, "reader navigation is not scoped to the current list"
    assert "file not listed in its section" in reader, "reader section membership guard missing"
    assert 'DOMPurify.sanitize' in reader, "reader sanitizer missing"
    assert "تاقیکردنەوەی نمرەدار" in reader, "assessment retirement notice missing"
    check_course(1, [9, 11], manifest)
    check_course(2, [40, 5], manifest)
    check_runtime_inventory(manifest)
    check_public_course_disclosures()
    check_course1_evidence_audit()
    check_course1_lesson04_printed_example()
    check_course1_lesson08_09_printed_image_checks()
    check_course1_supplementary_draft_quality()
    check_course1_learning_path()
    print("Laki reader/catalog static regression checks passed.")

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
