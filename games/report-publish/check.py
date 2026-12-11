"""Grade a Bash publisher by running the learner's script on disposable feeds."""
import argparse
from pathlib import Path
import subprocess
import tempfile


def grade(script, directory, missing_feed):
    first = directory / "west feed"
    second = directory / "east feed"
    report = directory / "published report"
    first.write_text("R12\nR04\nR12\n")
    second.write_text("R20\nR04\n")

    def publish():
        return subprocess.run(
            ["bash", script, first, second, report], cwd=directory,
            capture_output=True, timeout=5
        ).returncode

    def matches(expected):
        return report.is_file() and report.read_bytes() == expected

    status = publish()
    checks = [("Merge both feeds, sort and remove duplicates",
               status == 0 and matches(b"R04\nR12\nR20\n"),
               "Use both input arguments. A successful run must write the sorted IDs once each.")]
    missing = first if missing_feed == "west" else second
    missing.unlink()
    print(f"Offline feed: {missing_feed}")
    previous = b"R03\nR09\n"
    report.write_bytes(previous)
    status = publish()
    checks.extend([
        ("Signal the missing feed", status != 0,
         "The last command in a pipeline can succeed after the first one fails."),
        ("Keep the previous report byte for byte", matches(previous),
         "Check where > opens the output. Stage the new report before replacing the old one.")
    ])
    first.write_bytes(b"")
    second.write_bytes(b"")
    report.write_bytes(previous)
    status = publish()
    checks.append(("Publish an empty inventory when both feeds exist and are empty",
                   status == 0 and matches(b""),
                   "An empty, readable feed is valid. A size test rejects it."))
    for label, passed, hint in checks:
        print(f"{'PASS' if passed else 'MISS'}  {label}")
        if not passed:
            print(f"      {hint}")
    score = sum(passed for _, passed, _ in checks)
    print(f"{score}/{len(checks)}")
    return int(score != len(checks))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("script", type=Path)
    parser.add_argument("--offline", choices=("west", "east"), default="east",
                        help="choose which feed disappears during the failure test")
    args = parser.parse_args()
    if not args.script.is_file():
        parser.error("Give the path to your publisher script.")
    with tempfile.TemporaryDirectory() as work:
        try:
            raise SystemExit(grade(args.script.resolve(), Path(work), args.offline))
        except subprocess.TimeoutExpired:
            parser.exit(1, "Publisher still running after five seconds. Read from the two feed arguments.\n")
