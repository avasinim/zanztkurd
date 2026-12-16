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
    manifest_path = ROOT / "laki" / "curriculum-status.json"
    index_path = ROOT / "lessons" / "index.json"
    sitemap_path = ROOT / "sitemap.xml"

    required = [learning_path, catalog_path, landing_path, manifest_path, index_path, sitemap_path]
    for path in required:
        if not path.is_file():
            fail(errors, f"Required integration file is missing: {path.relative_to(ROOT)}")
    if errors:
        print("\n".join(f"ERROR: {item}" for item in errors))
        return 1

    learning = learning_path.read_text(encoding="utf-8")
    catalog = catalog_path.read_text(encoding="utf-8")
    landing = landing_path.read_text(encoding="utf-8")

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
    if not re.search(r'هێشتا وانەکان وەک پەڕەی خوێندنەوەی تەواو بڵاونەکراونەوە', landing):
        fail(errors, "The Laki landing page must disclose that full lesson pages are not yet published")
    for title in ("ڕێنووسی سەرەتاییی لەکی", "ڕێزمان و مۆرفۆلۆژیی لەکی"):
        if title not in landing:
            fail(errors, f"Canonical Laki course title is missing: {title}")
    for target in ("course1-details", "course2-details"):
        if f'href="#{target}"' not in landing or f'id="{target}"' not in landing:
            fail(errors, f"The Laki course entry does not link to its course overview: {target}")
    if not re.search(r'٢٤ بابەتی پێشنیارکراو', landing) or not re.search(r'ژمارەی کۆرسی فەرمی نین', landing):
        fail(errors, "The Course 2 outline and supplementary 671–695 strand must be distinguished from canonical lesson numbering")

    try:
        curriculum = json.loads(manifest_path.read_text(encoding="utf-8"))
        live_index = json.loads(index_path.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        fail(errors, f"A Laki/live lesson JSON file is invalid: {exc}")
        curriculum = {}
        live_index = {}

    courses = curriculum.get("courses", []) if isinstance(curriculum, dict) else []
    course_ids = {course.get("id") for course in courses if isinstance(course, dict)}
    if not {"laki-orthography", "laki-morphology"}.issubset(course_ids):
        fail(errors, "The draft curriculum register must retain both Laki courses")

    for course in courses:
        if not isinstance(course, dict) or course.get("id") not in {"laki-orthography", "laki-morphology"}:
            continue
        for lesson in course.get("lessons", []):
            if isinstance(lesson, dict) and lesson.get("pagePath") is not None:
                fail(errors, f"Draft Laki lesson {lesson.get('number')} unexpectedly has a published pagePath")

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

    try:
        sitemap = ET.parse(sitemap_path).getroot()
        sitemap_text = ET.tostring(sitemap, encoding="unicode")
        if "https://avasinim.github.io/zanztkurd/laki.html" not in sitemap_text:
            fail(errors, "The Laki landing page canonical URL is missing from sitemap.xml")
    except ET.ParseError as exc:
        fail(errors, f"sitemap.xml is invalid XML: {exc}")

    for page_path, html in ((landing_path, landing),):
        for raw, target in local_targets(page_path, html):
            if not target.is_relative_to(ROOT.resolve()):
                fail(errors, f"Local link escapes repository root: {page_path.name} -> {raw}")
            elif not target.exists():
                fail(errors, f"Broken local href/src in {page_path.name}: {raw}")

    if errors:
        print("\n".join(f"ERROR: {item}" for item in errors))
        return 1

    print(
        "OK: both Laki entry routes, landing metadata, sitemap, local assets, "
        "draft curriculum gate, and live lesson-index separation passed."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
