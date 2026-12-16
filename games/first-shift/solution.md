# The two lines worth sending

In the day room, anchor the search to the beginning of the line with `^`. The space after ERROR keeps a longer label such as ERRORS out of the report. One `>` replaces the draft. Two would add the corrections underneath the mistake.

```bash
grep '^ERROR ' 'Day Shift/backup.log' > handoff.txt
cat handoff.txt
python3 "$game" check "$shift_name"
```

Expect `ERROR drive missing` followed by `ERROR copy skipped`. That sequence gives the storage team a place to start. You’d need a later successful run to say the backup recovered.

## Night shift

After starting the [night round](README.md#try-night-shift-without-the-walkthrough), try a different tool. In awk, `$1` means the first field. When the comparison succeeds, awk prints the whole original line.

```bash
awk '$1 == "ERROR"' 'Night Shift/backup.log' > handoff.txt
cat handoff.txt
python3 "$game" check "$shift_name"
```

The two queue-full events and the retry-limit event give you three lines. Removing a repeat earns 3/4. For the summary you can run `sort handoff.txt | uniq -c` separately. The sorted view groups messages while the file keeps the timeline.
