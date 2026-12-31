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
        "Lesson 1 — Sound, letter, phoneme, grapheme",
        "Lesson 2 — Harsin vowel system",
        "Lesson 3 — Harsin consonant system",
        "Lesson 4 — Syllable structure",
        "Lesson 5 — Short /i/ deletion",
        "Lesson 6 — Vowel coalescence",
        "Lesson 7 — /n/ insertion/retention",
        "Lesson 8 — Stress",
        "Lesson 9 — /t/ and /a/ in imperative/clitic contexts",
        "māɫ/māl",
        "does not constitute a complete introductory Laki orthography course",
        "does not certify",
    ]
    for phrase in required:
        assert phrase in audit, f"course 1 evidence audit missing boundary or lesson: {phrase}"
    print("Course 1 evidence audit: nine lesson scopes, unresolved source-form discrepancy, and release limits recorded.")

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
    print("Laki reader/catalog static regression checks passed.")

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        sys.exit(1)
