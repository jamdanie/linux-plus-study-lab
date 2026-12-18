# Which command do I need?

Start with the question that sounds most like yours. Each row gives you a first command and a way to tell if it helped. The sample filenames come from the [command practice sheet](commands.md).

## I can’t find something

| Ask yourself | Yes | No |
| --- | --- | --- |
| Am I unsure where I am? | Run `pwd`. Does the last folder match where you meant to be? | Check the next row. |
| Do I know the folder I want? | Use `cd 'Day Shift'` from the game room, then `pwd`. | List nearby choices with `ls -A`. |
| Am I looking for a filename? | Use `find . -type f -name '*.log'`. Each result is a path. | Try the next row. |
| Do I remember a word inside the file? | Use `grep -n 'ERROR' backup.log`. Each result is a numbered line. | Read the first few lines with `head backup.log`. |

If the folder has a space, quote the whole path. If you’re already inside Day Shift, use `cat backup.log`. Adding Day Shift again makes Bash look one directory too deep.

## I need to send a report

| Question | Yes | No |
| --- | --- | --- |
| Should the label be the first word? | `grep '^ERROR ' backup.log` | `grep 'ERROR' backup.log` also finds mentions in a message. |
| Do I only need the number of matching lines? | `grep -c '^ERROR ' backup.log` | Keep the text for the handoff. |
| Does the old draft have to stay in the same file? | Append with `>>`. Check the last lines with `tail`. | Use `>` to replace a disposable draft. |
| Do repeated lines represent separate events? | Preserve their order in the report. | For a frequency summary, use `sort report.txt \| uniq -c`. |

## Something looks wrong

| Symptom | Ask first | Yes | No |
| --- | --- | --- | --- |
| No space left | Is Avail near zero in `df -h .`? | [Measure folders with du](chapters/03-storage.md). | [Check the free inode count](labs/inode-budget.md). |
| A report won’t open | Is it a symbolic link in `ls -l`? | [Inspect the target](chapters/16-broken-report.md). | [Check permissions](labs/permissions.md). |
| A log went quiet | Did the log just rotate? | [Trace the writer](chapters/21-log-shift.md). | [Check the process](chapters/04-processes.md). |
| A backup looks suspicious | Is it a gzip export? | [Test the stream](chapters/20-backup-triage.md). | [Compare against an approved digest](chapters/17-checksum.md) if one is available. |

[Try the missing note](chapters/01-terminal.md) · [Play First Shift](games/first-shift/README.md)

## I found the name but can’t open it

Start in a [Locked note round](games/locked-note/README.md). Replace rack and note with your own names only for inspection.

| Ask yourself | Yes | No |
| --- | --- | --- |
| Does `id -un` match the owner in `ls -ld rack`? | Read the owner’s first three bits. | Compare `id -Gn` with the directory group before choosing group or others. |
| Does that class have x on rack? | Inspect `stat -c '%U %G %A' rack/note`. | Path lookup can stop here. Record the directory mode. |
| Does the applicable class have r on the note? | If access still fails, record the exact error and check for additional restrictions such as ACLs. | You found a file read restriction. Check the ticket before changing it. |

Choose the class again for each object. The note can have a different owner from its folder.
