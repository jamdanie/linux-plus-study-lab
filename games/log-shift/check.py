"""Inspect inherited descriptor 3 without writing a probe into the learner's log."""
import fcntl
import os
from pathlib import Path
import stat
import sys


def grade(rack):
    active = Path("app.log")
    archive = Path("app.log.1")
    original = f"{rack} start\n{rack} late\n".encode()
    ready = f"{rack} ready\n".encode()
    probe = f"{rack} verified\n".encode()
    flags = fcntl.fcntl(3, fcntl.F_GETFL)
    writer = os.fstat(3)
    target = active.lstat()
    archived = archive.lstat()
    if not all(stat.S_ISREG(item.st_mode) for item in (target, archived)):
        raise ValueError("Keep both log paths as regular files.")
    data = active.read_bytes()
    writable = (flags & os.O_ACCMODE) in (os.O_WRONLY, os.O_RDWR)
    return [
        (archive.read_bytes() == original, "Archive preserved",
         "Keep start and late in app.log.1. Replay if a probe went there."),
        (data.startswith(ready), "Ready line retained",
         "Opening with > clears the file. Restore the ready line or replay."),
        (os.path.samestat(writer, target) and writable and bool(flags & os.O_APPEND),
         "Writer appends to the active file",
         "Compare descriptor 3 with app.log. Reopen the active path for append."),
        (data == ready + probe, "Exactly one verification event follows ready",
         "Send one verified line through the repaired writer. Check spelling and duplicate lines.")
    ]


if __name__ == "__main__":
    rack = os.environ.get("shift_rack")
    if rack not in ("west", "east"):
        sys.exit("Start the ticket with bash games/log-shift/start.sh first.")
    try:
        checks = grade(rack)
    except (OSError, ValueError) as error:
        sys.exit(f"Check descriptor 3 and both files in the practice shell: {error}")
    for passed, label, hint in checks:
        print("PASS  " + label if passed else "MISS  " + hint)
    score = sum(passed for passed, _, _ in checks)
    print(f"{score}/{len(checks)}")
    sys.exit(int(score != len(checks)))
