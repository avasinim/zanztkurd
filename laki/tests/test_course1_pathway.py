#!/usr/bin/env python3
"""Static checks for the public Laki Course 1 learner pathway."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
page = (ROOT / "laki-course-1.html").read_text(encoding="utf-8")
start = page.index('id="course1-learning-path"')
end = page.index("</section>", start)
section = page[start:end]

for phase in ("قۆناغی ١", "قۆناغی ٢", "قۆناغی ٣", "قۆناغی ٤", "قۆناغی ٥"):
    assert phase in section, f"Missing learner pathway phase: {phase}"

files = re.findall(r'laki/reader\.html\?course=1&file=([^"&]+)', section)
assert len(files) == 20, f"Expected 20 reader links, got {len(files)}"
assert len(set(files)) == 20, "Reader links must be unique"

for name in files:
    target = ROOT / "laki" / "learner-drafts" / name
    assert target.is_file(), f"Missing learner draft: {name}"

assert "ژمارەی فەرمیی وانە دروست ناکات" in section, "Official-numbering disclaimer missing"
assert "هەموو مۆدیولەکان بە سۆرانی" in section, "Sorani learner-text availability note missing"
print("Course 1 pathway: five phases, 20 unique reader links, all targets exist; numbering and language limits disclosed.")

# Course 2: all public links must resolve to one of the 40 numbered Sorani drafts
# or five explicitly supplementary/proposed drafts.
course2_page = (ROOT / "laki-course-2.html").read_text(encoding="utf-8")
course2_files = re.findall(r'laki/reader\.html\?course=2&file=([^"&]+)', course2_page)
assert len(course2_files) == 50, f"Expected 50 Course 2 reader links including five pathway entry links, got {len(course2_files)}"
assert len(set(course2_files)) == 45, "Course 2 reader links must resolve to 45 unique files (40 numbered drafts plus five supplements)"
for name in course2_files:
    target = ROOT / "laki" / "learner-drafts" / name
    assert target.is_file(), f"Missing Course 2 learner draft: {name}"


assert 'id="course2-learning-path"' in course2_page
for phase in (
    "قۆناغی ١ — بنەمای وشە و جۆرە وشەکان",
    "قۆناغی ٢ — وەسف، ژمارە و کردارە بنەڕەتییەکان",
    "قۆناغی ٣ — مۆرفۆلۆژیی کردار",
    "قۆناغی ٤ — دەنگدان، ڕۆڵی کردار و ڕێکخستنی واتا",
    "قۆناغی ٥ — کلیتیک، ئامراز و پێکهاتە ئاڵۆزەکان",
):
    assert phase in course2_page, f"Missing Course 2 pathway phase: {phase}"
assert "ڕێنماییی خوێندنەوەیە" in course2_page

manifest = __import__("json").loads((ROOT / "laki" / "course-content-manifest.json").read_text(encoding="utf-8"))
course2 = next(item for item in manifest["courses"] if item["courseKey"] == "laki-course-2")
assert course2["numberedLessonCount"] == 40
assert len(course2["lessons"]) == 40
assert manifest["status"] == "content_inventory_only_not_runtime_activation"

closing = "گردەکۆ و کۆکردنەوە: سابیر ژاکاو"
for number in range(1, 41):
    matches = list((ROOT / "laki" / "learner-drafts").glob(f"Course2_Lesson{number:02d}_*.md"))
    assert len(matches) == 1, f"Course 2 lesson {number:02d}: expected one draft file, got {len(matches)}"
    text = matches[0].read_text(encoding="utf-8").rstrip()
    count = text.count(closing)
    assert count == 1, f"Course 2 lesson {number:02d}: expected one closing signature, got {count}"
    assert text.endswith(closing) or text.endswith(f"**{closing}**"), (
        f"Course 2 lesson {number:02d}: closing signature is not the final text"
    )

for disclosure in ("٤٠ ڕەشنووسی ئێستا", "٢٤ بابەتی پێشنیارکراو", "٣٥–٧٧", "هەرسین"):
    assert disclosure in course2_page, f"Missing Course 2 scope disclosure: {disclosure}"

print("Course 2: 45 unique links resolve, 40 manifest entries match, all 40 lessons have one final closing signature.")
