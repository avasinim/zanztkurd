import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from sanitize_laki_learner_drafts import SOURCE_KEY_MARKERS, sanitize


class LakiLearnerDraftSanitizerTests(unittest.TestCase):
    def test_removes_plain_sorani_answer_label(self):
        source = "## ڕاهێنان\nپرسیار: فۆنیم چییە؟\nوەڵام: یەکەی سیستەمی دەنگە.\n"
        cleaned = sanitize(source)
        self.assertIn("پرسیار:", cleaned)
        self.assertNotIn("وەڵام:", cleaned)
        self.assertFalse(SOURCE_KEY_MARKERS.search(cleaned))

    def test_removes_bold_sorani_answer_label(self):
        source = "پرسیار: فۆنیم چییە؟\n**وەڵام:** یەکەی سیستەمی دەنگە.\n"
        cleaned = sanitize(source)
        self.assertIn("پرسیار:", cleaned)
        self.assertNotIn("یەکەی سیستەمی دەنگە", cleaned)
        self.assertFalse(SOURCE_KEY_MARKERS.search(cleaned))

    def test_removes_answer_heading_and_following_section(self):
        source = "## ڕاهێنان\nپرسیار\n### وەڵام\nA. یەکەم\n## سەرچاوەکان\nکتێب\n"
        cleaned = sanitize(source)
        self.assertIn("پرسیار", cleaned)
        self.assertNotIn("A. یەکەم", cleaned)
        self.assertIn("## سەرچاوەکان", cleaned)

    def test_keeps_ordinary_discussion_of_the_word_answer(self):
        source = "## وانە\nوشەی وەڵام لە گفتوگۆدا بەکاردێت.\n"
        cleaned = sanitize(source)
        self.assertIn("وشەی وەڵام لە گفتوگۆدا", cleaned)


if __name__ == "__main__":
    unittest.main()
