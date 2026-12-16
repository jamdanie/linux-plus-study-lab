# 1. Find your way around the terminal

Your teammate left a note in a folder called notes. You open the folder, try to read the note and Linux says it can’t find it. You were looking right at it a second ago.

Let’s make that happen on purpose. [Open a terminal](../setup.md), the window where you type commands. Bash is the **shell**, the program that reads them. Type one line at a time and press Enter. If the prompt comes straight back, keep going. Several of these commands say nothing when they work.

## Leave yourself a note

```bash
lab=$(mktemp -d)
cd "$lab"
mkdir notes
printf '%s\n' 'Handoff: check the backup log.' > notes/handoff.txt
pwd
ls notes
```

You should see a path ending in a random folder name, then `handoff.txt`. Your folder name will differ from everyone else’s. That’s what `mktemp -d` does. We saved the path in a variable called `lab` so you can get back with `cd "$lab"`.

What did you just do? `mkdir` made the folder. `printf` wrote the message and `>` sent it into a file. A single `>` replaces existing contents, so stick to this practice file. The last two lines answer questions you’ll ask a lot.

- `pwd` means “Where am I?” It prints your **working directory**, the folder Bash is using right now.
- `ls notes` means “What’s in there?” Looking inside a folder leaves you where you are.

## Make the note disappear

First read it from here. Then change directories with `cd`. What do you think the last line will print?

```bash
cat notes/handoff.txt
cd notes
pwd
cat notes/handoff.txt
```

The first read works. The last one says **No such file or directory**. Look at the end of the path that `pwd` printed. You’re already in notes. Bash is looking for another notes folder inside it.

```bash
ls
cat handoff.txt
cat "$lab/notes/handoff.txt"
```

Both reads print the same message. A **relative path** starts where you stand. From inside notes, the filename is enough. An **absolute path** starts at the filesystem root, written `/`. On a typical Ubuntu setup, the saved path expands to something like `/tmp/tmp.XYZ/notes/handoff.txt`.

## Your turn

Move to the parent directory and read the handoff using a relative path. Which part of the path did you have to add back?

<details><summary>Check your answer</summary>

Use `cd ..`, then `cat notes/handoff.txt`. Two dots mean the parent directory. Use `pwd` to check where you landed. For help with a Bash built-in such as `cd`, try `help cd`. For a GNU utility such as `ls`, try `ls --help`.

</details>

[Command sheet](../commands.md) · [Review cards](../review/README.md#chapter-1) · [Next: search a log](02-logs.md) · [Terminal quiz](../review/README.md#terminal-quiz) `--topic chapter_01`
