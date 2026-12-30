"""Unit tests for the isolated, source-only Laki Markdown preview adapter."""
import importlib.util
import html
from pathlib import Path
import re
import sys
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "build_laki_runtime_preview.py"
SPEC = importlib.util.spec_from_file_location("laki_preview", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)
from sanitize_laki_learner_drafts import PUBLIC_KEY_MARKERS

class MarkdownPreviewTests(unittest.TestCase):
    def test_renders_basic_blocks_and_table(self):
        source = """# سەردێڕ

دەقێکی گرنگ.

- یەک
- دوو

| A | B |
|---|---|
| x | y |

> تێبینی
"""
        rendered = MODULE.render_markdown(source)
        self.assertIn("<h1>سەردێڕ</h1>", rendered)
        self.assertIn("<p>دەقێکی گرنگ.</p>", rendered)
        self.assertIn("<ul><li>یەک</li><li>دوو</li></ul>", rendered)
        self.assertIn("<table>", rendered)
        self.assertIn("<blockquote>", rendered)

    def test_raw_html_is_escaped_not_executed(self):
        rendered = MODULE.render_markdown('<script>alert("x")</script>\n\n<img src=x onerror=alert(1)>')
        self.assertNotIn("<script>", rendered)
        self.assertNotIn("<img", rendered)
        self.assertIn("&lt;script&gt;", rendered)
        self.assertIn("&lt;img", rendered)

    def test_external_links_are_restricted_and_safe(self):
        rendered = MODULE.render_markdown("[safe](https://example.org/a) [unsafe](javascript:alert(1))")
        self.assertIn('href="https://example.org/a"', rendered)
        self.assertIn('rel="noopener noreferrer"', rendered)
        self.assertNotIn('href="javascript:', rendered)

    def test_table_split_preserves_escaped_pipes(self):
        cells = MODULE.split_table_row(r"| left\|right | plain |")
        self.assertEqual(cells, ["left|right", "plain"])

    def test_task_lists_render_as_accessible_text_markers(self):
        rendered = MODULE.render_markdown("- [ ] ناوەڕۆک\n- [x] پشکنراو\n")
        self.assertIn("<li>☐ ناوەڕۆک</li>", rendered)
        self.assertIn("<li>☑ پشکنراو</li>", rendered)

    def test_unclosed_fence_fails_closed(self):
        with self.assertRaises(ValueError):
            MODULE.render_markdown("```text\nnever closed")

    def test_preview_summary_is_source_only_and_does_not_load_public_keys(self):
        import json
        import tempfile
        with tempfile.TemporaryDirectory() as folder:
            summary = MODULE.build(Path(folder))
            payload = json.loads((Path(folder) / "candidate_lesson_content.preview.json").read_text(encoding="utf-8"))
        self.assertEqual(summary["lessonCount"], 49)
        self.assertEqual(summary["publicAssessmentSourceCount"], 0)
        self.assertEqual(summary["assessmentRuntime"], "disabled_public_keys_retired_server_scoring_not_implemented")
        self.assertEqual(len(payload["lessons"]), 49)
        self.assertTrue(all("assessmentFile" not in item["provenance"] for item in payload["lessons"]))
        for lesson in payload["lessons"]:
            visible = html.unescape(re.sub(r"<[^>]*>", "\\n", lesson["content_html"]))
            marker_lines = [line for line in visible.splitlines() if PUBLIC_KEY_MARKERS.search(line)]
            self.assertEqual(marker_lines, [], lesson["candidateLessonKey"])
            self.assertEqual(lesson["provenance"]["learnerSanitizerVersion"], 1)

if __name__ == '__main__':
    unittest.main()
