#!/usr/bin/env python3
"""Validate the Kelhuri grammar/morphology research package (20 lessons)."""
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
    "lesson-10-verb-derivation.md",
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
errors = []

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

readme = (COURSE / "README.md").read_text(encoding="utf-8")
audit = (COURSE / "CONTENT_AUDIT.md").read_text(encoding="utf-8")
sources = (COURSE / "SOURCE_REGISTER.md").read_text(encoding="utf-8")
lesson3 = (COURSE / "lesson-03-word-formation.md").read_text(encoding="utf-8")
lesson12 = (COURSE / "lesson-12-verbal-noun-infinitive.md").read_text(encoding="utf-8")
lesson13 = (COURSE / "lesson-13-verb-stem.md").read_text(encoding="utf-8")

if "چالاک نییە" not in readme or "دەقی خوێندکاریی کەڵهوڕی" not in readme:
    errors.append("README: دۆخی پێش‌نووس/ناچالاکبوونی کۆرس بە ڕوونی دیاری نییە")
if "٩٧–١٠٦" not in lesson3 or "١٠٧–١٠٩" not in lesson12 or "١١٠–١١٢" not in lesson13:
    errors.append("سنووری پەڕەکان لە وانەکانی ٣، ١٢ و ١٣ لەگەڵ تۆماری سەرچاوە ناگونجێت")
if "٩٧–١٠٦" not in sources or "١٠٧–١٠٩" not in sources or "١١٠–١١٢" not in sources or "١١٣" not in sources:
    errors.append("SOURCE_REGISTER: تۆماری سنووری پەڕەکانی ٩٧–١١٣ ناتەواوە")
if "هیچ وانەیەک بە پێوەری دەقی خوێندکاریی تەواو پەسەند نەکراوە" not in audit:
    errors.append("CONTENT_AUDIT: دۆخی ئامادەیی خوێندکاران بە ڕوونی تۆمار نەکراوە")

if errors:
    print("\\n".join("ERROR: " + item for item in errors))
    sys.exit(1)

print("OK: ٢٠ وانە، زاراوە یەکگرتووەکان، سنووری سەرچاوەکان و دۆخی پێش‌نووس پشکنران.")
