#!/usr/bin/env python3
"""Validate research-source files only; this is not a student-release validator."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / "courses" / "kelhuri-grammar"
EXPECTED = [
    "lesson-01-linguistic-units.md",
    "lesson-02-noun.md",
    "lesson-03-word-formation.md",
    "lesson-04-pronouns.md",
    "lesson-05-adjectives.md",
    "lesson-06-adjective-degree.md",
    "lesson-07-morpheme-structure.md",
    "lesson-08-verb-inflection.md",
    "lesson-09-auxiliaries-modality.md",
    "lesson-10-noun-adjective-derivation.md",
    "lesson-11-compounds.md",
    "lesson-12-verbal-noun-infinitive.md",
    "lesson-13-verb-stem.md",
    "lesson-14-tense-aspect-mood.md",
    "lesson-15-transitivity.md",
    "lesson-16-imperative-negation.md",
    "lesson-17-adverbs.md",
    "lesson-18-sentence-structure.md",
    "lesson-19-sentence-types.md",
    "lesson-20-consolidation.md",
]
FORBIDDEN = ("دەرهاوێژراو", "ڕاناو", "قید", "چاوک", "واژەبەست")
LEARNER_DRAFTS = COURSE / "learner-drafts"
EXPECTED_DRAFTS = [f"lesson-{number:02d}.md" for number in range(1, 21)]
errors = []

drafts = sorted(p.name for p in LEARNER_DRAFTS.glob("lesson-*.md")) if LEARNER_DRAFTS.is_dir() else []
if drafts != EXPECTED_DRAFTS:
    missing = sorted(set(EXPECTED_DRAFTS) - set(drafts))
    extra = sorted(set(drafts) - set(EXPECTED_DRAFTS))
    if missing:
        errors.append("پێش‌نووسی خوێندکار ونە: " + ", ".join(missing))
    if extra:
        errors.append("پێش‌نووسی خوێندکاریی زیادە/ناچاوەڕوانکراو: " + ", ".join(extra))

actual = sorted(p.name for p in COURSE.glob("lesson-*.md"))
if actual != sorted(EXPECTED):
    missing = sorted(set(EXPECTED) - set(actual))
    extra = sorted(set(actual) - set(EXPECTED))
    if missing:
        errors.append("فایلی وانە ونە: " + ", ".join(missing))
    if extra:
        errors.append("فایلی وانەی زیادە/ناچاوەڕوانکراو: " + ", ".join(extra))

for number, filename in enumerate(EXPECTED, start=1):
    path = COURSE / filename
    if not path.is_file():
        continue
    content = path.read_text(encoding="utf-8")
    first = next((line for line in content.splitlines() if line.strip()), "")
    if not re.match(r"^# وانەی [٠-٩]+ — .+", first):
        errors.append(f"{filename}: ناونیشانی سەرەکیی وانە نادروستە")
    if len(content.strip()) < 300:
        errors.append(f"{filename}: ناوەڕۆک زۆر کورت یان بەتاڵە")
    for term in FORBIDDEN:
        if term in content:
            errors.append(f"{filename}: زاراوەی کۆنی قەدەغەکراو هەیە: {term}")
    if re.search(r"^#{1,6}\s*(?:ڕاهێنان|تاقیکردنەوە|پرسیاری خوێندکار)", content, re.M):
        errors.append(f"{filename}: سەردێڕی ڕاهێنان/تاقیکردنەوە لە وانەدا هەیە")

# Apply the same legacy-term guard to every learner draft and every published lesson page.
STUDENT_FACING_FILES = [
    *(f"learner-drafts/lesson-{number:02d}.md" for number in range(1, 21)),
    *(f"lesson-{number:02d}.html" for number in range(1, 21)),
]
for relative in STUDENT_FACING_FILES:
    path = COURSE / relative
    if not path.is_file():
        errors.append(f"{relative}: فایلی خوێندکار ونە")
        continue
    content = path.read_text(encoding="utf-8")
    for term in FORBIDDEN:
        if term in content:
            errors.append(f"{relative}: زاراوەی کۆنی قەدەغەکراو هەیە: {term}")

# Keep the explicitly requested spelling corrections in student-facing material.
REQUESTED_SPELLING_CHECKS = {
    "learner-drafts/lesson-01.md": ("ڕێنووسی", "گشتییەکان", "دەنگیی"),
    "learner-drafts/lesson-03.md": ("ڕێنووسی",),
    "learner-drafts/lesson-04.md": ("ڕێنووسی",),
    "learner-drafts/lesson-20.md": ("دەنگییەکان", "ڕێنووس"),
    "lesson-03.html": ("ڕێنووسی",),
    "lesson-04.html": ("ڕێنووسی",),
    "lesson-08.html": ("ڕێنووسی",),
    "lesson-20.html": ("دەنگییەکان",),
}
for relative, forbidden_spellings in REQUESTED_SPELLING_CHECKS.items():
    path = COURSE / relative
    if not path.is_file():
        errors.append(f"{relative}: فایلی پشکنینی شێوەنووس ونە")
        continue
    content = path.read_text(encoding="utf-8")
    for spelling in forbidden_spellings:
        if spelling in content:
            errors.append(f"{relative}: شێوەنووسی پێشوو ماوەتەوە: {spelling}")

readme = (COURSE / "README.md").read_text(encoding="utf-8")
audit = (COURSE / "CONTENT_AUDIT.md").read_text(encoding="utf-8")
sources = (COURSE / "SOURCE_REGISTER.md").read_text(encoding="utf-8")
if "APPROVED_CKB_STATIC_RELEASE" not in readme or "٢٠ وانە" not in readme:
    errors.append("README: دۆخی ئێستای پەکیجی ٢٠ وانەیی پەسەندکراو دیاری نییە")
# Printed-page ranges belong in the internal source register, not student-facing lessons.
if "٩٧–١٠٦" not in sources or "١٠٧–١٠٩" not in sources or "١١٠–١١٢" not in sources or "١١٣" not in sources:
    errors.append("SOURCE_REGISTER: تۆماری سنووری پەڕەکانی ٩٧–١١٣ ناتەواوە")
if "دۆخی ئێستا — 2026-12-28" not in audit or "APPROVED_CKB_STATIC_RELEASE" not in audit:
    errors.append("CONTENT_AUDIT: ئەرشیفی پشکنین لە دۆخی ئێستای بڵاوکردنەوە جیا نەکراوەتەوە")
gate = (COURSE / "FINALIZATION_GATE.md").read_text(encoding="utf-8")
if "ئەرشیفی مێژووییە، نە دەروازەی چالاکیی ئێستا" not in gate or "APPROVED_CKB_STATIC_RELEASE" not in gate:
    errors.append("FINALIZATION_GATE: دۆخی کۆنی پێوەرەکان بە مێژوویی نیشان نەدراوە")

if errors:
    print("\n".join("ERROR: " + item for item in errors))
    sys.exit(1)

print("OK: پەکیجی توێژینەوە و ٢٠ پێش‌نووس پشکنران؛ ئەمە تاقیکەرەوەی ئامادەیی بڵاوکردنەوەی خوێندکار نییە.")
