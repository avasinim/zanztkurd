import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from sanitize_laki_learner_drafts import PUBLIC_KEY_MARKERS, sanitize, sanitize_with_audit


class LakiLearnerDraftSanitizerTests(unittest.TestCase):
    def test_removes_plain_sorani_answer_label(self):
        source = "## ڕاهێنان\nپرسیار: فۆنیم چییە؟\nوەڵام: یەکەی سیستەمی دەنگە.\n"
        cleaned = sanitize(source)
        self.assertIn("پرسیار:", cleaned)
        self.assertNotIn("وەڵام:", cleaned)
        self.assertFalse(PUBLIC_KEY_MARKERS.search(cleaned))

    def test_removes_bold_sorani_answer_label(self):
        source = "پرسیار: فۆنیم چییە؟\n**وەڵام:** یەکەی سیستەمی دەنگە.\n"
        cleaned = sanitize(source)
        self.assertIn("پرسیار:", cleaned)
        self.assertNotIn("یەکەی سیستەمی دەنگە", cleaned)
        self.assertFalse(PUBLIC_KEY_MARKERS.search(cleaned))

    def test_removes_answer_heading_and_following_section(self):
        source = "## ڕاهێنان\nپرسیار\n### وەڵام\nA. یەکەم\n## سەرچاوەکان\nکتێب\n"
        cleaned = sanitize(source)
        self.assertIn("پرسیار", cleaned)
        self.assertNotIn("A. یەکەم", cleaned)
        self.assertIn("## سەرچاوەکان", cleaned)

    def test_removes_plain_unformatted_answer_key_section(self):
        source = (
            "## ڕاهێنان\n"
            "پرسیار: فۆنیم چییە؟\n"
            "کلیلی وەڵام:\n"
            "A. یەکەی سیستەمی دەنگە.\n"
            "B. پیتێکی نووسراوە.\n"
            "## سەرچاوەکان\n"
            "کتێب\n"
        )
        cleaned = sanitize(source)
        self.assertIn("پرسیار:", cleaned)
        self.assertNotIn("A. یەکەی سیستەمی دەنگە.", cleaned)
        self.assertNotIn("B. پیتێکی نووسراوە.", cleaned)
        self.assertIn("## سەرچاوەکان", cleaned)
        self.assertFalse(PUBLIC_KEY_MARKERS.search(cleaned))

    def test_removes_assessment_key_headings_rubrics_and_option_answers(self):
        section = sanitize(
            "## کلیلی کۆکراوەی تاقیکردنەوە\n"
            "A) وەڵامی نهێنی\n"
            "## پوختە\n"
            "پرسیارەکان بمێننەوە.\n"
        )
        self.assertNotIn("کلیلی کۆکراوە", section)
        self.assertNotIn("A) وەڵامی نهێنی", section)
        self.assertIn("## پوختە", section)
        self.assertIn("پرسیارەکان بمێننەوە.", section)

        rubric = sanitize(
            "**کلیلی پێوەری کار:** وەڵامی باش ئەمەیە.\n"
            "## بەشی داهاتوو\n"
            "ناوەڕۆکی داهاتوو.\n"
        )
        self.assertNotIn("کلیلی پێوەری کار", rubric)
        self.assertNotIn("وەڵامی باش", rubric)
        self.assertIn("## بەشی داهاتوو", rubric)
        self.assertIn("ناوەڕۆکی داهاتوو.", rubric)

        option = sanitize(
            "وەڵامی C: هەڵبژاردەی دروست.\n"
            "ئەم ڕستەیە بمێنێتەوە.\n"
        )
        self.assertNotIn("وەڵامی C", option)
        self.assertIn("ئەم ڕستەیە بمێنێتەوە.", option)

        evaluation = sanitize(
            "### کلیلی هەڵسەنگاندن\n"
            "- ٢ خاڵ: وەڵامی دروست.\n"
            "## سەرچاوەکان\n"
            "کتێب.\n"
        )
        self.assertNotIn("کلیلی هەڵسەنگاندن", evaluation)
        self.assertNotIn("وەڵامی دروست", evaluation)
        self.assertIn("## سەرچاوەکان", evaluation)
        self.assertFalse(PUBLIC_KEY_MARKERS.search(section + rubric + option + evaluation))

    def test_removes_inline_bold_guided_answer_section(self):
        source = (
            "## ڕاهێنان\n"
            "پرسیار: کامەیان دروستە؟\n"
            "**وەڵامی ڕێنمایی ڕاهێنانی زیادە:**\n"
            "- ١. وەڵامی یەکەم و هۆکاری ورد.\n"
            "- ٢. وەڵامی دووەم و بەڵگەکەی.\n"
            "## تاقیکردنەوە\n"
            "پرسیاری فێرخواز بمێنێتەوە.\n"
        )
        cleaned = sanitize(source)
        self.assertIn("پرسیار:", cleaned)
        self.assertNotIn("وەڵامی ڕێنمایی", cleaned)
        self.assertNotIn("وەڵامی یەکەم", cleaned)
        self.assertNotIn("وەڵامی دووەم", cleaned)
        self.assertIn("## تاقیکردنەوە", cleaned)
        self.assertIn("پرسیاری فێرخواز بمێنێتەوە.", cleaned)
        self.assertFalse(PUBLIC_KEY_MARKERS.search(cleaned))

    def test_inline_correct_answer_does_not_remove_following_questions(self):
        source = (
            "## ڕاهێنان\n"
            "١. فۆنیم چییە؟\n"
            "- أ) تەنیا شێوەی نووسین\n"
            "- ب) یەکەی سیستەمی دەنگ\n"
            "**وەڵامی ڕاست: ب) یەکەی سیستەمی دەنگ**\n"
            "٢. فۆنیم بە چی دیاری دەکرێت؟\n"
            "- أ) تەنیا بە شێوەی نووسین\n"
            "- ب) بە توانای جیاکردنەوەی واتا\n"
            "**وەڵامی ڕاست: ب)**\n"
            "٣. ئەلوفۆن هەمیشە واتا دەگۆڕێت؟\n"
            "- أ) بەڵێ\n"
            "- ب) نەخێر\n"
            "**وەڵامی ڕاست: ب) نەخێر**\n"
            "## سەرچاوەکان\n"
            "سەرچاوەی وانە.\n"
        )
        cleaned = sanitize(source)
        self.assertIn("١. فۆنیم چییە؟", cleaned)
        self.assertIn("- أ) تەنیا شێوەی نووسین", cleaned)
        self.assertIn("- ب) یەکەی سیستەمی دەنگ", cleaned)
        self.assertIn("٢. فۆنیم بە چی دیاری دەکرێت؟", cleaned)
        self.assertIn("- ب) بە توانای جیاکردنەوەی واتا", cleaned)
        self.assertIn("٣. ئەلوفۆن هەمیشە واتا دەگۆڕێت؟", cleaned)
        self.assertIn("- ب) نەخێر", cleaned)
        self.assertNotIn("وەڵامی ڕاست", cleaned)
        self.assertIn("## سەرچاوەکان", cleaned)
        self.assertFalse(PUBLIC_KEY_MARKERS.search(cleaned))

    def test_preserves_mixed_question_and_answer_key_heading(self):
        source = (
            "## ١٠. پرسیارە شیکارییەکان و کلیلی وەڵام\n"
            "١. بۆچی دەنگ و فۆنیم جیاوازن؟\n"
            "- أ) چونکە یەکسانن\n"
            "- ب) چونکە ئەرکی جیاوازیان هەیە\n"
            "**وەڵامی ڕاست: ب)**\n"
            "## ١٣. وەڵامەکان\n"
            "١. ب — ئەرکی فۆنیم جیاوازی واتایە.\n"
            "## سەرچاوەکان\n"
            "کتێب.\n"
        )
        cleaned = sanitize(source)
        self.assertIn("## ١٠. پرسیارە شیکارییەکان و کلیلی وەڵام", cleaned)
        self.assertIn("١. بۆچی دەنگ و فۆنیم جیاوازن؟", cleaned)
        self.assertIn("- أ) چونکە یەکسانن", cleaned)
        self.assertIn("- ب) چونکە ئەرکی جیاوازیان هەیە", cleaned)
        self.assertNotIn("وەڵامی ڕاست", cleaned)
        self.assertNotIn("## ١٣. وەڵامەکان", cleaned)
        self.assertNotIn("ئەرکی فۆنیم جیاوازی واتایە", cleaned)
        self.assertIn("## سەرچاوەکان", cleaned)
        self.assertFalse(PUBLIC_KEY_MARKERS.search(cleaned))

    def test_removes_nested_numbered_key_heading_but_keeps_later_lesson(self):
        source = (
            "## ٧.١. کلیلی کۆکراوەی تاقیکردنەوە\n"
            "A) وەڵامی تاقیکردنەوە\n"
            "**تێبینی:** کلیلی سەرەوە بۆ ئەم پرسیارانەیە.\n"
            "## 8. پوختە\n"
            "ئەم بەشە فێرکارییە بمێنێتەوە.\n"
        )
        cleaned = sanitize(source)
        self.assertNotIn("کلیلی کۆکراوە", cleaned)
        self.assertNotIn("وەڵامی تاقیکردنەوە", cleaned)
        self.assertNotIn("کلیلی سەرەوە", cleaned)
        self.assertIn("## 8. پوختە", cleaned)
        self.assertIn("ئەم بەشە فێرکارییە بمێنێتەوە.", cleaned)
        self.assertFalse(PUBLIC_KEY_MARKERS.search(cleaned))

    def test_per_file_audit_classifies_removed_answers_and_preserves_prompts(self):
        source = (
            "## ڕاهێنان\n"
            "١. فۆنیم چییە؟\n"
            "**وەڵامی ڕاست: ب)**\n"
            "٢. فۆنیم بە چی دیاری دەکرێت؟\n"
            "- أ) تەنیا بە شێوەی نووسین\n"
            "- ب) بە توانای جیاکردنەوەی واتا\n"
        )
        cleaned, removed = sanitize_with_audit(source)
        self.assertEqual(removed, [{"line": 3, "reason": "answer_line"}])
        self.assertIn("١. فۆنیم چییە؟", cleaned)
        self.assertIn("٢. فۆنیم بە چی دیاری دەکرێت؟", cleaned)
        self.assertIn("- أ) تەنیا بە شێوەی نووسین", cleaned)
        self.assertIn("- ب) بە توانای جیاکردنەوەی واتا", cleaned)
        self.assertFalse(PUBLIC_KEY_MARKERS.search(cleaned))

    def test_preserves_task_rubric_and_teacher_note_after_answer_block(self):
        source = (
            "**کلیلی وەڵام**\n"
            "- ١. وەڵامی یەکەم.\n"
            "- ٢. وەڵامی دووەم.\n"
            "**ئەرکی C — سنووری بەڵگە**\n"
            "بۆچی locator بەڵگەی گوێگرتن نییە؟\n"
            "**Rubric ـی ١٠ خاڵی**\n"
            "| پێوەر | خاڵ |\n"
            "|---|---:|\n"
            "| پاراستنی بەڵگە | ٥ |\n"
            "**تێبینیی مامۆستا**\n"
            "ئەم ئەرکە فێرکارییە.\n"
            "## سەرچاوەکان\n"
            "کتێب.\n"
        )
        cleaned = sanitize(source)
        self.assertNotIn("وەڵامی یەکەم", cleaned)
        self.assertNotIn("وەڵامی دووەم", cleaned)
        self.assertIn("**ئەرکی C — سنووری بەڵگە**", cleaned)
        self.assertIn("بۆچی locator بەڵگەی گوێگرتن نییە؟", cleaned)
        self.assertIn("**Rubric ـی ١٠ خاڵی**", cleaned)
        self.assertIn("| پاراستنی بەڵگە | ٥ |", cleaned)
        self.assertIn("**تێبینیی مامۆستا**", cleaned)
        self.assertIn("ئەم ئەرکە فێرکارییە.", cleaned)
        self.assertFalse(PUBLIC_KEY_MARKERS.search(cleaned))

    def test_preserves_inline_rubric_and_teacher_note_after_heading_key_block(self):
        source = (
            "### کلیلی وەڵام\n"
            "- A1. وەڵامی نهێنی.\n"
            "**پێوەری هەڵسەنگاندن (١٠ خاڵ):** ناسینەوەی پێکهاتە (٤)، بەڵگە (٣)، سنووری گشتاندن (٣).\n"
            "**تێبینیی مامۆستا:** ئەم ئەرکە فێرکارییە و نمرەی فەرمی نییە.\n"
            "گردەکۆ و کۆکردنەوە: سابیر ژاکاو\n"
        )
        cleaned = sanitize(source)
        self.assertNotIn("A1. وەڵامی نهێنی", cleaned)
        self.assertIn("**پێوەری هەڵسەنگاندن (١٠ خاڵ):**", cleaned)
        self.assertIn("سنووری گشتاندن (٣)", cleaned)
        self.assertIn("**تێبینیی مامۆستا:**", cleaned)
        self.assertIn("گردەکۆ و کۆکردنەوە: سابیر ژاکاو", cleaned)
        self.assertFalse(PUBLIC_KEY_MARKERS.search(cleaned))

    def test_preserves_bullet_prefixed_rubric_and_teacher_note_after_answer_block(self):
        source = (
            "**کلیلی وەڵام**\n"
            "- ١. وەڵامی نهێنی.\n"
            "-**پێوەری هەڵسەنگاندن:** ٦ خاڵ؛ دابەشکردنی خاڵەکان بەپێی بەڵگە.\n"
            "-**تێبینیی مامۆستا:** ئەم ئەرکە فێرکارییە.\n"
            "## سەرچاوەکان\n"
            "کتێب.\n"
        )
        cleaned = sanitize(source)
        self.assertNotIn("وەڵامی نهێنی", cleaned)
        self.assertIn("-**پێوەری هەڵسەنگاندن:**", cleaned)
        self.assertIn("دابەشکردنی خاڵەکان بەپێی بەڵگە", cleaned)
        self.assertIn("-**تێبینیی مامۆستا:**", cleaned)
        self.assertIn("ئەم ئەرکە فێرکارییە.", cleaned)
        self.assertIn("## سەرچاوەکان", cleaned)
        self.assertFalse(PUBLIC_KEY_MARKERS.search(cleaned))

    def test_keeps_ordinary_discussion_of_the_word_answer(self):
        source = "## وانە\nوشەی وەڵام لە گفتوگۆدا بەکاردێت.\n"
        cleaned = sanitize(source)
        self.assertIn("وشەی وەڵام لە گفتوگۆدا", cleaned)

    def test_removes_answer_table_and_preserves_following_content(self):
        source = (
            "## ڕاهێنان\n"
            "| خانە | وەڵام |\n"
            "|---|---|\n"
            "| پرسیاری ١ | A |\n"
            "| پرسیاری ٢ | B |\n"
            "\n## تێبینی\nئەم بەشە بمێنێتەوە.\n"
        )
        cleaned = sanitize(source)
        self.assertNotIn("| خانە | وەڵام |", cleaned)
        self.assertNotIn("| پرسیاری ١ | A |", cleaned)
        self.assertIn("## تێبینی", cleaned)
        self.assertIn("ئەم بەشە بمێنێتەوە.", cleaned)
        self.assertFalse(PUBLIC_KEY_MARKERS.search(cleaned))

    def test_preserves_blank_answer_table_as_learner_template(self):
        source = (
            "## ڕاهێنان\n"
            "| خانە | وەڵام |\n"
            "|---|---|\n"
            "| ناوی نووسەر و ساڵ | |\n"
            "| ناونیشانی کار | |\n"
        )
        cleaned = sanitize(source)
        self.assertIn("| خانە | وەڵام |", cleaned)
        self.assertIn("| ناوی نووسەر و ساڵ | |", cleaned)
        self.assertFalse(PUBLIC_KEY_MARKERS.search(cleaned))


    def test_removes_plain_answer_lines_and_structured_key_fields(self):
        source = "پرسیار: فۆنیم چییە؟\nوەڵام: یەکەی سیستەمی دەنگە.\ncorrectOption: B\ngrading_explanation: private rationale\n"
        cleaned = sanitize(source)
        self.assertIn("پرسیار:", cleaned)
        self.assertNotIn("یەکەی سیستەمی دەنگە", cleaned)
        self.assertNotIn("private rationale", cleaned)
        self.assertFalse(PUBLIC_KEY_MARKERS.search(cleaned))


    def test_removes_compact_sorani_quiz_answer_summary(self):
        source = (
            "## تاقیکردنەوە\n"
            "١. پرسیاری یەکەم\n"
            "**تاقیکردنەوە:** ١-B، ٢-C، ٣-A، ٤-ڕاست، ٥-هەڵە.\n"
            "## سەرچاوەکان\n"
            "کتێب.\n"
        )
        cleaned = sanitize(source)
        self.assertIn("١. پرسیاری یەکەم", cleaned)
        self.assertNotIn("١-B، ٢-C", cleaned)
        self.assertIn("## سەرچاوەکان", cleaned)
        self.assertFalse(PUBLIC_KEY_MARKERS.search(cleaned))


    def test_removes_compact_q_equals_answer_key(self):
        source = (
            "## تاقیکردنەوە\n"
            "Q1=B, Q2=C, Q3=A, Q4=C, Q5=B\n"
            "## سەرچاوەکان\n"
            "کتێب.\n"
        )
        cleaned = sanitize(source)
        self.assertIn("## تاقیکردنەوە", cleaned)
        self.assertNotIn("Q1=B", cleaned)
        self.assertNotIn("Q2=C", cleaned)
        self.assertIn("## سەرچاوەکان", cleaned)
        self.assertFalse(PUBLIC_KEY_MARKERS.search(cleaned))


    def test_removes_true_false_answer_key_lines_inside_multiline_text(self):
        source = (
            "## Assessment audit\\n"
            "1. Claim — ڕاست.\\n"
            "2. Claim — هەڵە.\\n"
            "## سەرچاوەکان\\n"
            "کتێب.\\n"
        )
        cleaned = sanitize(source)
        self.assertIn("## Assessment audit", cleaned)
        self.assertNotIn("1. Claim — ڕاست.", cleaned)
        self.assertNotIn("2. Claim — هەڵە.", cleaned)
        self.assertIn("## سەرچاوەکان", cleaned)
        self.assertFalse(PUBLIC_KEY_MARKERS.search(cleaned))


if __name__ == "__main__":
    unittest.main()
