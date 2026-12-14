# 20. Why did a damaged backup print the right port?

**Simulated support ticket.** The approved R07 cable record reads `R07 port=8`. Three compressed exports arrived after the move. One ended early in transit. Another was taken before the move. Recover the approved record, keep the original exports and show which file you trusted.

## Open the ticket

Use a free Ubuntu or WSL terminal with Bash, Python 3.9+, GNU gzip and coreutils. [Get the guide](../setup.md#run-the-quiz), then start at its root. All work happens in a fresh temporary folder. Keep the same terminal open.

```bash
guide=$PWD
kit="$guide/games/backup-triage"
rack=R07
work=$(python3 "$kit/scenario.py" "$rack") && cd "$work"
pwd
ls
python3 "$kit/check.py" "$rack"
```

Expect a.gz, b.gz and c.gz. The initial 1/4 means all three original files are intact as supplied, including the damaged one.

## Predict before reading

A **gzip stream** holds compressed bytes. Its **trailer** records a checksum and the original size modulo 2³². The reader can produce text before reaching the trailer. If the terminal prints the approved line, what status do you expect?

```bash
gzip -dc a.gz
printf 'Reader status %s\n' "$?"
gzip -t a.gz
printf 'Test status %s\n' "$?"
```

On this ticket, both commands fail. The first still prints `R07 port=8` along with an unexpected end-of-file diagnostic. `-d` decompresses and `-c` writes to standard output. The test option `-t` checks the stream without printing its contents. Read `$?` immediately after each command. An error on the screen and a line of output can arrive in either order.

## Change only the input

```bash
for file in a.gz b.gz c.gz; do
    if gzip -t "$file"; then
        printf '%s passed\n' "$file"
        zcat "$file"
    else
        printf '%s failed\n' "$file"
    fi
done
```

The Bash condition checks the test status before displaying a record. On Ubuntu, `zcat` decompresses to the terminal. Two files pass. Which one describes the wrong shift? Compare each port with the change ticket. A successful integrity check alone cannot tell you when a report was collected.

## Earn four points

Copy the complete, current export to `selected.gz`. Decompress that copy into `restored.txt` and retain all three originals. The checker grades the files, so any command sequence that produces the requested copies works.

```bash
python3 "$kit/check.py" "$rack"
```

[See the worked recovery](../games/backup-triage/solution.md) · [Trace the decision](../visual/backup-decision.md)

## Close and replay

```bash
gzip -t selected.gz && echo 'Stream passed'
cat restored.txt
python3 "$kit/check.py" "$rack"
```

Save the three candidate results, the recovered line and your score. Caption the screenshot **Simulated rack exports, real GNU gzip output**. Explain which file passed but held the old port and why you rejected a different file that printed the correct one. Physical cabling still needs independent confirmation.

For a new round use the commands below. The approved record is now `R12 port=8`. The file order changes. Repeat the loop and recovery. Set `rack=R07` instead for a clean reset.

```bash
rack=R12
work=$(python3 "$kit/scenario.py" "$rack") && cd "$work"
pwd
```

Return with `cd "$guide"`. After saving your evidence, remove the temporary folders you recorded with `pwd` using your file manager.

[Review Chapter 20](../review/README.md#chapter-20) · [Return to the chapters](../README.md#read-the-book)
