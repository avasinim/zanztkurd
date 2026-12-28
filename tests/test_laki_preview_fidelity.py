import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from audit_laki_preview_fidelity import compare_metrics, html_metrics, source_inline_metrics, source_metrics
from build_laki_runtime_preview import render_markdown


class LakiPreviewFidelityTests(unittest.TestCase):
    def test_unicode_numbered_lists_and_table_cells_match_rendered_html(self):
        source = """# Heading
١. Arabic-Indic numbered item
۲) Persian numbered item
- Unordered item

| Form | Note |
| --- | --- |
| `a|b` | value |
"""
        expected = source_metrics(source)
        expected.update(source_inline_metrics(source))
        rendered, errors = html_metrics(render_markdown(source))
        self.assertEqual(errors, [])
        self.assertEqual(expected["ol"], 1)
        self.assertEqual(expected["ul"], 1)
        self.assertEqual(expected["li"], 3)
        self.assertEqual(expected["table"], 1)
        self.assertEqual(expected["th"], 2)
        self.assertEqual(expected["td"], 2)
        self.assertEqual(compare_metrics(expected, rendered), [])

    def test_inline_markup_counts_match_rendered_html(self):
        source = """# Heading
**bold** *italic* ~~deleted~~ `code **not bold**` [safe link](https://example.com)
```text
**literal code**
```
"""
        inline_expected = source_inline_metrics(source)
        self.assertEqual(inline_expected, {"code": 2, "a": 1, "strong": 1, "em": 1, "del": 1})
        expected = source_metrics(source)
        expected.update(inline_expected)
        rendered, errors = html_metrics(render_markdown(source))
        self.assertEqual(errors, [])
        self.assertEqual(compare_metrics(expected, rendered), [])

    def test_reports_heading_or_list_item_loss(self):
        expected = {"h1": 1, "ul": 1, "li": 1}
        rendered, errors = html_metrics("<h1>Heading</h1><ul></ul>")
        self.assertEqual(errors, [])
        self.assertTrue(compare_metrics(expected, rendered))

    def test_detects_malformed_html_nesting(self):
        _, errors = html_metrics("<ul><li>item</ul>")
        self.assertTrue(errors)


if __name__ == "__main__":
    unittest.main()
