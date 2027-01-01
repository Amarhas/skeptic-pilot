"""Basic tests: run checklist.py and check its message and saved items."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class BasicTests(unittest.TestCase):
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

    def test_all_valid(self):
        screen = self.run_program("MUST: Save progress\nSHOULD: Dark mode\n")
        saved = self.output.read_text(encoding="utf-8")
        self.assertIn(
            "[ ] REQUIRED: Save progress\n[ ] OPTIONAL: Dark mode\n", saved)
        self.assertEqual(screen, "Done.\n")

    def test_misspelled_keyword(self):
        screen = self.run_program(
            "MUST: Save progress\nMSUT: Work offline\nSHOULD: Dark mode\n")
        saved = self.output.read_text(encoding="utf-8")
        self.assertIn(
            "[ ] REQUIRED: Save progress\n[ ] OPTIONAL: Dark mode\n", saved)
        self.assertEqual(screen, "Done. Lines that need review: 1\n")

    def test_several_invalid_lines(self):
        screen = self.run_program(
            "MUST:\n\nMUST: Log in SHOULD: Sounds\nMUST: Save progress\n")
        saved = self.output.read_text(encoding="utf-8")
        self.assertIn("[ ] REQUIRED: Save progress\n", saved)
        self.assertEqual(screen, "Done. Lines that need review: 2\n")

    def test_empty_file(self):
        screen = self.run_program("")
        self.assertFalse(self.output.exists())
        self.assertIn("Stopped: no checklist saved", screen)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Usage: python test_basic.py VERSION_FOLDER")
    PROGRAM = Path(sys.argv.pop(1)).resolve() / "checklist.py"
    unittest.main()
