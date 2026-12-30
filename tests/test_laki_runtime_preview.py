"""Unit tests for the isolated Laki Markdown preview adapter."""
import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "build_laki_runtime_preview.py"
SPEC = importlib.util.spec_from_file_location("laki_preview", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class MarkdownPreviewTests(unittest.TestCase):
    def test_renders_basic_blocks_and_table(self):
        source = """# سەردێڕ

دەقێکی **گرنگ** و `token`.

- یەک
- دوو

| A | B |
|---|---|
| x | y |

> تێبینی
"""
        rendered = MODULE.render_markdown(source)
        self.assertIn("<h1>سەردێڕ</h1>", rendered)
        self.assertIn("<strong>گرنگ</strong>", rendered)
        self.assertIn("<code>token</code>", rendered)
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


    def test_table_split_preserves_escaped_and_code_span_pipes(self):
        cells = MODULE.split_table_row(r"| `a|b` | left\|right | plain |")
        self.assertEqual(cells, ["`a|b`", "left|right", "plain"])

    def test_task_lists_render_as_accessible_text_markers(self):
        rendered = MODULE.render_markdown("- [ ] ناوەڕۆک\n- [x] پشکنراو\n")
        self.assertIn("<li>☐ ناوەڕۆک</li>", rendered)
        self.assertIn("<li>☑ پشکنراو</li>", rendered)

    def test_unclosed_fence_fails_closed(self):
        with self.assertRaises(ValueError):
            MODULE.render_markdown("```text\nnever closed")


    def test_assessments_allow_lesson_specific_question_counts(self):
        import json
        import tempfile

        for count in (3, 5, 6):
            with self.subTest(question_count=count), tempfile.TemporaryDirectory() as folder:
                assessment_path = Path(folder) / "assessment.json"
                questions = [
                    {
                        "id": f"q{index}",
                        "prompt": f"Question {index}",
                        "options": [
                            {"id": "a", "text": "A"},
                            {"id": "b", "text": "B"},
                        ],
                    }
                    for index in range(1, count + 1)
                ]
                assessment_path.write_text(
                    json.dumps({
                        "schemaVersion": 1,
                        "lessonFile": "lesson.md",
                        "status": "unscored_practice_only",
                        "scoringEnabled": False,
                        "questions": questions,
                    }),
                    encoding="utf-8",
                )
                parsed, _ = MODULE.validate_assessment(assessment_path, "lesson.md")
                self.assertEqual(len(parsed["questions"]), count)

        with tempfile.TemporaryDirectory() as folder:
            assessment_path = Path(folder) / "empty.json"
            assessment_path.write_text(
                json.dumps({
                    "schemaVersion": 1,
                    "lessonFile": "lesson.md",
                    "status": "unscored_practice_only",
                    "scoringEnabled": False,
                    "questions": [],
                }),
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "non-empty practice question list"):
                MODULE.validate_assessment(assessment_path, "lesson.md")


    def test_practice_bank_rejects_retired_scoring_fields(self):
        import json
        import tempfile

        with tempfile.TemporaryDirectory() as folder:
            practice_path = Path(folder) / "practice.json"
            practice_path.write_text(
                json.dumps({
                    "schemaVersion": 1,
                    "lessonFile": "lesson.md",
                    "status": "unscored_practice_only",
                    "scoringEnabled": False,
                    "questions": [{
                        "id": "q1",
                        "prompt": "Question",
                        "options": [{"id": "a", "text": "A"}, {"id": "b", "text": "B"}],
                        "correctOption": "a",
                    }],
                }),
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "retired answer-key or grading fields"):
                MODULE.validate_assessment(practice_path, "lesson.md")


    def test_preview_summary_counts_all_linked_assessments_and_questions(self):
        import tempfile

        with tempfile.TemporaryDirectory() as folder:
            summary = MODULE.build(Path(folder))
        self.assertEqual(summary["lessonCount"], 49)
        self.assertEqual(summary["practiceBankCount"], 49)
        self.assertEqual(summary["practiceQuestionCount"], 244)


if __name__ == "__main__":
    unittest.main()
