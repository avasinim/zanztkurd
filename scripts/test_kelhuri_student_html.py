import unittest
from validate_kelhuri_student_release import StudentHTML

class StudentHTMLTests(unittest.TestCase):
    def parse(self, html):
        parser = StudentHTML()
        parser.feed(html)
        return parser

    def test_void_elements_do_not_extend_main(self):
        page = self.parse('<html lang="ku"><main><p>دەق<br><img src="x"><meta name="x"></p></main><footer>footer</footer></html>')
        self.assertEqual(page._main_depth, 0)
        self.assertEqual(page.main_count, 1)
        self.assertTrue(page.main_text)

    def test_footer_text_does_not_count_as_main(self):
        page = self.parse('<main><img src="x"></main><footer>footer</footer>')
        self.assertFalse(page.main_text)

    def test_self_closing_void_element(self):
        page = self.parse('<main><img src="x" /></main><footer>footer</footer>')
        self.assertEqual(page._main_depth, 0)
        self.assertFalse(page.main_text)

    def test_nested_text_counts(self):
        page = self.parse('<main><section><p>دەق</p></section></main>')
        self.assertTrue(page.main_text)
        self.assertEqual(page._main_depth, 0)

if __name__ == "__main__":
    unittest.main()
