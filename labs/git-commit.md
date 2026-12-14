# Audit the handoff after a local commit

Save the [4/4 ticket evidence](../chapters/19-git-handoff.md#capture-the-handoff) first. This optional follow-up moves HEAD in that disposable repository. Predict which file the new commit will contain.

```bash
git diff --cached --name-only
```

Continue only if the single line reads `rack.txt` and you are in the temporary lab. A plain commit records the index. Adding `-a` would also stage the tracked note's edit.

```bash
git commit -m 'Record approved rack port'
git log -2 --oneline
git diff HEAD~1 HEAD --name-only
git show HEAD:notes.txt
cat notes.txt
```

The log should show the handoff above the baseline. The comparison between the parent and the current commit lists only rack.txt. Git's committed note still reads `pending`. The working note still mentions the cable label. Capture those two lines next to the commit ID as evidence that the draft stayed local. Start a new ticket to return to the pre-commit challenge.
