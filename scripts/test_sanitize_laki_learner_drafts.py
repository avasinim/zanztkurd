#!/usr/bin/env python3
"""Regression tests for the Laki learner-copy publication filter."""
from __future__ import annotations

import unittest

from sanitize_laki_learner_drafts import SOURCE_KEY_MARKERS, sanitize


class SanitizerTests(unittest.TestCase):
    def assert_no_key_markers(self, value: str) -> None:
        self.assertIsNone(SOURCE_KEY_MARKERS.search(value), value)

    def test_removes_answer_key_heading_section_and_preserves_next_section(self):
        source = (
            "# Lesson\nTeaching text\n"
            "## Answer Key\nCorrect answer: option A\n"
            "### Grading explanation\nBecause the source says so.\n"
            "## Learner examples\nKeep this example.\n"
        )
        result = sanitize(source)
        self.assertIn("Teaching text", result)
        self.assertIn("Learner examples", result)
        self.assertIn("Keep this example.", result)
        self.assertNotIn("Correct answer", result)
        self.assert_no_key_markers(result)

    def test_removes_bold_answer_key_block_until_next_heading(self):
        source = (
            "Lesson body.\n\n**Answer Key**\n1. A\n2. C\n"
            "## Learner practice\nKeep this practice.\n"
        )
        result = sanitize(source)
        self.assertIn("Lesson body.", result)
        self.assertIn("Keep this practice.", result)
        self.assertNotIn("1. A", result)
        self.assertNotIn("2. C", result)
        self.assert_no_key_markers(result)

    def test_removes_kurdish_answer_key_labels(self):
        source = (
            "دەقی وانە.\n"
            "کلیلی وەڵام: هەڵبژاردەی دووەم.\n"
            "وەڵامی ڕاست: ب.\n"
            "نمونەی خوێندنەوە.\n"
        )
        result = sanitize(source)
        self.assertIn("دەقی وانە.", result)
        self.assertIn("نمونەی خوێندنەوە.", result)
        self.assert_no_key_markers(result)

    def test_removes_inline_structured_key_fields_and_explanations(self):
        source = (
            "Prompt: choose one.\n"
            "correctOption: B\n"
            "grading_explanation: private rationale\n"
            "Option A: first choice\n"
        )
        result = sanitize(source)
        self.assertIn("Prompt: choose one.", result)
        self.assertIn("Option A: first choice", result)
        self.assertNotIn("correctOption", result)
        self.assertNotIn("private rationale", result)
        self.assert_no_key_markers(result)

    def test_normalizes_windows_newlines(self):
        result = sanitize("Lesson\r\nAnswer Key\r\nCorrect answer: A\r\n## Notes\r\nKeep\r\n")
        self.assertIn("Lesson", result)
        self.assertIn("## Notes", result)
        self.assertIn("Keep", result)
        self.assert_no_key_markers(result)


if __name__ == "__main__":
    unittest.main(verbosity=2)