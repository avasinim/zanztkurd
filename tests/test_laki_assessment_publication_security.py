import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import audit_laki_assessment_publication_security as security


class LakiAssessmentPublicationSecurityTests(unittest.TestCase):
    def test_real_preview_is_explicitly_not_scored_quiz_ready(self):
        manifest = json.loads((ROOT / "laki/course-content-manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(sum(len(c["lessons"]) for c in manifest["courses"]), 49)
        with tempfile.TemporaryDirectory() as temp:
            preview_path = Path(temp) / "preview.json"
            preview = {
                "status": "test_only_preview_not_database_import",
                "lessons": [
                    {"candidateLessonKey": f"lesson-{i:02d}", "content_html": "<p>Lesson body</p>"}
                    for i in range(1, 50)
                ],
            }
            preview_path.write_text(json.dumps(preview), encoding="utf-8")
            report = security.audit(ROOT, preview_path)
        self.assertEqual(report["publicRepositoryAssessmentFiles"], 49)
        self.assertEqual(report["learnerHtmlAnswerKeyStructureLeakCount"], 0)
        self.assertGreater(report["answerKeyFieldsInPublicSource"], 0)
        self.assertEqual(report["gradingExplanationFieldsInPublicSource"], report["assessmentQuestionCount"])
        self.assertTrue(report["publicSourceContainsGradingMaterial"])
        self.assertFalse(report["scoredQuizSafeToDeploy"])

    def test_rejects_answer_key_that_does_not_match_an_option(self):
        manifest = json.loads((ROOT / "laki/course-content-manifest.json").read_text(encoding="utf-8"))
        assessment_path = ROOT / manifest["courses"][0]["lessons"][0]["assessmentFile"]
        assessment = json.loads(assessment_path.read_text(encoding="utf-8"))
        assessment["questions"][0]["correctOption"] = "not-an-option"
        with self.assertRaisesRegex(ValueError, "does not match"):
            security.validate_assessment(assessment, assessment_path)

    def test_rejects_duplicate_question_ids(self):
        manifest = json.loads((ROOT / "laki/course-content-manifest.json").read_text(encoding="utf-8"))
        assessment_path = ROOT / manifest["courses"][0]["lessons"][0]["assessmentFile"]
        assessment = json.loads(assessment_path.read_text(encoding="utf-8"))
        assessment["questions"][1]["id"] = assessment["questions"][0]["id"]
        with self.assertRaisesRegex(ValueError, "duplicate question ID"):
            security.validate_assessment(assessment, assessment_path)

    def test_rejects_inline_answer_key_text_in_learner_html(self):
        with tempfile.TemporaryDirectory() as temp:
            preview_path = Path(temp) / "preview.json"
            preview = {
                "status": "test_only_preview_not_database_import",
                "lessons": [
                    {"candidateLessonKey": f"lesson-{i:02d}", "content_html": "<p>Lesson body</p>"}
                    for i in range(1, 50)
                ],
            }
            preview["lessons"][0]["content_html"] = "<p><strong>وەڵامی ڕاست: ب) پیت</strong></p><h3>کلیلی وەڵام</h3>"
            preview_path.write_text(json.dumps(preview), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "structure/text leaked"):
                security.audit(ROOT, preview_path)

    def test_rejects_answer_key_structure_in_learner_html(self):
        with tempfile.TemporaryDirectory() as temp:
            preview_path = Path(temp) / "preview.json"
            preview = {
                "status": "test_only_preview_not_database_import",
                "lessons": [
                    {"candidateLessonKey": f"lesson-{i:02d}", "content_html": "<p>Lesson body</p>"}
                    for i in range(1, 50)
                ],
            }
            preview["lessons"][0]["content_html"] += "<p>correctOption</p>"
            preview_path.write_text(json.dumps(preview), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "leaked"):
                security.audit(ROOT, preview_path)


if __name__ == "__main__":
    unittest.main()
