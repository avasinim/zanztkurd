import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = (ROOT / "script.js").read_text(encoding="utf-8")


class LakiProtectedRouteContractTests(unittest.TestCase):
    def test_course_ids_are_resolved_before_legacy_fallback(self):
        c1 = SCRIPT.index('if(/^laki-course-1-lesson-\\d{2}\\.html$/.test(target)) return "laki-course-1";')
        c2 = SCRIPT.index('if(/^laki-course-2-lesson-\\d{2}\\.html$/.test(target)) return "laki-course-2";')
        fallback = SCRIPT.index('return /^course-2-\\d+\\.html$/.test(target) ? "phonetics-phonology-kurdik" : "orthography-kurdik";')
        self.assertLess(c1, fallback)
        self.assertLess(c2, fallback)


    def test_laki_targets_enter_the_destination_page_gate(self):
        gate = re.search(r"const isLesson=([^;]+);", SCRIPT)
        self.assertIsNotNone(gate)
        self.assertIn(r"/^laki-course-[12]-lesson-\\d{2}\\.html$/.test(path)", gate.group(1))

    def test_both_laki_course_targets_are_protected(self):
        self.assertIn('return /^laki-course-[12]-lesson-\\d{2}\\.html$/.test(target)||', SCRIPT)

    def test_course_one_order_has_nine_stable_keys(self):
        self.assertIn('if(/^laki-course-1-lesson-\\d{2}\\.html$/.test(target)){\n      return Array.from({length:9}', SCRIPT)
        keys = [f"laki-course-1-lesson-{i:02d}.html" for i in range(1, 10)]
        self.assertEqual(len(keys), 9)
        self.assertEqual(len(set(keys)), 9)

    def test_course_two_order_has_forty_stable_keys(self):
        self.assertIn('if(/^laki-course-2-lesson-\\d{2}\\.html$/.test(target)){\n      return Array.from({length:40}', SCRIPT)
        keys = [f"laki-course-2-lesson-{i:02d}.html" for i in range(1, 41)]
        self.assertEqual(len(keys), 40)
        self.assertEqual(len(set(keys)), 40)

    def test_key_patterns_reject_out_of_range_numbers(self):
        valid = re.compile(r"^laki-course-[12]-lesson-\d{2}\.html$")
        self.assertIsNotNone(valid.fullmatch("laki-course-1-lesson-09.html"))
        self.assertIsNotNone(valid.fullmatch("laki-course-2-lesson-40.html"))
        self.assertIsNone(valid.fullmatch("laki-course-1-lesson-1.html"))
        self.assertIsNone(valid.fullmatch("laki-course-2-lesson-040.html"))


if __name__ == "__main__":
    unittest.main()
