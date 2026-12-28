"""Tests for the isolated protected Laki lesson shell generator."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "build_laki_protected_shell_preview.py"
SPEC = importlib.util.spec_from_file_location("laki_shell_preview", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class ProtectedShellPreviewTests(unittest.TestCase):
    def test_builds_all_49_shells_outside_the_repository(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "preview"
            summary = MODULE.build(output)
            self.assertEqual(summary["status"], "test_only_protected_shell_preview_not_deployed")
            self.assertEqual(summary["courseCounts"], {"laki-course-1": 9, "laki-course-2": 40})
            self.assertEqual(summary["shellCount"], 49)
            self.assertTrue((output / "laki" / "laki-runtime.js").is_file())
            self.assertEqual(len(list(output.glob("laki-course-*-lesson-*.html"))), 49)
            saved = json.loads((output / "shell-preview-summary.json").read_text(encoding="utf-8"))
            self.assertFalse(saved["runtimeRegistration"])
            self.assertFalse(saved["databaseWrites"])

    def test_first_middle_and_last_shells_have_protected_contract(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "preview"
            MODULE.build(output)
            samples = [
                ("laki-course-1-lesson-01.html", "laki-course-1", None, "laki-course-1-lesson-02.html"),
                ("laki-course-2-lesson-20.html", "laki-course-2", "laki-course-2-lesson-19.html", "laki-course-2-lesson-21.html"),
                ("laki-course-2-lesson-40.html", "laki-course-2", "laki-course-2-lesson-39.html", None),
            ]
            for filename, course_id, previous, following in samples:
                page = (output / filename).read_text(encoding="utf-8")
                self.assertIn('name="robots" content="noindex,follow"', page)
                self.assertIn(f'data-laki-course-id="{course_id}"', page)
                self.assertIn(f'data-laki-lesson-key="{filename}"', page)
                self.assertIn(f'data-lesson-key="{filename}" aria-live="polite" aria-busy="true"', page)
                self.assertIn('src="script.js?', page)
                self.assertIn('src="laki/laki-runtime.js?', page)
                self.assertIn('id="lakiCompletion" hidden', page)
                if previous:
                    self.assertIn(f'href="{previous}"', page)
                if following:
                    self.assertIn(f'href="{following}"', page)

    def test_runtime_controller_uses_server_completion_not_local_storage(self):
        source = MODULE.CONTROLLER.read_text(encoding="utf-8")
        self.assertIn("window.markLessonComplete(courseId, lessonKey)", source)
        self.assertIn("new MutationObserver", source)
        self.assertNotIn("localStorage", source)
        self.assertNotIn("sessionStorage", source)


    def test_shell_controller_matches_existing_protected_page_runtime(self):
        site_script = (MODULE.ROOT / "script.js").read_text(encoding="utf-8")
        self.assertIn("async function markLessonComplete(courseId, lessonKey)", site_script)
        self.assertIn('sb.rpc("complete_lesson"', site_script)
        self.assertIn("async function loadProtectedLessonContent(sb,target)", site_script)
        self.assertIn('getAttribute("data-lesson-key")||target', site_script)
        self.assertIn('.eq("lesson_key",lessonKey)', site_script)
        self.assertIn("await loadProtectedLessonContent(got.sb,target)", site_script)
        self.assertIn(r"^laki-course-[12]-lesson-\\d{2}\\.html$", site_script)
        controller = MODULE.CONTROLLER.read_text(encoding="utf-8")
        self.assertIn("window.markLessonComplete(courseId, lessonKey)", controller)

    def test_manifest_stays_unregistered_and_preview_is_not_deployed(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "preview"
            MODULE.build(output)
            summary = json.loads((output / "shell-preview-summary.json").read_text(encoding="utf-8"))
            self.assertEqual(summary["status"], "test_only_protected_shell_preview_not_deployed")
            self.assertFalse(summary["runtimeRegistration"])
            self.assertFalse(summary["databaseWrites"])


if __name__ == "__main__":
    unittest.main()
