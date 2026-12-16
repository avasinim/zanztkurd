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
    course1_path = ROOT / "laki-course-1.html"
    course2_path = ROOT / "laki-course-2.html"
    index_path = ROOT / "lessons" / "index.json"
    sitemap_path = ROOT / "sitemap.xml"

    required = [learning_path, catalog_path, landing_path, course1_path, course2_path, index_path, sitemap_path]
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

    if not re.search(r'data-learning-choice=["\']laki["\']', learning):
        fail(errors, "learning.html is missing the South Ring Laki choice")
    if not re.search(
        r'if\s*\(\s*choice\s*===\s*["\']laki["\']\s*\)\s*'
        r'\{\s*window\.location\.href\s*=\s*["\']laki\.html["\']\s*;',
        learning,
    ):
        fail(errors, "The South Ring Laki choice does not navigate directly to laki.html")

    if 'href="laki-course-1.html"' not in landing or 'href="laki-course-2.html"' not in landing:
        fail(errors, "The Laki landing page must link to both separate course overview pages")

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
    if "هێشتا وانەکان وەک پەڕەی خوێندنەوەی تەواو بڵاونەکراونەتەوە" not in landing:
        fail(errors, "The Laki landing page must disclose that full lesson pages are not yet published")
    for title in ("ڕێنووسی سەرەتاییی لەکی", "ڕێزمان و مۆرفۆلۆژیی لەکی"):
        if title not in landing:
            fail(errors, f"Canonical Laki course title is missing: {title}")
    for name, page, canonical, title, disclosure in (
        ("Course 1", course1, "https://avasinim.github.io/zanztkurd/laki-course-1.html", "ڕێنووسی سەرەتاییی لەکی", "دەقی وانەی فێرخواز هێشتا تەواو نییە"),
        ("Course 2", course2, "https://avasinim.github.io/zanztkurd/laki-course-2.html", "ڕێزمان و مۆرفۆلۆژیی لەکی", "زنجیرەی فەرمی و وانەی لەکی هێشتا پەسەند نەکراون"),
    ):
        if not re.search(r'<html\\b[^>]*\\blang=["\\']ckb["\\'][^>]*\\bdir=["\\']rtl["\\']', page, re.I):
            fail(errors, f"{name} page must declare Kurdish RTL metadata")
        if canonical not in page or title not in page:
            fail(errors, f"{name} page is missing its canonical URL or official course title")
        if disclosure not in page:
            fail(errors, f"{name} page must state the current learner-lesson publication boundary")
    if len(re.findall(r'class="ld-item"', course1)) != 9:
        fail(errors, "Course 1 must expose exactly the nine documented teacher-facing research pilots")
    if len(re.findall(r'class="ld-item"', course2)) != 24:
        fail(errors, "Course 2 must expose the 24 proposed curriculum themes")
    if "ژمارەی وانەی فەرمی" not in course2:
        fail(errors, "Course 2 supplementary 671–695 strand must remain separate from canonical course numbering")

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

    try:
        sitemap = ET.parse(sitemap_path).getroot()
        sitemap_text = ET.tostring(sitemap, encoding="unicode")
        for url in (
            "https://avasinim.github.io/zanztkurd/laki.html",
            "https://avasinim.github.io/zanztkurd/laki-course-1.html",
            "https://avasinim.github.io/zanztkurd/laki-course-2.html",
        ):
            if url not in sitemap_text:
                fail(errors, f"A public Laki pathway page is missing from sitemap.xml: {url}")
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
        "OK: both Laki entry routes, two course overviews, all 9 Course 1 research pilots, "
        "24 proposed Course 2 themes, publication disclosures, sitemap, local assets, "
        "and live lesson-index separation passed."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
