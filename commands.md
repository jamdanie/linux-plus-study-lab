# Linux commands for your first shift

If you remember the job but forget the command, [start with a yes-or-no question](choose.md). If you want to type along, open Bash in [a free Linux terminal](practice.md) and run the examples in order. The first block creates a tiny practice area. You can repeat it whenever you want a fresh start.

[Get around](#get-around) · [Search](#search-the-log) · [Save and compare](#save-and-compare) · [Check the computer](#check-the-computer) · [Get help](#get-help)

## Get around

**mktemp -d** creates a new temporary directory. **cd** changes the directory you’re working in. The first line saves the new path under the name room. The second takes you there.

```bash
room=$(mktemp -d)
cd "$room"
```

**pwd** prints your working directory. **ls** lists the names inside it. Try both. The empty listing is a good sign. You’ve got the place to yourself.

```bash
pwd
ls
```

**mkdir** creates a directory. Use `-p` to create missing parents too. To move into a folder called cmds inside a folder called new-folder, type the path after cd.

```bash
mkdir -p Desktop/new-folder/cmds
cd Desktop/new-folder/cmds
pwd
```

**cd ..** goes up one level. **cd -** returns to your previous directory and prints its name. Guess which one ends in cmds.

```bash
cd ..
pwd
cd -
```

**touch** creates an empty file if the name is new. On an existing file it updates timestamps. **ls -A** includes names beginning with a dot. Find the extra name in the second listing.

```bash
touch .ticket
ls
ls -A
```

## Search the log

**printf** writes formatted text. Here each item gets a new line. The single `>` creates or replaces the practice log. **cat** shows the whole thing.

```bash
printf '%s\n' 'INFO started' 'ERROR disk full' 'INFO ERROR alert sent' > backup.log
cat backup.log
```

**find** searches for files by properties such as name. **grep** searches inside the file. First find the path, then find the error. The caret means the match must start at the beginning of a line. The option `-n` adds the line number.

```bash
find "$room" -type f -name '*.log'
grep -n '^ERROR ' backup.log
```

Expect `2:ERROR disk full`. Remove the caret to see why the notification on line 3 can fool a quick search.

**head** shows the beginning. **tail** shows the end. **wc -l** counts newline characters. Use them to check how the run began, where it stopped and how many complete lines you have.

```bash
head -n 1 backup.log
tail -n 1 backup.log
wc -l < backup.log
```

## Save and compare

**tee** displays a result and saves a copy. The pipe sends matching lines to tee. **cp** gives you a second copy to edit.

```bash
grep '^ERROR ' backup.log | tee report.txt
cp report.txt draft.txt
```

**diff** shows which lines changed. **cmp** checks whether the files have identical bytes. Append one line with `>>`. Expect a plus sign beside the new line in the diff and an end-of-file message from cmp. Both return 1 for a difference.

```bash
printf '%s\n' 'ERROR disk full' >> draft.txt
diff -u report.txt draft.txt
cmp report.txt draft.txt
```

**sort** puts matching lines together. **uniq -c** counts adjacent repeats. **mv** renames or moves a file. The first command prints a count of 2. Renaming the draft leaves report.txt in place.

```bash
sort draft.txt | uniq -c
mv draft.txt 'night report.txt'
ls -l
```

## Check the computer

**whoami** prints your current effective username. **id** also lists numeric IDs and groups. If a teammate can open a file and you can’t, check which account you’re using.

```bash
whoami
id
```

**df** shows capacity on the filesystem holding the current directory. **du** totals the space used by the directory’s contents and the directory itself. Read Avail on the first line of data, then compare it with the small total from du.

```bash
df -h .
du -sh .
```

**ps** shows a process snapshot. Bash puts its own process ID in `$$`. Look for bash in the command column.

```bash
ps -p "$$" -o pid,comm
```

## Get help

**help** explains a Bash built-in. **command -v** shows how Bash resolves a command. Try the program’s own `--help` option for a quick reminder of its flags.

```bash
help cd | head -n 3
command -v grep
grep --help | head -n 3
```

Type `cd "$room"` to return to the practice folder. Record its exact path with `pwd` before leaving. You can remove that temporary folder later with your file manager.

[Play First Shift](games/first-shift/README.md) · [Find another topic](topic-directory.md)

## A filename appears but the file won’t open

Use these inside [the cable ticket](games/locked-note/README.md). These commands only inspect the path.

```bash
id -un
ls -ld rack
stat -c '%A %a %n' rack
namei -l rack/note
```

- `id -un` prints the current effective username. Look for that name in the owner column of the next line.
- `ls -ld` shows the folder itself. Drop the d and you’ll ask about the items inside it.
- `stat` prints the symbolic mode, numeric mode and name in that order. In the list round, look for `dr-------- 400 rack`.
- `namei -l` from util-linux walks the path one component at a time. Look for the last directory it could describe before the error. If namei is unavailable, inspect each parent with `ls -ld`.

Repeat after your repair. Which extra line can namei show now?
