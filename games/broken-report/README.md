# The broken report

A shift lead opens current and gets “No such file or directory.” The approved inventory still exists. Restore the shortcut, give the owning group read access to the approved file, and preserve both records.

In Bash on Linux, start from the root of a downloaded and extracted copy of this repository. Keep the same terminal open.

```bash
cd games/broken-report
lab=$(bash start.sh)
echo "$lab"
ls -l "$lab" "$lab/reports"
bash check.sh "$lab"
```

You start with one point for the intact draft. Earn the remaining three by making current a relative symbolic link to reports/approved.txt, setting the approved file to 640 and reading the correct contents through current. Work only inside the printed temporary directory. The files beside start.sh are the originals the checker uses.

Run `bash check.sh "$lab"` after each change. To replay, run `lab=$(bash start.sh)` again. Each run creates a fresh practice directory.

[Hints](hints.md) · [Walkthrough](solution.md) · [Play the diagram round without a terminal](../../visual/report-pointer.md)
