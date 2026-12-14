import gzip
from pathlib import Path
import tempfile
import unittest

from check import grade
from scenario import exports


class RecoveryTest(unittest.TestCase):
    def test_both_racks(self):
        for rack in ("R07", "R12"):
            with self.subTest(rack=rack), tempfile.TemporaryDirectory() as directory:
                folder = Path(directory)
                current, files = exports(rack)
                for name, data in files.items():
                    (folder / name).write_bytes(data)

                def score():
                    return sum(result for result, _, _ in grade(folder, rack))

                self.assertEqual(score(), 1)
                source = folder / "selected.gz"
                report = folder / "restored.txt"
                for data in files.values():
                    source.write_bytes(data)
                    try:
                        line = gzip.decompress(data)
                    except EOFError:
                        report.write_bytes(current)
                        self.assertEqual(score(), 2)
                    else:
                        report.write_bytes(line)
                        self.assertEqual(score(), 4 if line == current else 2)
                source.write_bytes(gzip.compress(current, mtime=0))
                report.write_bytes(current)
                (folder / "a.gz").unlink()
                self.assertEqual(score(), 3)
                report.unlink()
                report.symlink_to(source)
                self.assertEqual(score(), 2)
