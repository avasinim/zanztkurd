import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import audit_laki_learner_draft_readiness as audit


class LakiLearnerDraftReadinessTests(unittest.TestCase):
    def make_fixture(self, directory, ending="گردەکۆ و کۆکردنەوە: سابیر ژاکاو", placeholder="", question_count=5):
        root = Path(directory)
        source = root / "lesson.md"
        assessment = root / "lesson.json"
        source.write_text(
            "# وانەی تاقیکردنەوە\n"
            "دۆخی دەقی فێرخواز: دەقی سۆرانیی ئامادە.\n"
            "### سەرچاوە و تێبینیی زانستی\n"
            + ("دەقی زانستی " * 200) + placeholder + "\n" + ending + "\n",
            encoding="utf-8",
        )
        assessment.write_text(json.dumps({
            "schemaVersion": 1,
            "lessonFile": "lesson.md",
            "questions": [{ "id": str(i), "prompt": "Q", "explanation": "E" } for i in range(question_count)]
        }), encoding="utf-8")
        return {"number": 1, "sourceFile": "lesson.md", "assessmentFile": "lesson.json"}

    def test_complete_draft_and_assessment_pass(self):
        with tempfile.TemporaryDirectory() as directory:
            lesson = self.make_fixture(directory)
            with patch.object(audit, "ROOT", Path(directory)):
                result = audit.inspect_lesson("laki-course-1", lesson)
            self.assertEqual(result["status"], "pass", result["errors"])

    def test_source_aligned_quiz_question_counts_can_vary(self):
        for count in (3, 5, 6, 7):
            with self.subTest(question_count=count), tempfile.TemporaryDirectory() as directory:
                lesson = self.make_fixture(directory, question_count=count)
                with patch.object(audit, "ROOT", Path(directory)):
                    result = audit.inspect_lesson("laki-course-1", lesson)
                self.assertEqual(result["status"], "pass", result["errors"])

    def test_empty_assessment_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            lesson = self.make_fixture(directory, question_count=0)
            with patch.object(audit, "ROOT", Path(directory)):
                result = audit.inspect_lesson("laki-course-1", lesson)
            self.assertTrue(any("at least one question" in error for error in result["errors"]))

    def test_markdown_bold_closing_line_passes(self):
        with tempfile.TemporaryDirectory() as directory:
            lesson = self.make_fixture(directory, ending="**گردەکۆ و کۆکردنەوە: سابیر ژاکاو**")
            with patch.object(audit, "ROOT", Path(directory)):
                result = audit.inspect_lesson("laki-course-1", lesson)
            self.assertEqual(result["status"], "pass", result["errors"])

    def test_missing_closing_line_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            lesson = self.make_fixture(directory, ending="پایان")
            with patch.object(audit, "ROOT", Path(directory)):
                result = audit.inspect_lesson("laki-course-1", lesson)
            self.assertTrue(any("closing attribution" in error for error in result["errors"]))

    def test_unresolved_placeholder_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            lesson = self.make_fixture(directory, placeholder="TODO")
            with patch.object(audit, "ROOT", Path(directory)):
                result = audit.inspect_lesson("laki-course-1", lesson)
            self.assertTrue(any("placeholder" in error for error in result["errors"]))


if __name__ == "__main__":
    unittest.main()
