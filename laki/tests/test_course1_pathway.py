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

files = re.findall(r'laki/reader\\.html\\?course=1&file=([^"&]+)', section)
assert len(files) == 20, f"Expected 20 reader links, got {len(files)}"
assert len(set(files)) == 20, "Reader links must be unique"

for name in files:
    target = ROOT / "laki" / "learner-drafts" / name
    assert target.is_file(), f"Missing learner draft: {name}"

assert "ژمارەی فەرمیی وانە دروست ناکات" in section, "Official-numbering disclaimer missing"
assert "هەموو مۆدیولەکان بە سۆرانی" in section, "Sorani learner-text availability note missing"
print("Course 1 pathway: five phases, 20 unique reader links, all targets exist; numbering and language limits disclosed.")
