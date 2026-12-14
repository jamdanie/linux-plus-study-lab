# Keep the cable note local

Run these commands inside the temporary ticket repository from [Chapter 19](../../chapters/19-git-handoff.md). They work from either the start or the 3/4 checkpoint.

```bash
git add -- rack.txt
git restore --staged -- notes.txt
git status --short
git show :rack.txt
cat notes.txt
bash "$kit/check.sh" "$side"
```

Expect ` M notes.txt` with a leading space and `M  rack.txt` with the M on the left. The index now takes the old note from HEAD. The working note still says `waiting for cable label`. The staged rack says `port 8` in west or `port 19` in east.

A second valid method is `git reset HEAD -- notes.txt` in place of the restore command. The path limits that reset to the note's index entry. With plain `git restore notes.txt`, the working file takes its content from the index. Once you have unstaged the draft, that command would discard the draft on disk.

[Collect your evidence](../../chapters/19-git-handoff.md#capture-the-handoff)
