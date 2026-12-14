"""Grade a recovery directory without modifying its contents."""
import argparse
import gzip
from pathlib import Path
from scenario import exports


def regular(path):
    return path.is_file() and not path.is_symlink()


def grade(folder, rack):
    current, files = exports(rack)
    source = folder / "selected.gz"
    report = folder / "restored.txt"
    originals = all(regular(folder / name) and (folder / name).read_bytes() == data
                    for name, data in files.items())
    selected = source.read_bytes() if regular(source) else None
    decoded = None
    if selected in files.values():
        try:
            decoded = gzip.decompress(selected)
        except (EOFError, gzip.BadGzipFile):
            pass
    return [
        (originals, "Original exports preserved", "Check the rack argument. Replay if an original was replaced."),
        (decoded is not None, "Intact supplied export selected", "Copy one original to selected.gz and test it with gzip -t."),
        (decoded == current,
         "Selected export matches the approved change", "Read the port in the selected file. A valid older export can pass gzip -t."),
        (regular(report) and report.read_bytes() == current, "Recovered line matches the ticket",
         "Compare restored.txt with the requested rack and port, including the final newline.")
    ]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rack", choices=["R07", "R12"])
    args = parser.parse_args()
    try:
        checks = grade(Path.cwd(), args.rack)
    except OSError as error:
        parser.exit(1, f"Check file access: {error}\n")
    for passed, label, hint in checks:
        print("PASS  " + label if passed else "MISS  " + hint)
    score = sum(passed for passed, _, _ in checks)
    print(f"{score}/{len(checks)}")
    raise SystemExit(int(score != len(checks)))
