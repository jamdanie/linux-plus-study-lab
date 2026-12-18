# I can see the note. Why can’t I read it?

**Ticket 14B · Simulated support shift · 10 minutes**

The technician who left for lunch wrote down which cable to replace. You can see a file called `note` in the rack folder. When you try to open it, Linux says “Permission denied.” You own both the folder and the file. How far along the path did Linux get?

Close the ticket when you can list the folder, enter it and read the original note. Keep both items read-only and private to the owner. The note should never be executable. You’re fixing access in a sandbox. Leave the real cables alone.

## Take the ticket

Use a regular account in a free Ubuntu installation or Ubuntu on Windows Subsystem for Linux (WSL). You need Bash and standard Linux tools including GNU coreutils and cmp. Use the Linux filesystem under /tmp. This exercise assumes ordinary mode bits without extra access control lists. Skip sudo. Root can read past the problem.

[Download the repository ZIP](https://github.com/jamdanie/linux-plus-study-lab/archive/refs/heads/main.zip) or use your checkout. Open a Bash terminal in the folder containing the top-level README. Keep this terminal open.

```bash
book=$PWD
game="$book/games/locked-note/ticket.sh"
room=$(bash "$game" start list) && cd "$room"
pwd
```

Look for a newly created path starting with `/tmp/locked-note.` before continuing. Each round uses its own folder.

## Make a bet

If the filename appears, will the next command print the message?

```bash
ls -1U --color=never rack
cat rack/note
stat -c '%A %a %n' rack
bash "$game" check
```

Expect `note`, then a permission error, then `dr-------- 400 rack` and a score of **1/4**. The checker returns a nonzero status while the ticket is open. You can keep trying.

The first command asks for names, one per line, with sorting and color turned off. A directory is a list of names. Its **read** bit lets you see that list. To follow a name to the object behind it, Linux needs **search** permission on the directory. That’s the bit marked `x`. On a regular file, the same letter means execute.

The first character of `dr--------` tells you this is a directory. The next three positions belong to you, the owner. You have `r--`. The remaining six positions belong to the group and everyone else. They’re empty.

Here’s the catch. Even `stat rack/note` has to get through rack. A failure there tells you very little about the file itself. [Trace the checks](../../visual/locked-note.md) if you’re stuck.

## Change one thing

Use `chmod` to change one permission on **rack**. In symbolic mode, `u` selects the owner and `+` adds a bit. Pick the letter. Predict which result below will change and which one will stay the same.

```bash
ls -1U --color=never rack
cat rack/note
stat -c '%A %a %n' rack rack/note
bash "$game" check
```

Can you explain why the message appeared even though nobody edited the note? Save your [ticket evidence](evidence.md) before leaving. [See a worked repair](solution.md).

## Switch seats

Run this block for a fresh round. Try opening the known path **before** listing the folder. Which command succeeds this time?

```bash
room=$(bash "$game" start known) && cd "$room"
cat rack/note
ls -1U --color=never rack
bash "$game" check
```

For the last round, replace `known` with `double`. Try your original repair. When the score stops halfway, use `stat` on both objects. What can you prove now that you couldn’t see before?

## Reset and cleanup

Run this from inside each round after saving your evidence. It checks the path, restores directory access and removes only the practice note and empty folders. If you already switched rounds, use your file manager to revisit earlier temporary folders.

```bash
if [[ $PWD == "$room" && $room == /tmp/locked-note.???????? && -d rack && ! -L rack ]]; then
    chmod 700 rack && rm -f rack/note && rmdir rack && cd "$book" && rmdir "$room"
fi
```

Repeat the setup for a clean start. [Quiz yourself](../../review/README.md#locked-note) · [Back to Chapter 14](../../chapters/14-creation-mask.md)
