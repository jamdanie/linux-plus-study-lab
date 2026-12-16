"""Make and check short, disposable Linux file-search tickets."""
import argparse
from pathlib import Path
from tempfile import mkdtemp


def ticket(shift):
    logs = {
        "Day Shift/backup.log": [
            "INFO backup started", "ERROR drive missing", "INFO ERROR alert sent",
            "ERROR copy skipped", "INFO retry queued",
        ],
        "Night Shift/backup.log": [
            "INFO no ERROR yet", "ERROR queue full", "WARN retry pending",
            "ERROR queue full", "ERROR retry limit reached",
        ],
    }
    target = f"{shift.title()} Shift/backup.log"
    originals = {name: "\n".join(lines) + "\n" for name, lines in logs.items()}
    originals[".ticket"] = f"Read {target}\nSave each line beginning with ERROR and a space. Keep repeats and order.\n"
    expected = [line for line in logs[target] if line.startswith("ERROR ")]
    return originals, expected


def start(shift):
    root = Path(mkdtemp(prefix="first-shift-"))
    originals, _ = ticket(shift)
    for name, contents in originals.items():
        path = root / name
        path.parent.mkdir(exist_ok=True)
        path.write_text(contents, encoding="utf-8")
    print(root)


def grade(root, shift):
    originals, expected = ticket(shift)
    intact = all((root / name).is_file() and not (root / name).is_symlink()
                 and (root / name).read_bytes() == contents.encode()
                 for name, contents in originals.items())
    report = root / "handoff.txt"
    saved = report.is_file() and not report.is_symlink() and report.stat().st_size > 0
    lines = report.read_bytes().decode(errors="replace").splitlines() if saved else []
    only_errors = bool(lines) and all(line.startswith("ERROR ") for line in lines)
    if not only_errors:
        hint = "Start each saved line with ERROR and a space. Leave out INFO and line numbers."
    elif set(lines) != set(expected):
        hint = "Read .ticket again. Compare the shift name and the messages with the selected log."
    elif len(lines) != len(expected):
        hint = "Count every occurrence. A repeat is a separate event. Check for extra appended copies too."
    else:
        hint = "Keep the order in which the messages occurred."
    return [
        (intact, "Original logs and ticket preserved", "Start a fresh round to recover the originals."),
        (saved, "Nonempty handoff.txt saved", "Save a regular file called handoff.txt beside .ticket."),
        (only_errors, "Only error records included", "Check the first word of every saved line."),
        (lines == expected, "Right shift, messages, order and repeats", hint),
    ]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["start", "check"])
    parser.add_argument("shift", choices=["day", "night"])
    args = parser.parse_args()
    if args.action == "start":
        start(args.shift)
    else:
        try:
            checks = grade(Path.cwd(), args.shift)
        except OSError as error:
            parser.exit(1, f"Check file access: {error}\n")
        for passed, label, hint in checks:
            print("PASS  " + label if passed else "HINT  " + hint)
        score = sum(passed for passed, _, _ in checks)
        print(f"{score}/4")
        raise SystemExit(int(score != len(checks)))
