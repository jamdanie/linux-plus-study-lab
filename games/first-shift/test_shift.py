import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

GAME = Path(__file__).with_name("shift.py").resolve()


class HandoffTests(unittest.TestCase):
    def setUp(self):
        space = tempfile.TemporaryDirectory()
        self.addCleanup(space.cleanup)
        self.space = space.name

    def start(self, shift):
        self.shift = shift
        self.root = Path(subprocess.check_output(
            [sys.executable, GAME, "start", shift], text=True,
            env={**os.environ, "TMPDIR": self.space}).strip())
        self.report = self.root / "handoff.txt"

    def check(self, score):
        result = subprocess.run([sys.executable, GAME, "check", self.shift],
                                cwd=self.root, text=True, capture_output=True)
        self.assertEqual(result.returncode, int(score != 4), result.stderr)
        self.assertEqual(result.stdout.splitlines()[-1], f"{score}/4", result.stdout)
        return result.stdout

    def test_day_search_and_repair(self):
        self.start("day")
        self.check(1)
        for pattern, points in [("ERROR", 2), ("^ERROR ", 4)]:
            with self.report.open("w") as output:
                subprocess.run(["grep", pattern, "Day Shift/backup.log"],
                               cwd=self.root, stdout=output, check=True)
            self.check(points)
        (self.root / "Night Shift/backup.log").unlink()
        self.check(3)

    def test_night_repeats_and_order(self):
        self.start("night")
        self.report.write_text("ERROR queue full\nERROR retry limit reached\n")
        self.assertIn("repeat", self.check(3))
        self.report.write_text("ERROR retry limit reached\nERROR queue full\nERROR queue full\n")
        self.assertIn("order", self.check(3))
        self.report.write_text("ERROR queue full\nERROR queue full\nERROR retry limit reached")
        self.check(4)

    def test_wrong_shift_and_reset(self):
        self.start("night")
        self.report.write_text("ERROR drive missing\nERROR copy skipped\n")
        self.assertIn("shift name", self.check(3))
        old = self.root
        self.start("night")
        self.assertNotEqual(old, self.root)
        self.check(1)
