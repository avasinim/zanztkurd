#!/usr/bin/env python3
"""Build test-only protected HTML shells for the 49 Avasin Laki draft lessons.

The generated shells are review artifacts only. They are not copied into the
repository root, do not register courses, and cannot activate Supabase access.
"""
from __future__ import annotations

import argparse
import html
import json
from pathlib import Path
import re
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "laki" / "course-content-manifest.json"
CONTROLLER = ROOT / "laki" / "laki-runtime.js"


def lesson_title(source_path: Path, number: int) -> str:
    text = source_path.read_text(encoding="utf-8")
    for line in text.splitlines():
        match = re.match(r"^#\s+(.+?)\s*#*\s*$", line.strip())
        if match:
            return match.group(1).strip()
    return f"وانەی {number}"


def render_shell(course_key: str, course_title: str, number: int,
                 title: str, previous: str | None, following: str | None) -> str:
    lesson_key = f"{course_key}-lesson-{number:02d}.html"
    course_number = 1 if course_key == "laki-course-1" else 2
    course_label = "١" if course_number == 1 else "٢"
    number_label = str(number).translate(str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩"))
    prev_link = (
        f'<a class="secondary" href="{html.escape(previous, quote=True)}">← وانەی پێشوو</a>'
        if previous else ""
    )
    next_link = (
        f'<a class="secondary" href="{html.escape(following, quote=True)}">وانەی دواتر →</a>'
        if following else ""
    )
    return f"""<!doctype html>
<html lang="ckb" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,follow">
<link rel="stylesheet" href="style.css?v=20261015-social-compact-final">
<title>{html.escape(title)} | ئاڤاسین</title>
<meta name="description" content="وانەی {number_label} لە {html.escape(course_title)}.">
<style>
.laki-shell{{min-height:70vh;padding:42px 0 80px;background:#f3f1ea;color:#202522}}
.laki-shell-inner{{width:min(960px,calc(100% - 32px));margin:auto}}
.laki-hero{{padding:clamp(22px,4vw,40px);border-radius:22px;background:linear-gradient(125deg,#1d3028,#315344);color:#fff}}
.laki-hero .eyebrow{{color:#d9c49b;font-weight:800}}
.laki-hero h1{{font-size:clamp(1.65rem,4vw,2.7rem);line-height:1.55;margin:10px 0}}
.laki-card{{margin-top:18px;padding:clamp(18px,3vw,28px);border:1px solid #273d321c;border-radius:18px;background:#fff}}
.lesson-content{{line-height:2}}
.lesson-content table{{width:100%;border-collapse:collapse;margin:1rem 0}}
.lesson-content th,.lesson-content td{{border:1px solid #ddd;padding:.6rem;text-align:right}}
.lesson-content blockquote{{margin:1rem 0;padding:.8rem 1rem;border-right:3px solid #b38a58}}
.laki-actions{{display:flex;flex-wrap:wrap;gap:10px;margin-top:20px}}
.laki-actions a,.laki-completion-button,.laki-next-lesson{{display:inline-flex;padding:10px 15px;border-radius:9px;background:#315344;color:white;text-decoration:none;font-weight:800;border:0;cursor:pointer;font:inherit}}
.laki-actions a.secondary{{background:white;color:#315344;border:1px solid #315344}}
#lakiCompletion{{margin-top:22px;padding:18px;border:1px solid #d9d2c4;border-radius:14px;background:#fbfaf6}}
#lakiCompletion[hidden]{{display:none}}
.laki-completion-status{{line-height:1.9}}
.laki-completion-button:disabled{{opacity:.6;cursor:wait}}
.laki-next-lesson{{margin-inline-start:8px}}
.skip-link{{position:absolute;top:8px;right:8px;z-index:1000;padding:10px 14px;background:#fff;color:#202522;transform:translateY(-160%)}}
.skip-link:focus{{transform:translateY(0)}}
@media(prefers-reduced-motion:reduce){{.skip-link{{transition:none}}}}
</style>
</head>
<body>
<a class="skip-link" href="#main-content">بازپەڕین بۆ ناوەڕۆکی سەرەکی</a>
<header class="v2-header"><div class="container v2-header-inner"><a class="v2-brand" href="index.html"><span class="v2-brand-mark">A</span><span class="v2-brand-text"><strong>ئەکادێمیای ئاڤاشین</strong><small>ACADEMIC LANGUAGE PLATFORM</small></span></a><nav class="v2-nav-links" aria-label="ناڤیگیشن"><a href="learning.html">فێربون</a><a href="linguistics.html">زمان‌ناسی</a><a href="lessons/catalog.html">وانەکان</a></nav></div></header>
<main class="laki-shell" id="main-content" tabindex="-1" data-laki-course-id="{course_key}" data-laki-lesson-key="{lesson_key}">
<article class="laki-shell-inner">
<header class="laki-hero"><span class="eyebrow">بازنەی باشور · کۆرسی {course_label} · وانەی {number_label}</span><h1>{html.escape(title)}</h1><p>{html.escape(course_title)}</p></header>
<section class="laki-card"><div class="lesson-content" data-lesson-key="{lesson_key}" aria-live="polite" aria-busy="true"><p>بارکردنی نێوەڕۆکی وانەکە...</p></div><section id="lakiCompletion" hidden aria-label="تەواوکردنی وانە"></section></section>
<nav class="laki-actions" aria-label="ناوبەری وانەکان"><a href="{course_key}.html">گەڕانەوە بۆ کۆرس</a>{prev_link}{next_link}</nav>
</article>
</main>
<script src="script.js?v=20261019-laki-protected-shell"></script>
<script src="laki/laki-runtime.js?v=20261228-runtime-controller"></script>
</body></html>
"""


def build(output_dir: Path) -> dict:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if manifest.get("schemaVersion") != 1 or manifest.get("status") != "content_inventory_only_not_runtime_activation":
        raise ValueError("Unexpected manifest state; refusing to generate shells")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "laki").mkdir(parents=True, exist_ok=True)
    shutil.copyfile(CONTROLLER, output_dir / "laki" / "laki-runtime.js")
    files: list[str] = []
    course_counts: dict[str, int] = {}
    for course in manifest.get("courses", []):
        course_key = course["courseKey"]
        if course_key not in {"laki-course-1", "laki-course-2"}:
            raise ValueError(f"Unexpected course key: {course_key}")
        if course.get("runtimeCourseId") is not None:
            raise ValueError(f"{course_key}: runtime course ID must remain unset")
        lessons = course.get("lessons", [])
        expected = course.get("numberedLessonCount")
        if len(lessons) != expected or [x.get("number") for x in lessons] != list(range(1, expected + 1)):
            raise ValueError(f"{course_key}: lesson inventory is incomplete or unordered")
        course_counts[course_key] = len(lessons)
        for index, lesson in enumerate(lessons):
            number = lesson["number"]
            if lesson.get("runtimeCourseId") is not None or lesson.get("runtimeLessonKey") is not None:
                raise ValueError(f"{course_key} lesson {number}: runtime identifiers must remain unset")
            source_path = (ROOT / lesson["sourceFile"]).resolve()
            if ROOT not in source_path.parents or not source_path.is_file():
                raise ValueError(f"Invalid source path: {lesson['sourceFile']}")
            title = lesson_title(source_path, number)
            previous = f"{course_key}-lesson-{number - 1:02d}.html" if index else None
            following = f"{course_key}-lesson-{number + 1:02d}.html" if index + 1 < len(lessons) else None
            filename = f"{course_key}-lesson-{number:02d}.html"
            (output_dir / filename).write_text(
                render_shell(course_key, course["title"], number, title, previous, following),
                encoding="utf-8",
            )
            files.append(filename)
    if course_counts != {"laki-course-1": 9, "laki-course-2": 40} or len(files) != 49:
        raise ValueError(f"Unexpected shell inventory: {course_counts}")
    summary = {
        "schemaVersion": 1,
        "status": "test_only_protected_shell_preview_not_deployed",
        "courseCounts": course_counts,
        "shellCount": len(files),
        "controller": "laki/laki-runtime.js",
        "shells": files,
        "runtimeRegistration": False,
        "databaseWrites": False,
    }
    (output_dir / "shell-preview-summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", required=True, type=Path)
    args = parser.parse_args()
    output_dir = args.output_dir.resolve()
    if output_dir == ROOT or ROOT in output_dir.parents:
        parser.error("--output-dir must be outside the repository")
    try:
        summary = build(output_dir)
    except (OSError, UnicodeError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
