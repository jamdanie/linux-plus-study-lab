# 21. Why is yesterday’s log still growing?

**Simulated support ticket.** The west collector stayed up during a log rotation. Its latest event landed in yesterday’s file. The operator wants the old events preserved and the next event in today’s file. Find where the collector is writing and prove it can append again.

## Start a free round

Use Ubuntu or WSL with Bash, Python 3.9+, GNU coreutils and Linux’s /proc filesystem. [Get the guide](../setup.md#run-the-quiz). From its top directory run this command on its own.

```bash
bash games/log-shift/start.sh west
```

You are now in a child Bash shell in a new temporary directory. Its prompt may look different. The shell plays the collector. It opened app.log, renamed it to app.log.1, created a new app.log and wrote a late event through the original open file. This models a rename-and-create rotation using ordinary files. The exercise needs no administrator rights or system service.

A **file descriptor** is a number a process uses to refer to an open file. Bash normally uses 0, 1 and 2 for input, output and errors. We use 3 for the collector. Predict which file contains the word late before you look.

```bash
pwd
tail -n 3 app.log app.log.1
ls -l /proc/$$/fd/3
stat -Lc '%d:%i %n' /proc/$$/fd/3 app.log app.log.1
python3 "$shift_kit/check.py"
```

Expect west ready in app.log and both west start and west late in app.log.1. The starting score is 2/4. The checker returns a nonzero status until all four checks pass.

## Follow the open file

`$$` expands to this shell’s process ID. In its fd directory, `ls -l` shows a link for descriptor 3 pointing at app.log.1. The link starts with `l-w` on the west ticket. The w indicates write access.

With `stat`, `-L` follows that link. The format prints the device number, inode number and name. An **inode** is a filesystem’s record for a file. Look for two identical device and inode pairs. Their actual numbers vary. On west, the first and last rows match. Renaming the file kept the original file open.

[Trace both paths in the diagram](../visual/log-writer.md). Predict what would happen if someone wrote directly to the new filename. Would descriptor 3 move?

## Repair the writer

Reopen descriptor 3 on app.log for append. In Bash, `exec` with just a redirection changes the current shell’s open files. The number belongs immediately before the redirection. Use the append operator to keep the ready line. [Open the worked repair](../games/log-shift/solution.md) if you need the syntax.

Run the checks below **after reopening**. Expect the first two rows to match and a score of 3/4. If the writer check fails, correct it before sending the event.

```bash
stat -Lc '%d:%i %n' /proc/$$/fd/3 app.log app.log.1
python3 "$shift_kit/check.py"
```

Send the following event once. The `>&3` redirects the output of printf through the collector’s open file. Running it twice creates a duplicate.

```bash
printf '%s verified\n' "$shift_rack" >&3
tail -n 3 app.log app.log.1
python3 "$shift_kit/check.py"
```

## Close the ticket

Capture the matching pairs before and after, both file tails and the 4/4 score. Label the screenshot **Simulated collector, real Linux file descriptors**. Explain why the archive still contains the late event, which file gained the verification line and how you checked that the writer can append. The checker inspects the current state. Your command transcript shows how the event got there.

## Replay on east

Type `exit` once to return to the guide. Launch a second case with the command below. Repeat the first inspection. This time the first two rows already match. Compare the first three characters of the link permissions with west. Can an open file point to the right place and still fail to accept output?

```bash
bash games/log-shift/start.sh east
```

To reset either case, leave the child shell and launch that case again. Every launch prints a new folder. After saving your evidence, remove only those recorded temporary folders with your file manager.

[Review six decisions](../review/README.md#chapter-21) · [Try the terminal quiz](../review/README.md#terminal-quiz) `--topic chapter_21` · [Chapter list](../README.md#read-the-book)
