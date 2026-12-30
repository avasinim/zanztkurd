from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import audit_laki_assessment_publication_security as security


class LakiAssessmentPublicationSecurityTests(unittest.TestCase):
    def test_real_practice_banks_are_key_free_but_scoring_remains_blocked(self):
        manifest = json.loads((ROOT / "laki/course-content-manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(sum(len(c["lessons"]) for c in manifest["courses"]), 49)
        with tempfile.TemporaryDirectory() as temp:
            preview_path = Path(temp) / "preview.json"
            preview = {
                "status": "test_only_preview_unscored_practice_not_database_import",
                "lessons": [
                    {"candidateLessonKey": f"lesson-{i:02d}", "content_html": "<p>Lesson body</p>"}
                    for i in range(1, 50)
                ],
            }
            preview_path.write_text(json.dumps(preview), encoding="utf-8")
            report = security.audit(ROOT, preview_path)
        self.assertEqual(report["publicRepositoryPracticeFiles"], 49)
        self.assertEqual(report["practiceQuestionCount"], 244)
        self.assertEqual(report["answerKeyFieldsInCurrentPracticeBanks"], 0)
        self.assertEqual(report["gradingExplanationFieldsInCurrentPracticeBanks"], 0)
        self.assertFalse(report["currentPracticeBanksContainAnswerKeys"])
        self.assertFalse(report["currentPracticeBanksContainGradingMaterial"])
        self.assertEqual(report["knownPublicTeacherResearchKeyDraftCount"], 9)
        self.assertEqual(report["publicTeacherResearchKeyExposure"], "present_on_open_public_PR_144_branch")
        self.assertEqual(report["relatedPublicPR"], 144)
        self.assertEqual(report["historicalAnswerKeyExposure"], "known_compromised_public_git_history")
        self.assertFalse(report["scoredQuizSafeToDeploy"])

    def test_rejects_public_answer_key_fields(self):
        manifest = json.loads((ROOT / "laki/course-content-manifest.json").read_text(encoding="utf-8"))
        path = ROOT / manifest["courses"][0]["lessons"][0]["assessmentFile"]
        data = json.loads(path.read_text(encoding="utf-8"))
        data["questions"][0]["correctOption"] = "a"
        with self.assertRaisesRegex(ValueError, "retired answer-key or grading fields"):
            security.validate_assessment(data, path)

    def test_rejects_public_grading_explanations(self):
        manifest = json.loads((ROOT / "laki/course-content-manifest.json").read_text(encoding="utf-8"))
        path = ROOT / manifest["courses"][0]["lessons"][0]["assessmentFile"]
        data = json.loads(path.read_text(encoding="utf-8"))
        data["questions"][0]["explanation"] = "secret grading explanation"
        with self.assertRaisesRegex(ValueError, "retired answer-key or grading fields"):
            security.validate_assessment(data, path)

    def test_rejects_duplicate_question_ids(self):
        manifest = json.loads((ROOT / "laki/course-content-manifest.json").read_text(encoding="utf-8"))
        path = ROOT / manifest["courses"][0]["lessons"][0]["assessmentFile"]
        data = json.loads(path.read_text(encoding="utf-8"))
        data["questions"][1]["id"] = data["questions"][0]["id"]
        with self.assertRaisesRegex(ValueError, "duplicate question ID"):
            security.validate_assessment(data, path)

    def test_rejects_answer_key_structure_in_learner_html(self):
        with tempfile.TemporaryDirectory() as temp:
            preview_path = Path(temp) / "preview.json"
            preview = {
                "status": "test_only_preview_unscored_practice_not_database_import",
                "lessons": [
                    {"candidateLessonKey": f"lesson-{i:02d}", "content_html": "<p>Lesson body</p>"}
                    for i in range(1, 50)
                ],
            }
            preview["lessons"][0]["content_html"] += '<p>"correctOption"</p>'
            preview_path.write_text(json.dumps(preview), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "leaked"):
                security.audit(ROOT, preview_path)


if __name__ == "__main__":
    unittest.main()
