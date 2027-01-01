"""Run restore.py as a user would, then compare the saved file before and after."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RUN = {"name": "Morning run", "date": "2026-12-01"}
SWIM = {"name": "Swim", "date": "2026-12-02"}


class RestoreTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.backup = Path(folder.name) / "backup.json"
        self.saved = Path(folder.name) / "saved.json"
        self.saved.write_bytes(b'[{"name": "Old walk", "date": "2026-11-30"}]\n')

    def run_program(self):
        return subprocess.run(
            [sys.executable, str(PROGRAM), str(self.backup), str(self.saved)],
            capture_output=True, text=True,
        )

    def read_saved(self):
        """Return the saved file's exact bytes, or None if there is no file."""
        return self.saved.read_bytes() if self.saved.exists() else None

    def assert_restore_fails(self):
        before = self.read_saved()
        result = self.run_program()
        self.assertEqual(result.stdout, "Restore failed\n")
        self.assertEqual(result.stderr, "")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(self.read_saved(), before, "the saved file changed")

    def test_success(self):
        self.backup.write_text(json.dumps([RUN, SWIM]), encoding="utf-8")
        result = self.run_program()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout, "Restored 2 activities\n- Morning run\n- Swim\n")
        self.assertEqual(json.loads(self.read_saved()), [RUN, SWIM])

    def test_missing_date(self):
        self.backup.write_text(
            json.dumps([RUN, {"name": "Swim"}]), encoding="utf-8")
        self.assert_restore_fails()

    def test_empty_name(self):
        self.backup.write_text(
            json.dumps([RUN, {"name": "", "date": "2026-12-02"}]),
            encoding="utf-8")
        self.assert_restore_fails()

    def test_not_json(self):
        self.backup.write_text("not json", encoding="utf-8")
        self.assert_restore_fails()

    def test_empty_list(self):
        self.backup.write_text("[]", encoding="utf-8")
        self.assert_restore_fails()

    def test_missing_backup_file(self):
        self.assert_restore_fails()

    def test_invalid_entry_when_no_saved_file_exists(self):
        self.saved.unlink()
        self.backup.write_text(
            json.dumps([RUN, {"name": "Swim"}]), encoding="utf-8")
        self.assert_restore_fails()


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Usage: python test_restore.py VERSION_FOLDER")
    PROGRAM = Path(sys.argv.pop(1)).resolve() / "restore.py"
    unittest.main()
