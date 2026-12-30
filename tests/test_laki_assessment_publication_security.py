import json
import tempfile
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import audit_laki_assessment_publication_security as security

class LakiAssessmentPublicationSecurityTests(unittest.TestCase):
    def make_fixture(self, directory, assessment_files=()):
        root = Path(directory)
        (root / 'laki/learner-drafts').mkdir(parents=True, exist_ok=True)
        (root / 'laki/learner-drafts/lesson.md').write_text('A learner lesson body.', encoding='utf-8')
        (root / 'laki/course-content-manifest.json').write_text(json.dumps({'status': 'content_inventory_only_not_runtime_activation', 'courses': [{'courseKey': 'laki-course-1', 'lessons': [{'sourceFile': 'laki/learner-drafts/lesson.md'}]}]}), encoding='utf-8')
        for name in assessment_files:
            path = root / 'laki/assessments' / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('{}', encoding='utf-8')
        preview = root / 'preview.json'
        preview.write_text(json.dumps({'status': 'test_only_preview_not_database_import', 'lessons': [{'candidateLessonKey': f'lesson-{i:02d}', 'content_html': '<p>Lesson body</p>'} for i in range(1, 50)]}), encoding='utf-8')
        return root, preview

    def test_retired_public_assessments_and_clean_preview_pass(self):
        with tempfile.TemporaryDirectory() as temp:
            root, preview = self.make_fixture(temp)
            report = security.audit(root, preview)
        self.assertEqual(report['publicRepositoryAssessmentFiles'], 0)
        self.assertEqual(report['learnerPreviewCount'], 49)
        self.assertEqual(report['learnerHtmlAnswerKeyStructureLeakCount'], 0)
        self.assertEqual(report['historicalGitExposure'], 'not_purged_or_verified')
        self.assertFalse(report['scoredQuizSafeToDeploy'])

    def test_rejects_any_remaining_public_assessment_json(self):
        with tempfile.TemporaryDirectory() as temp:
            root, preview = self.make_fixture(temp, ('lesson-01.json',))
            with self.assertRaisesRegex(ValueError, 'remains in the repository'):
                security.audit(root, preview)

    def test_rejects_manifest_assessment_linkage(self):
        with tempfile.TemporaryDirectory() as temp:
            root, preview = self.make_fixture(temp)
            path = root / 'laki/course-content-manifest.json'
            data = json.loads(path.read_text(encoding='utf-8'))
            data['courses'][0]['lessons'][0]['assessmentFile'] = 'laki/assessments/lesson.json'
            path.write_text(json.dumps(data), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'still links'):
                security.audit(root, preview)

    def test_rejects_answer_key_marker_in_public_markdown_source(self):
        with tempfile.TemporaryDirectory() as temp:
            root, preview = self.make_fixture(temp)
            source = root / 'laki/learner-drafts/lesson.md'
            source.write_text('Teacher answer key: B', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'Answer-key values remain'):
                security.audit(root, preview)

    def test_rejects_answer_key_marker_in_unlisted_public_draft(self):
        with tempfile.TemporaryDirectory() as temp:
            root, preview = self.make_fixture(temp)
            orphan = root / 'laki/learner-drafts/supplement.md'
            orphan.write_text('Correct answer: option B', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'Answer-key values remain'):
                security.audit(root, preview)

    def test_rejects_inline_answer_key_text_in_learner_html(self):
        with tempfile.TemporaryDirectory() as temp:
            root, preview = self.make_fixture(temp)
            data = json.loads(preview.read_text(encoding="utf-8"))
            data["lessons"][0]["content_html"] = "<p><strong>وەڵامی ڕاست: ب) پیت</strong></p><h3>کلیلی وەڵام</h3>"
            preview.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "structure/text leaked"):
                security.audit(root, preview)


    def test_rejects_compact_quiz_key_in_learner_source(self):
        with tempfile.TemporaryDirectory() as temp:
            root, preview = self.make_fixture(temp)
            source = root / 'laki/learner-drafts/lesson.md'
            source.write_text('**تاقیکردنەوە:** ١-B، ٢-C، ٣-A، ٤-ڕاست، ٥-هەڵە.', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'Answer-key values remain'):
                security.audit(root, preview)

    def test_rejects_numbered_key_in_public_archive(self):
        with tempfile.TemporaryDirectory() as temp:
            root, preview = self.make_fixture(temp)
            archive = root / 'laki/archive'
            archive.mkdir(parents=True, exist_ok=True)
            (archive / 'review.md').write_text('پێنج کلیلەوەڵامی assessment پشکنران: q1=B، q2=C، q3=A.', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'Answer-key values remain'):
                security.audit(root, preview)

    def test_rejects_answer_phrase_in_public_archive(self):
        with tempfile.TemporaryDirectory() as temp:
            root, preview = self.make_fixture(temp)
            archive = root / 'laki/archive'
            archive.mkdir(parents=True, exist_ok=True)
            (archive / 'review.md').write_text('هەڵبژاردەی پێشوو — وەڵامی هەڵە دروستە.', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'Answer-key values remain'):
                security.audit(root, preview)

    def test_rejects_compact_quiz_key_in_learner_html(self):
        with tempfile.TemporaryDirectory() as temp:
            root, preview = self.make_fixture(temp)
            data = json.loads(preview.read_text(encoding='utf-8'))
            data['lessons'][0]['content_html'] = '<p>تاقیکردنەوە: ١-B، ٢-C، ٣-A</p>'
            preview.write_text(json.dumps(data), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'structure/text leaked'):
                security.audit(root, preview)

    def test_rejects_answer_key_structure_in_learner_html(self):
        with tempfile.TemporaryDirectory() as temp:
            root, preview = self.make_fixture(temp)
            data = json.loads(preview.read_text(encoding='utf-8'))
            data['lessons'][0]['content_html'] += '<p>correctOption</p>'
            preview.write_text(json.dumps(data), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'leaked'):
                security.audit(root, preview)


    def test_rejects_true_false_answer_values_in_public_archive(self):
        with tempfile.TemporaryDirectory() as temp:
            root, preview = self.make_fixture(temp)
            archive = root / 'laki/archive'
            archive.mkdir(parents=True, exist_ok=True)
            (archive / 'review.md').write_text('## Assessment audit\\n1. Claim — ڕاست.\\n2. Claim — هەڵە.', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'Answer-key values remain'):
                security.audit(root, preview)


if __name__ == '__main__':
    unittest.main()
