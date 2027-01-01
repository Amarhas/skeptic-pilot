"""Run checklist.py as a user would, then open the file it saved."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class ChecklistTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.spec = Path(folder.name) / "spec.txt"
        self.output = Path(folder.name) / "checklist.txt"

    def run_program(self, spec_text):
        """Run the program on spec_text and return what it printed."""
        self.spec.write_text(spec_text, encoding="utf-8")
        result = subprocess.run(
            [sys.executable, str(PROGRAM), str(self.spec), str(self.output)],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def assert_saved(self, expected):
        self.assertEqual(self.output.read_text(encoding="utf-8"), expected)

    def test_all_valid(self):
        screen = self.run_program(
            "SHOULD: Dark mode\nMUST: Save progress\nSHOULD: Sounds\n")
        self.assert_saved(
            "[ ] OPTIONAL: Dark mode\n"
            "[ ] REQUIRED: Save progress\n"
            "[ ] OPTIONAL: Sounds\n")
        self.assertEqual(screen, "Done.\n")

    def test_misspelled_keyword(self):
        screen = self.run_program("MUST: Save progress\nMSUT: Work offline\n")
        self.assert_saved(
            "INCOMPLETE\nThese lines need review:\n"
            "  line 2: MSUT: Work offline\n\n"
            "[ ] REQUIRED: Save progress\n")
        self.assertEqual(screen, "Done. Lines that need review: 1\n")

    def test_two_keywords_on_one_line(self):
        screen = self.run_program(
            "MUST: Save progress SHOULD: Dark mode\n"
            "MUST: Log in MUST: Log out\n"
            "SHOULD: Sounds\n")
        self.assert_saved(
            "INCOMPLETE\nThese lines need review:\n"
            "  line 1: MUST: Save progress SHOULD: Dark mode\n"
            "  line 2: MUST: Log in MUST: Log out\n\n"
            "[ ] OPTIONAL: Sounds\n")
        self.assertEqual(screen, "Done. Lines that need review: 2\n")

    def test_keyword_with_no_text(self):
        screen = self.run_program("MUST:\nSHOULD:   \nMUST: Save progress\n")
        self.assert_saved(
            "INCOMPLETE\nThese lines need review:\n"
            "  line 1: MUST:\n"
            "  line 2: SHOULD:\n\n"
            "[ ] REQUIRED: Save progress\n")
        self.assertEqual(screen, "Done. Lines that need review: 2\n")

    def test_blank_line_before_flagged_line(self):
        screen = self.run_program(
            "MUST: Save progress\n\nMSUT: Work offline\nSHOULD: Dark mode\n")
        self.assert_saved(
            "INCOMPLETE\nThese lines need review:\n"
            "  line 3: MSUT: Work offline\n\n"
            "[ ] REQUIRED: Save progress\n"
            "[ ] OPTIONAL: Dark mode\n")
        self.assertEqual(screen, "Done. Lines that need review: 1\n")

    def test_empty_file(self):
        screen = self.run_program("")
        self.assertFalse(self.output.exists())
        self.assertEqual(
            screen,
            "Stopped: no checklist saved\n"
            "Reason: no valid lines. Lines that need review: 0\n"
            "Any existing output file was not changed.\n")

    def test_only_flagged_lines(self):
        screen = self.run_program("MSUT: Work offline\n\nhello\n")
        self.assertFalse(self.output.exists())
        self.assertEqual(
            screen,
            "Stopped: no checklist saved\n"
            "Reason: no valid lines. Lines that need review: 2\n"
            "Any existing output file was not changed.\n")

    def test_existing_file_is_not_changed(self):
        for spec_text in ["", "MSUT: Work offline\n"]:
            with self.subTest(spec_text=spec_text):
                self.output.write_bytes(b"an earlier checklist\n")
                screen = self.run_program(spec_text)
                self.assertEqual(
                    self.output.read_bytes(), b"an earlier checklist\n")
                self.assertIn("Stopped: no checklist saved", screen)
                self.assertNotIn("Done", screen)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Usage: python test_checklist.py VERSION_FOLDER")
    PROGRAM = Path(sys.argv.pop(1)).resolve() / "checklist.py"
    unittest.main()
