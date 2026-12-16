# First shift · The backup that cried ERROR

You’re five minutes into your first shift. Your teammate wants the backup errors before calling the storage team. There are two files called backup.log. Someone also wrote the word ERROR in an all-clear message. Of course they did.

Your job is to find the shift note, pick the right log and send only the actual errors, in order. Leave the originals alone.

## Get the files

Use Bash and Python 3.9 or newer on Linux or Ubuntu in Windows Subsystem for Linux (WSL). [Get the guide once](../../setup.md#run-the-quiz). Start in the linux-plus-study-lab directory. Keep this terminal open so Bash remembers where the game lives.

```bash
game="$PWD/games/first-shift/shift.py"
shift_name=day
room=$(python3 "$game" start "$shift_name") && cd "$room"
pwd
ls
```

You should see Day Shift and Night Shift. Where’s the note? Predict what adding one option will reveal.

```bash
ls -A
cat .ticket
find . -type f -name 'backup.log'
```

A name starting with a dot is hidden from a plain listing. The note identifies the right shift. The two matching paths can appear in either order. Use quotes around a path with a space so Bash passes it as one name.

## Make a mistake on purpose

How many lines do you think the day team needs? Try a broad search and read what you’d be sending.

```bash
grep 'ERROR' 'Day Shift/backup.log' > handoff.txt
cat handoff.txt
python3 "$game" check "$shift_name"
```

Expect **2/4**. Three lines matched. One says `INFO ERROR alert sent`. That tells us someone got a notification. Counting it as another failure would make the incident sound worse.

Now change the search so ERROR must be the first word. Replace the draft with the corrected output. Keep the original wording. You can use any tool that gets you there.

[Look up a command](../../commands.md#search-the-log) · [Follow the yes-or-no map](../../choose.md) · [Reveal a worked repair](solution.md)

## Send the handoff

```bash
cat handoff.txt
wc -l < handoff.txt
python3 "$game" check "$shift_name"
```

On day shift you should see two errors and 4/4. Save the note, final report and score in a screenshot labeled **Simulated backup ticket, real Linux output**. Explain why you excluded the notification. Can you tell from these lines whether the retry succeeded? The last line in the original log only says it was queued.

## Try night shift without the walkthrough

```bash
shift_name=night
room=$(python3 "$game" start "$shift_name") && cd "$room"
cat .ticket
```

An error happened twice. Decide whether the second occurrence belongs in your report. Check it with the same scoring command. For another clean round, repeat the block with day or night. Each round creates a new temporary folder. Use `pwd` to record each location and remove those folders with your file manager when you’re done.

[Review the decisions](../../review/README.md#first-shift) · [Back to the book](../../README.md)
