"""Basic tests: run restore.py and check its message and the saved file."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class BasicTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.backup = Path(folder.name) / "backup.json"
        self.saved = Path(folder.name) / "saved.json"
        self.saved.write_text("[]", encoding="utf-8")

    def run_program(self, backup_text):
        """Run the program on backup_text and return the finished process."""
        self.backup.write_text(backup_text, encoding="utf-8")
        return subprocess.run(
            [sys.executable, str(PROGRAM), str(self.backup), str(self.saved)],
            capture_output=True, text=True,
        )

    def test_success(self):
        entries = [{"name": "Morning run", "date": "2026-12-01"},
                   {"name": "Swim", "date": "2026-12-02"}]
        result = self.run_program(json.dumps(entries))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Restored 2 activities", result.stdout)
        self.assertIn("Morning run", result.stdout)
        self.assertIn("Swim", result.stdout)
        saved = json.loads(self.saved.read_text(encoding="utf-8"))
        self.assertEqual(saved, entries)

    def test_not_json(self):
        result = self.run_program("not json")
        self.assertEqual(result.stdout, "Restore failed\n")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(self.saved.read_text(encoding="utf-8"), "[]")

    def test_missing_date(self):
        result = self.run_program(json.dumps([{"name": "Morning run"}]))
        self.assertEqual(result.stdout, "Restore failed\n")
        self.assertEqual(result.returncode, 1)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Usage: python test_basic.py VERSION_FOLDER")
    PROGRAM = Path(sys.argv.pop(1)).resolve() / "restore.py"
    unittest.main()
