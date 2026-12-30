#!/usr/bin/env python3
"""Source-level checks for the unpublished Avasin Laki pathway integration."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


FORBIDDEN_ASSESSMENT_FIELDS = {"correctOption", "explanation", "answerKey", "correctAnswer", "gradingExplanation"}


def has_forbidden_assessment_fields(value) -> bool:
    if isinstance(value, dict):
        return any(key in FORBIDDEN_ASSESSMENT_FIELDS or has_forbidden_assessment_fields(item) for key, item in value.items())
    if isinstance(value, list):
        return any(has_forbidden_assessment_fields(item) for item in value)
    return False


def local_targets(page: Path, html: str):
    for match in re.finditer(r"""\b(?:href|src)\s*=\s*["']([^"'<>]+)["']""", html, re.I):
        raw = match.group(1).strip()
        parsed = urlsplit(raw)
        if not raw or raw.startswith("#") or parsed.scheme or parsed.netloc:
            continue
        path = unquote(parsed.path)
        if not path:
            continue
        yield raw, (page.parent / path).resolve()


def main() -> int:
    errors: list[str] = []
    learning_path = ROOT / "learning.html"
    catalog_path = ROOT / "lessons" / "catalog.html"
    landing_path = ROOT / "laki.html"
    course1_path = ROOT / "laki-course-1.html"
    course2_path = ROOT / "laki-course-2.html"
    reader_path = ROOT / "laki" / "reader.html"
    index_path = ROOT / "lessons" / "index.json"
    sitemap_path = ROOT / "sitemap.xml"

    required = [learning_path, catalog_path, landing_path, course1_path, course2_path, reader_path, index_path, sitemap_path]
    for path in required:
        if not path.is_file():
            fail(errors, f"Required integration file is missing: {path.relative_to(ROOT)}")
    if errors:
        print("\n".join(f"ERROR: {item}" for item in errors))
        return 1

    learning = learning_path.read_text(encoding="utf-8")
    catalog = catalog_path.read_text(encoding="utf-8")
    landing = landing_path.read_text(encoding="utf-8")
    course1 = course1_path.read_text(encoding="utf-8")
    course2 = course2_path.read_text(encoding="utf-8")
    reader = reader_path.read_text(encoding="utf-8")

    if not re.search(r'data-learning-choice=["\']laki["\']', learning):
        fail(errors, "learning.html is missing the South Ring Laki choice")
    if not re.search(
        r'if\s*\(\s*choice\s*===\s*["\']laki["\']\s*\)\s*'
        r'\{\s*window\.location\.href\s*=\s*["\']laki\.html["\']\s*;',
        learning,
    ):
        fail(errors, "The South Ring Laki choice does not navigate directly to laki.html")

    if not re.search(r'data-language=["\']laki["\']', catalog):
        fail(errors, "lessons/catalog.html is missing the Laki language choice")
    if not re.search(
        r'if\s*\(\s*language\s*===\s*["\']laki["\']\s*\)\s*'
        r'\{\s*window\.location\.href\s*=\s*["\']\.\./laki\.html["\']\s*;',
        catalog,
    ):
        fail(errors, "The lesson catalog Laki choice does not navigate to ../laki.html")

    if not re.search(r'<html\b[^>]*\blang=["\']ckb["\'][^>]*\bdir=["\']rtl["\']', landing, re.I):
        fail(errors, "laki.html must declare its current Kurdish RTL interface metadata")
    if 'https://avasinim.github.io/zanztkurd/laki.html' not in landing:
        fail(errors, "laki.html is missing its canonical URL")
    if "دەقی فێرخواز بە سۆرانی بڵاوکراونەتەوە" not in landing:
        fail(errors, "The Laki landing page must disclose that Sorani learner drafts are published")
    course1_scope_notice = (
        "٩ وانەی ژمارەدار کە لەم پەڕەیەدا بڵاوکراونەتەوە",
        "سیلابسی تەواوی «ڕێنووسی سەرەتایی لەکی» پێک ناهێنن",
    )
    if any(fragment not in course1 for fragment in course1_scope_notice):
        fail(errors, "Course 1 must disclose that its nine numbered phonology drafts do not constitute a complete basic-orthography syllabus")
    for title in ("ڕێنووسی سەرەتایی لەکی", "ڕێزمان و مۆرفۆلۆجی لەکی"):
        if title not in landing:
            fail(errors, f"Canonical Laki course title is missing: {title}")
    for href in ("laki-course-1.html", "laki-course-2.html"):
        if f'href="{href}"' not in landing:
            fail(errors, f"The Laki landing page is missing its public course preview link: {href}")
    for path, html, canonical, title in (
        (course1_path, course1, "https://avasinim.github.io/zanztkurd/laki-course-1.html", "ڕێنووسی سەرەتایی لەکی"),
        (course2_path, course2, "https://avasinim.github.io/zanztkurd/laki-course-2.html", "ڕێزمان و مۆرفۆلۆجی لەکی"),
    ):
        if canonical not in html:
            fail(errors, f"{path.name} is missing its canonical URL")
        if title not in html:
            fail(errors, f"{path.name} is missing its canonical course title")
        if "دەقی وانەی فێرخواز بە سۆرانی بڵاوکراوەتەوە" not in html:
            fail(errors, f"{path.name} must disclose that Sorani learner lesson drafts are published")
        if 'lang="ckb"' not in html or 'dir="rtl"' not in html:
            fail(errors, f"{path.name} must declare the Kurdish RTL interface metadata")
    if not re.search(r'٢٤ بابەتی پێشنیارکراو', landing) or not re.search(r'ژمارەی کۆرسی فەرمی نین', landing):
        fail(errors, "The Course 2 outline and supplementary 671–695 strand must be distinguished from canonical lesson numbering")

    for required_reader_feature in (
        "lang=\"ckb\"", "dir=\"rtl\"", "marked@15.0.7", "dompurify@3.2.4",
        "DOMPurify.sanitize",
        "raw.githubusercontent.com/avasinim/zanztkurd/main/laki/learner-drafts/",
        "reader.html?course=",
        "Proposed_[A-Za-z0-9_-]+",
    ):
        if required_reader_feature not in reader:
            fail(errors, f"The Laki public reader is missing required feature: {required_reader_feature}")

    if "function showAssessmentNotice()" not in reader or "تاقیکردنەوەی نمرەدار" not in reader:
        fail(errors, "The Laki reader must disclose that scored assessment is temporarily disabled pending trusted server-side scoring")
    if "loadAssessment()" in reader or "correctOption" in reader or "raw.githubusercontent.com/avasinim/zanztkurd/main/laki/assessments/" in reader:
        fail(errors, "The public Laki reader must not fetch answer keys or grade assessments in the browser")
    assessment_dir = ROOT / "laki" / "assessments"
    expected_assessments = {
        "Course1_Lesson02_Harsin_Vowel_System_Learner_Draft_2026-12-21.json": "Course1_Lesson02_Harsin_Vowel_System_Learner_Draft_2026-12-21.md",
        "Course1_Lesson03_Harsin_Consonant_System_Learner_Draft_2026-12-21.json": "Course1_Lesson03_Harsin_Consonant_System_Learner_Draft_2026-12-21.md",
        "Course1_Lesson04_Harsin_Syllable_Structure_Learner_Draft_2026-12-21.json": "Course1_Lesson04_Harsin_Syllable_Structure_Learner_Draft_2026-12-21.md",
        "Course1_Lesson05_Harsin_Short_I_Deletion_Learner_Draft_2026-12-21.json": "Course1_Lesson05_Harsin_Short_I_Deletion_Learner_Draft_2026-12-21.md",
        "Course1_Lesson06_Harsin_Vowel_Coalescence_Learner_Draft_2026-12-21.json": "Course1_Lesson06_Harsin_Vowel_Coalescence_Learner_Draft_2026-12-21.md",
        "Course1_Lesson07_Harsin_N_Insertion_Retention_Learner_Draft_2026-12-21.json": "Course1_Lesson07_Harsin_N_Insertion_Retention_Learner_Draft_2026-12-21.md",
        "Course1_Lesson08_Harsin_Stress_Learner_Draft_2026-12-21.json": "Course1_Lesson08_Harsin_Stress_Learner_Draft_2026-12-21.md",
        "Course1_Lesson09_Harsin_T_in_Imperative_Learner_Draft_2026-12-21.json": "Course1_Lesson09_Harsin_T_in_Imperative_Learner_Draft_2026-12-21.md",
        "Course1_Lesson01_Sound_Letter_Phoneme_Learner_Draft_2026-12-21.json": "Course1_Lesson01_Sound_Letter_Phoneme_Learner_Draft_2026-12-21.md",
        "Course2_Lesson01_Word_Formation_Intro_Learner_Draft_2026-12-21.json": "Course2_Lesson01_Word_Formation_Intro_Learner_Draft_2026-12-21.md",
        "Course2_Lesson02_Harsini_Nouns_Noun_Phrase_Ezafe_Learner_Draft_2026-12-21.json": "Course2_Lesson02_Harsini_Nouns_Noun_Phrase_Ezafe_Learner_Draft_2026-12-21.md",
        "Course2_Lesson03_Harsini_Adpositions_Learner_Draft_2026-12-21.json": "Course2_Lesson03_Harsini_Adpositions_Learner_Draft_2026-12-21.md",
        "Course2_Lesson04_Harsini_Conjunctions_Learner_Draft_2026-12-21.json": "Course2_Lesson04_Harsini_Conjunctions_Learner_Draft_2026-12-21.md",
        "Course2_Lesson05_Harsini_Independent_and_Bound_Personal_Pronouns_Learner_Draft_2026-12-21.json": "Course2_Lesson05_Harsini_Independent_and_Bound_Personal_Pronouns_Learner_Draft_2026-12-21.md",
        "Course2_Lesson06_Harsini_Demonstrative_Adjectives_and_Pronouns_Learner_Draft_2026-12-21.json": "Course2_Lesson06_Harsini_Demonstrative_Adjectives_and_Pronouns_Learner_Draft_2026-12-21.md",
        "Course2_Lesson07_Harsini_Interrogatives_Learner_Draft_2026-12-21.json": "Course2_Lesson07_Harsini_Interrogatives_Learner_Draft_2026-12-21.md",
        "Course2_Lesson08_Harsini_Adverbs_Learner_Draft_2026-12-21.json": "Course2_Lesson08_Harsini_Adverbs_Learner_Draft_2026-12-21.md",
        "Course2_Lesson09_Harsini_Adjectives_Comparison_Learner_Draft_2026-12-21.json": "Course2_Lesson09_Harsini_Adjectives_Comparison_Learner_Draft_2026-12-21.md",
        "Course2_Lesson10_Harsini_Cardinal_Ordinal_Numerals_Learner_Draft_2026-12-21.json": "Course2_Lesson10_Harsini_Cardinal_Ordinal_Numerals_Learner_Draft_2026-12-21.md",
        "Course2_Lesson11_Harsini_Classifiers_and_Measure_Words_Learner_Draft_2026-12-21.json": "Course2_Lesson11_Harsini_Classifiers_and_Measure_Words_Learner_Draft_2026-12-21.md",
        "Course2_Lesson12_Harsini_Indefinite_Pronouns_and_Adjectives_Learner_Draft_2026-12-21.json": "Course2_Lesson12_Harsini_Indefinite_Pronouns_and_Adjectives_Learner_Draft_2026-12-21.md",
        "Course2_Lesson13_Harsini_Causative_and_Transitivizing_Verbs_Learner_Draft_2026-12-21.json": "Course2_Lesson13_Harsini_Causative_and_Transitivizing_Verbs_Learner_Draft_2026-12-21.md",
        "Course2_Lesson14_Harsini_Complex_Verbs_Light_Verbs_and_Particles_Learner_Draft_2026-12-21.json": "Course2_Lesson14_Harsini_Complex_Verbs_Light_Verbs_and_Particles_Learner_Draft_2026-12-21.md",
        "Course2_Lesson15_Harsini_Present_Clitic_Copula_Learner_Draft_2026-12-21.json": "Course2_Lesson15_Harsini_Present_Clitic_Copula_Learner_Draft_2026-12-21.md",
        "Course2_Lesson16_Harsini_Discourse_Particles_and_Additive_Clitic_Learner_Draft_2026-12-21.json": "Course2_Lesson16_Harsini_Discourse_Particles_and_Additive_Clitic_Learner_Draft_2026-12-21.md",
        "Course2_Lesson17_Harsini_Personal_Endings_Learner_Draft_2026-12-21.json": "Course2_Lesson17_Harsini_Personal_Endings_Learner_Draft_2026-12-21.md",
        "Course2_Lesson18_Harsini_Infinitive_and_Past_Participle_Learner_Draft_2026-12-21.json": "Course2_Lesson18_Harsini_Infinitive_and_Past_Participle_Learner_Draft_2026-12-21.md",
        "Course2_Lesson19_Harsini_Preterite_and_Imperfect_Learner_Draft_2026-12-21.json": "Course2_Lesson19_Harsini_Preterite_and_Imperfect_Learner_Draft_2026-12-21.md",
        "Course2_Lesson20_Harsini_Perfect_and_Pluperfect_Learner_Draft_2026-12-21.json": "Course2_Lesson20_Harsini_Perfect_and_Pluperfect_Learner_Draft_2026-12-21.md",
        "Course2_Lesson21_Harsini_Existential_Forms_Learner_Draft_2026-12-21.json": "Course2_Lesson21_Harsini_Existential_Forms_Learner_Draft_2026-12-21.md",
        "Course2_Lesson22_Harsini_Possessive_Verb_Dastin_Dir_Learner_Draft_2026-12-21.json": "Course2_Lesson22_Harsini_Possessive_Verb_Dastin_Dir_Learner_Draft_2026-12-21.md",
        "Course2_Lesson23_Harsini_Present_Indicative_Subjunctive_Imperative_Learner_Draft_2026-12-21.json": "Course2_Lesson23_Harsini_Present_Indicative_Subjunctive_Imperative_Learner_Draft_2026-12-21.md",
        "Course2_Lesson24_Harsini_Verbal_System_and_Stem_Alternations_Learner_Draft_2026-12-21.json": "Course2_Lesson24_Harsini_Verbal_System_and_Stem_Alternations_Learner_Draft_2026-12-21.md",
        "Course2_Lesson25_Harsini_Passive_Constructions_Learner_Draft_2026-12-21.json": "Course2_Lesson25_Harsini_Passive_Constructions_Learner_Draft_2026-12-21.md",
        "Course2_Lesson26_Harsini_Reflexive_and_Reciprocal_Forms_Learner_Draft_2026-12-21.json": "Course2_Lesson26_Harsini_Reflexive_and_Reciprocal_Forms_Learner_Draft_2026-12-21.md",
        "Course2_Lesson27_Harsini_Relative_and_Demonstrative_Particles_Learner_Draft_2026-12-21.json": "Course2_Lesson27_Harsini_Relative_and_Demonstrative_Particles_Learner_Draft_2026-12-21.md",
        "Course2_Lesson28_Harsini_Verb_Bin_Become_Learner_Draft_2026-12-21.json": "Course2_Lesson28_Harsini_Verb_Bin_Become_Learner_Draft_2026-12-21.md",
        "Course2_Lesson29_Harsini_Modal_and_Negative_Prefixes_Learner_Draft_2026-12-21.json": "Course2_Lesson29_Harsini_Modal_and_Negative_Prefixes_Learner_Draft_2026-12-21.md",
        "Course2_Lesson30_Harsini_Adjectives_Used_Adverbially_Learner_Draft_2026-12-22.json": "Course2_Lesson30_Harsini_Adjectives_Used_Adverbially_Learner_Draft_2026-12-22.md",
        "Course2_Lesson31_Harsini_Negative_Indefinites_Learner_Draft_2026-12-22.json": "Course2_Lesson31_Harsini_Negative_Indefinites_Learner_Draft_2026-12-22.md",
        "Course2_Lesson32_Harsini_Adpositional_Clitics_and_Verbal_Particles_Learner_Draft_2026-12-22.json": "Course2_Lesson32_Harsini_Adpositional_Clitics_and_Verbal_Particles_Learner_Draft_2026-12-22.md",
        "Course2_Lesson33_Harsini_Prepositions_Bound_Pronouns_Morphophonology_Learner_Draft_2026-12-22.json": "Course2_Lesson33_Harsini_Prepositions_Bound_Pronouns_Morphophonology_Learner_Draft_2026-12-22.md",
        "Course2_Lesson34_Harsini_Circumpositions_Postposed_Clitics_Learner_Draft_2026-12-22.json": "Course2_Lesson34_Harsini_Circumpositions_Postposed_Clitics_Learner_Draft_2026-12-22.md",
        "Course2_Lesson35_Harsini_Secondary_Prepositions_Arin_Varin_Learner_Draft_2026-12-22.json": "Course2_Lesson35_Harsini_Secondary_Prepositions_Arin_Varin_Learner_Draft_2026-12-22.md",
        "Course2_Lesson36_Harsini_Disjunctive_and_Negative_Paired_Conjunctions_Learner_Draft_2026-12-22.json": "Course2_Lesson36_Harsini_Disjunctive_and_Negative_Paired_Conjunctions_Learner_Draft_2026-12-22.md",
        "Course2_Lesson37_Harsini_Postverbal_Particles_Functions_Learner_Draft_2026-12-22.json": "Course2_Lesson37_Harsini_Postverbal_Particles_Functions_Learner_Draft_2026-12-22.md",
        "Course2_Lesson38_Harsini_Complex_Verbs_Light_Verb_Lexical_Alternation_Learner_Draft_2026-12-22.json": "Course2_Lesson38_Harsini_Complex_Verbs_Light_Verb_Lexical_Alternation_Learner_Draft_2026-12-22.md",
        "Course2_Lesson39_Harsini_Definite_Suffix_vs_Clitic_A_Learner_Draft_2026-12-22.json": "Course2_Lesson39_Harsini_Definite_Suffix_vs_Clitic_A_Learner_Draft_2026-12-22.md",
        "Course2_Lesson40_Harsini_Indefinite_Suffixes_E_I_IK_Learner_Draft_2026-12-22.json": "Course2_Lesson40_Harsini_Indefinite_Suffixes_E_I_IK_Learner_Draft_2026-12-22.md",
    }
    for assessment_name, expected_lesson in expected_assessments.items():
        assessment_path = assessment_dir / assessment_name
        if not assessment_path.is_file():
            fail(errors, f"Structured Laki assessment is missing: {assessment_name}")
            continue
        try:
            assessment = json.loads(assessment_path.read_text(encoding="utf-8"))
            if assessment.get("schemaVersion") != 1:
                fail(errors, f"{assessment_name}: schemaVersion must be 1")
            if assessment.get("lessonFile") != expected_lesson:
                fail(errors, f"{assessment_name}: practice bank must bind to its exact learner draft filename")
            if assessment.get("status") != "unscored_practice_only" or assessment.get("scoringEnabled") is not False:
                fail(errors, f"{assessment_name}: practice bank must be explicitly unscored")
            questions = assessment.get("questions")
            if not isinstance(questions, list) or not questions:
                fail(errors, f"{assessment_name}: expected a non-empty source-aligned quiz question list")
            else:
                seen_ids: set[str] = set()
                for number, question in enumerate(questions, start=1):
                    if not isinstance(question, dict):
                        fail(errors, f"{assessment_name}: question {number} must be an object")
                        continue
                    question_id = question.get("id")
                    options = question.get("options")
                    option_ids = [option.get("id") for option in options if isinstance(option, dict)] if isinstance(options, list) else []
                    if not question_id or question_id in seen_ids:
                        fail(errors, f"{assessment_name}: question {number} has a missing or duplicate id")
                    if question_id:
                        seen_ids.add(question_id)
                    if len(option_ids) < 2 or len(option_ids) != len(set(option_ids)):
                        fail(errors, f"{assessment_name}: question {number} needs at least two uniquely identified options")
                    if has_forbidden_assessment_fields(question):
                        fail(errors, f"{assessment_name}: question {number} exposes retired answer-key or grading fields")
                    if not isinstance(question.get("prompt"), str) or not question["prompt"].strip():
                        fail(errors, f"{assessment_name}: question {number} needs a non-empty prompt")
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            fail(errors, f"{assessment_name}: invalid JSON: {exc}")

    # Verify the explicit pre-activation inventory without registering it in the live platform.
    manifest_path = ROOT / "laki" / "course-content-manifest.json"
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest.get("schemaVersion") != 1 or manifest.get("status") != "content_inventory_only_not_runtime_activation":
            fail(errors, "Laki content manifest must remain explicitly pre-activation")
        courses = manifest.get("courses", [])
        expected = {"laki-course-1": 9, "laki-course-2": 40}
        if len(courses) != 2:
            fail(errors, "Laki content manifest must contain exactly two courses")
        for course in courses:
            key = course.get("courseKey")
            lessons = course.get("lessons", [])
            if key not in expected or len(lessons) != expected.get(key):
                fail(errors, f"{key}: numbered lesson inventory does not match the approved public draft count")
            if course.get("runtimeCourseId") is not None:
                fail(errors, f"{key}: runtime course ID must remain unset before platform integration")
            if len({item.get("sourceFile") for item in lessons}) != len(lessons):
                fail(errors, f"{key}: duplicate learner source file in numbered lesson inventory")
            numbers = [item.get("number") for item in lessons]
            if numbers != list(range(1, len(lessons) + 1)):
                fail(errors, f"{key}: lesson numbering must be contiguous and ordered")
            for item in lessons:
                for field in ("sourceFile", "assessmentFile"):
                    rel = item.get(field)
                    if rel is not None and not (ROOT / rel).is_file():
                        fail(errors, f"{key} lesson {item.get('number')}: missing {field} {rel}")
                if item.get("runtimeCourseId") is not None or item.get("runtimeLessonKey") is not None:
                    fail(errors, f"{key} lesson {item.get('number')}: runtime IDs must remain unset before integration")
                source_name = Path(item.get("sourceFile", "")).name
                expected_assessment = f"laki/assessments/{source_name[:-3]}.json"
                if item.get("assessmentFile") not in (expected_assessment, None):
                    fail(errors, f"{key} lesson {item.get('number')}: assessment filename does not match source draft")
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        fail(errors, f"The Laki content manifest is invalid: {exc}")

    # Published learner drafts are served through the dedicated public Sorani reader.
    learner_dir = ROOT / "laki" / "learner-drafts"
    course1_drafts = sorted(learner_dir.glob("Course1_*.md"))
    course2_drafts = sorted(learner_dir.glob("Course2_*.md"))
    lesson37_path = learner_dir / "Course2_Lesson37_Harsini_Postverbal_Particles_Functions_Learner_Draft_2026-12-22.md"
    if lesson37_path.is_file():
        lesson37_text = lesson37_path.read_text(encoding="utf-8")
        if "پشکنینی WAV یان پەسەندی قسەکەر مەرجی گشتیی تەواوکردن نییە" not in lesson37_text:
            fail(errors, "Course 2 Lesson 37 must keep WAV/native-speaker review outside the general completion gate")
        if "مەرجی بڵاوکردنەوە یان پەسەندی قسەکەری هارسین نییە" not in lesson37_text:
            fail(errors, "Course 2 Lesson 37 must explicitly state that further audio/speaker review is not a publication prerequisite")
        if "پشکنینی وێنەی لاپەڕەکانی ١٥٥–١٥٧، گوێگرتن لە دەنگی کۆرپەس و پەسەندکردنی قسەکەری هارسین پێویستە" in lesson37_text:
            fail(errors, "Course 2 Lesson 37 still contains a contradictory speaker-approval requirement")
    course1_archived_duplicate = "Course1_Letter_Grapheme_Sound_and_Phoneme_Learner_Draft_2026-12-22.md"
    course1_public_drafts = [p for p in course1_drafts if p.name != course1_archived_duplicate]
    course1_core = [p for p in course1_public_drafts if re.match(r"Course1_Lesson[0-9][0-9]_", p.name)]
    course2_core = [p for p in course2_drafts if re.match(r"Course2_Lesson[0-9][0-9]_", p.name)]
    if len(course1_drafts) != 21:
        fail(errors, f"Expected 21 Course 1 learner-draft files in the repository, found {len(course1_drafts)}")
    if len(course1_public_drafts) != 20:
        fail(errors, f"Expected 20 public Course 1 learner resources after excluding the archived duplicate, found {len(course1_public_drafts)}")
    if len(course1_core) != 9:
        fail(errors, f"Expected 9 published Course 1 learner lessons, found {len(course1_core)}")
    if course1_archived_duplicate in course1:
        fail(errors, "The inactive Course 1 Letter/Grapheme duplicate must not be linked from the public course page")
    if "Letter_Grapheme_Sound_and_Phoneme_" not in reader:
        fail(errors, "The public reader should document the inactive Course 1 duplicate exclusion")
    if len(course2_core) != 40:
        fail(errors, f"Expected 40 numbered Course 2 learner drafts, found {len(course2_core)}")
    if len(course2_drafts) != 45:
        fail(errors, f"Expected 45 published Course 2 learner and supplementary drafts, found {len(course2_drafts)}")
    for page_name, html, drafts in (
        ("laki-course-1.html", course1, course1_public_drafts),
        ("laki-course-2.html", course2, course2_drafts),
    ):
        for draft in drafts:
            if not draft.is_file():
                fail(errors, f"Published learner draft is missing: {draft.relative_to(ROOT)}")
                continue
            course_number = "1" if page_name == "laki-course-1.html" else "2"
            reader_url = f"laki/reader.html?course={course_number}&file={draft.name}"
            if reader_url not in html:
                fail(errors, f"{page_name} is missing a public reader link to {draft.name}")

    try:
        live_index = json.loads(index_path.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        fail(errors, f"The live lesson index is invalid JSON: {exc}")
        live_index = {}

    def walk(value):
        if isinstance(value, dict):
            yield value
            for child in value.values():
                yield from walk(child)
        elif isinstance(value, list):
            for child in value:
                yield from walk(child)

    live_entries = list(walk(live_index))
    if any(
        str(item.get(key, "")).lower().startswith("laki")
        or item.get(key) == "lki"
        for item in live_entries
        for key in ("id", "courseId", "language")
    ):
        fail(errors, "Draft Laki lessons must not be registered in the live lessons/index.json")


    # Validate a deterministic candidate runtime contract without activating it.
    candidate_path = ROOT / "laki" / "runtime-integration-candidate.json"
    try:
        candidate = json.loads(candidate_path.read_text(encoding="utf-8"))
        if candidate.get("schemaVersion") != 1 or candidate.get("status") != "proposal_only_not_active":
            fail(errors, "Laki runtime candidate must remain explicitly proposal-only")
        contract = candidate.get("runtimeContract", {})
        if contract != {
            "contentTable": "public.lesson_content",
            "contentKeyColumn": "lesson_key",
            "courseForeignKeyColumn": "course_id",
            "htmlColumn": "content_html",
            "sourceFormat": "Markdown",
            "assessmentSourceFormat": "JSON",
            "assessmentRuntime": "not_integrated_client_side_reader_only",
        }:
            fail(errors, "Laki candidate runtime content/assessment contract changed unexpectedly")
        candidate_courses = candidate.get("courses", [])
        candidate_by_key = {item.get("courseKey"): item for item in candidate_courses if isinstance(item, dict)}
        if len(candidate_courses) != 2 or set(candidate_by_key) != {"laki-course-1", "laki-course-2"}:
            fail(errors, "Candidate runtime mapping must define exactly the two Laki pathways")
        expected_counts = {"laki-course-1": 9, "laki-course-2": 40}
        generated_keys = []
        for course_key, count in expected_counts.items():
            item = candidate_by_key.get(course_key, {})
            if item.get("candidateCourseId") != course_key:
                fail(errors, f"{course_key}: candidate course ID must be stable and match the course key")
            if item.get("lessonCount") != count:
                fail(errors, f"{course_key}: candidate lesson count must be {count}")
            if item.get("lessonKeyPattern") != f"{course_key}-lesson-{{NN}}.html":
                fail(errors, f"{course_key}: candidate lesson key pattern is invalid")
            keys = [f"{course_key}-lesson-{number:02d}.html" for number in range(1, count + 1)]
            generated_keys.extend(keys)
            if any(not re.fullmatch(r"[a-z0-9-]+[.]html", key) for key in keys):
                fail(errors, f"{course_key}: generated lesson keys must be safe HTML filenames")
        if len(generated_keys) != len(set(generated_keys)):
            fail(errors, "Candidate runtime lesson keys must be globally unique")
        if candidate.get("invariants") is None or len(candidate.get("invariants", [])) < 5:
            fail(errors, "Candidate runtime contract must preserve the required non-activation and provenance invariants")
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        fail(errors, f"The Laki runtime candidate contract is missing or invalid: {exc}")

    try:
        sitemap = ET.parse(sitemap_path).getroot()
        sitemap_text = ET.tostring(sitemap, encoding="unicode")
        for url in (
            "https://avasinim.github.io/zanztkurd/laki.html",
            "https://avasinim.github.io/zanztkurd/laki-course-1.html",
            "https://avasinim.github.io/zanztkurd/laki-course-2.html",
        ):
            if url not in sitemap_text:
                fail(errors, f"A public Laki pathway URL is missing from sitemap.xml: {url}")
    except ET.ParseError as exc:
        fail(errors, f"sitemap.xml is invalid XML: {exc}")

    for page_path, html in ((landing_path, landing), (course1_path, course1), (course2_path, course2)):
        for raw, target in local_targets(page_path, html):
            if not target.is_relative_to(ROOT.resolve()):
                fail(errors, f"Local link escapes repository root: {page_path.name} -> {raw}")
            elif not target.exists():
                fail(errors, f"Broken local href/src in {page_path.name}: {raw}")

    if errors:
        print("\n".join(f"ERROR: {item}" for item in errors))
        return 1

    print(
        "OK: both Laki entry routes, both course preview pages, evidence/status disclosures, "
        "sitemap, local assets, dedicated Laki reader links, and live lesson-index separation passed."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
