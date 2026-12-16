# 2. Find the error inside a log

The note from Chapter 1 said to check the backup log. Now someone wants the errors in a message they can read on a phone. Sending the whole log would make them do the search all over again.

You remember two things. The filename ends in `.log`, and the lines you need begin with `ERROR`. Use `find` for the first clue and `grep` for the second. You can start here even if you skipped Chapter 1.

## Which file should you open?

Create two short logs in a fresh folder. Each quoted argument to `printf` becomes one line because the format ends in `\n`.

```bash
lab=$(mktemp -d)
cd "$lab"
mkdir logs
printf '%s\n' 'INFO started' 'ERROR destination missing' 'ERROR copy skipped' > logs/backup.log
printf '%s\n' 'INFO connected' > logs/network.log
find logs -type f -name '*.log'
```

Expect two paths, in either order. `-type f` selects regular files. Quoting `'*.log'` passes the pattern to `find` so the shell doesn't expand it first.

## What belongs in the message?

Before you run the next block, count the lines you’d send. Would you include the line that says the job started?

```bash
grep -n '^ERROR ' logs/backup.log
grep '^ERROR ' logs/backup.log > incident.txt
cat incident.txt
wc -l < incident.txt
```

Your teammate should receive just these two lines.

```text
ERROR destination missing
ERROR copy skipped
```

The first command shows where you found them, on lines 2 and 3. The caret anchors the match to the start of the line. The second command leaves line numbers out of the report so the reader gets the original messages. The last command reads the file through standard input and prints the number of lines: 2.

**What if you only need a count?** A pipe (`|`) sends the output of one command to the next command. Try `grep '^ERROR ' logs/backup.log | wc -l`. A redirect (`>`) sends output to a file. Choose the pipe for a quick count and the redirect when a teammate needs a report to read later.

**Try it without the steps.** Append a success message to the backup log. Verify that the file grew to four lines while the error count stayed at two.

<details><summary>Check your answer</summary>

```bash
printf '%s\n' 'INFO retry complete' >> logs/backup.log
wc -l < logs/backup.log
grep -c '^ERROR ' logs/backup.log
```

The results should be 4 and 2. The double arrow appends. A single arrow would replace the earlier evidence.

</details>

## Can you spot the false alarm?

[Take the first shift](../games/first-shift/README.md). This time two logs share a name, and an informational message mentions an error. You get a score and a hint after each attempt.

[Previous: terminal basics](01-terminal.md) · [Review cards](../review/README.md#chapter-2) · [Next: investigate storage](03-storage.md) · [Terminal quiz](../review/README.md#terminal-quiz) `--topic chapter_02`

## Find the most frequent event label

If the same error appears twice with an unrelated event in between, a straight count of adjacent lines misses the repeat. Preserve the original log for its timeline and sort a copy of the labels for counting. Work through the [three-row pipeline puzzle](../visual/pipeline-puzzle.md) to see exactly where the output changes.

## Read events from the same run

A success message can belong to a different job. In the [collector timeline](../games/service-failure.md), first cover the source column and read only the last event. Now uncover the source and timestamp. Does the apparent recovery still hold? In a live journal, filter by unit and boot before comparing events. [Try the journal lab](../labs/unit-journal.md).

## When a search misses the newest event

[Compare a direct append with a collector write](../labs/log-name.md). Search both the active log and the archive for the fresh event. If only the operator’s test reached the current file, trace the writer in [Chapter 21](21-log-shift.md).
