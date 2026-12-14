# 18. Why did a failed inventory job say it succeeded?

**Support ticket · simulated rack inventory.** The morning report lists the west rack. The east feed was missing, but the job returned zero and replaced the last complete report. Find out how both happened. Close the ticket when two healthy feeds produce one sorted list, a missing feed raises an error and preserves the last good list, and two empty feeds produce a valid empty list.

## Reproduce the call

Use a Linux terminal with Bash, GNU coreutils, Git and Python 3. A regular account is enough. On Windows you can use Ubuntu in WSL, or open the [free Ubuntu browser playground](https://killercoda.com/playgrounds/scenario/ubuntu). In a new terminal, get the guide. If you already have a current checkout, start at its root and skip this first block.

```bash
git clone https://github.com/jamdanie/linux-plus-study-lab.git
cd linux-plus-study-lab
```

Keep this terminal open. The first line saves the location of the exercise files. The remaining commands create a temporary practice directory and a working copy of the broken script. To start over, return to the repo root and repeat this block.

```bash
kit="$PWD/games/report-publish"
work=$(mktemp -d)
cd "$work"
cp "$kit/starter.sh" publish.sh
printf '%s\n' R07 R03 R07 > west
printf '%s\n' R09 R03 > east
bash publish.sh west east report
cat report
cp report last-good
```

Expect three lines in order: R03, R07, R09. In the script, `$1` and `$2` are the two input filenames. `cat` reads them in order. A **pipe** sends its ordinary output to `sort -u`, which sorts the lines and keeps one of each. `LC_ALL=C` makes the comparison order predictable. The third argument, `$3`, names the published report.

## Change one thing

Predict the exit status and the IDs that will survive if only the east filename changes. An **exit status** is the number a command gives its caller. Zero normally signals success. An error message and a return code are separate observations.

```bash
mv east east.offline
bash publish.sh west east report
printf 'Publisher status: %s\n' "$?"
cat report
diff -u last-good report
```

Expect a missing-file message, status 0, and two IDs, R03 and R07. Read the line beginning `-R09` in the diff. The minus sign marks a line present in the saved report and absent from the new one. Capture `$?` immediately after the job because the next command replaces it.

Why zero? By default Bash reports the status of the last command in the pipeline. The reader failed after emitting west's rows. The sorter received those rows, sorted them and exited normally. Inspect both stages in Bash:

```bash
cat west east | LC_ALL=C sort -u > trial
printf 'Reader and sorter: %s\n' "${PIPESTATUS[*]}"
```

Expect `1 0` with GNU cat. Read left to right. Now predict what enabling **pipefail** will protect. The parentheses below run the setting in a separate shell so your terminal keeps its previous settings.

```bash
( set -o pipefail; cat west east | LC_ALL=C sort -u > trial )
printf 'Pipeline status: %s\n' "$?"
cat trial
```

The status changes to 1. The two west IDs still reach the file. Output redirection (`>`) opens and truncates an existing destination before the sorter writes to it. A correct failure status alone leaves a partial report on disk.

## Repair the job

Edit `publish.sh` in your practice directory. It takes three path arguments, including names with spaces. Keep the two feeds untouched. Publish sorted unique lines when both reads succeed. On a missing feed, return nonzero and leave the previous report intact. Empty feeds are allowed.

Think of a **staging file** as a private draft beside the published file. Where should the sort write while the input is still being checked? Which command should be allowed to replace the report? Trace the missing-feed run down the failure branch. The name the next shift opens should still point to the previous complete list.

```mermaid
flowchart TD
    A["Read feeds into staged output"] --> B{"Did both reads and the sort succeed?"}
    B -->|Yes| C["Rename staged output to report"]
    B -->|No| D["Discard staged output"]
    D --> E["Keep previous report and return failure"]
```

You can also have the sorter read the two inputs directly.

```bash
python3 "$kit/check.py" publish.sh
```

The starter earns 2/4. The checker runs your script with fresh temporary inputs and checks the status and bytes on disk. Each missed point has its own hint. Re-run after each edit. [Open one worked repair](../games/report-publish/solution.md).

## Replay with the west feed offline

Predict whether a repair that checks only the east filename will pass when west disappears. Run both rounds from the practice directory. Each starts with two healthy feeds, removes the named feed, then checks a valid empty inventory.

```bash
python3 "$kit/check.py" publish.sh --offline east
python3 "$kit/check.py" publish.sh --offline west
```

Record each score separately. If only one round passes, inspect where the script checks its first and second arguments. A working repair returns a failure and preserves the previous report whichever feed disappears.

## Close the ticket

With east still offline, restore the saved report and test your repaired script in the same terminal.

```bash
cp last-good report
bash publish.sh west east report
printf 'Failed run status: %s\n' "$?"
cmp last-good report && echo 'Last complete report preserved'
mv east.offline east
printf '%s\n' R12 >> east
bash publish.sh west east report
printf 'Recovered run status: %s\n' "$?"
cat report
```

Save the two statuses, the comparison message, and the four recovered IDs (R03, R07, R09, R12) in one terminal capture. Label it **Simulated rack inventory, real Bash output**. Under it, explain why the missing-feed run kept yesterday's report and which row proves the recovered run read today's east feed. `cmp` checks byte equality for the handoff. `diff -u` shows a teammate which lines changed.

[Review the decision cards](../review/README.md#chapter-18) · [Find another ticket](../games/README.md) · [Terminal quiz](../review/README.md#terminal-quiz) `--topic chapter_18`

## Try a different failure

[Protect yesterday's report during a failed decompression](../labs/gzip-preserve.md). Predict whether the old line survives when the input prints a complete record and the reader fails immediately afterward.
