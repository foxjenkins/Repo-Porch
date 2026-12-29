import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from porch import report, scan

class ChecklistTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def matches(self):
        return [title for title, found, _ in scan(self.folder) if found]

    def test_empty(self):
        self.assertEqual(self.matches(), [])

    def test_nested(self):
        for name in ("docs/ReadMe.rst", "LICENCE", ".github/workflows/check.yml",
                     "tests/unit/test_example.py", ".github/ISSUE_TEMPLATE/config.yml"):
            path = self.folder / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("example")
        self.assertEqual(self.matches(), ["Introduction", "License", "Automation", "Tests"])

    def test_ignore_empty_and_unrelated(self):
        (self.folder / "LICENSE").touch()
        (self.folder / "README.md.bak").write_text("ignored")
        self.assertEqual(self.matches(), [])

    def test_self(self):
        rows = scan(Path(__file__).resolve().parents[1])
        self.assertIn("9 of 9", report(rows))

    def test_no_overwrite(self):
        output = self.folder / "review.md"
        command = [sys.executable, "porch.py", str(self.folder), "-o", str(output)]
        subprocess.run(command, check=True)
        self.assertIn("0 of 9", output.read_text())
        self.assertNotIn(str(self.folder), output.read_text())
        output.write_text("keep")
        self.assertNotEqual(subprocess.run(command, capture_output=True).returncode, 0)
        self.assertEqual(output.read_text(), "keep")

    def test_missing(self):
        with self.assertRaises(NotADirectoryError):
            scan(self.folder / "missing")
