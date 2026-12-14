"""Reproducible simulated rack exports for the backup ticket."""
import gzip
from pathlib import Path
import tempfile
import argparse


def exports(rack):
    current = f"{rack} port=8\n".encode()
    old = f"{rack} port=7\n".encode()
    good = gzip.compress(current, mtime=0)
    stale = gzip.compress(old, mtime=0)
    # Drop the trailer. A reader may emit the entire line before detecting EOF.
    broken = good[:-8]
    files = [broken, stale, good] if rack == "R07" else [stale, good, broken]
    return current, dict(zip(("a.gz", "b.gz", "c.gz"), files))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rack", choices=["R07", "R12"])
    args = parser.parse_args()
    folder = Path(tempfile.mkdtemp(prefix="backup-triage-"))
    _, files = exports(args.rack)
    for name, data in files.items():
        (folder / name).write_bytes(data)
    print(folder)
