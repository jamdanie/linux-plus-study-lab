# Pause a draft for an urgent ticket

Start after earning 4/4 in [the rack ticket](../chapters/19-git-handoff.md). The rack edit is ready for review. You need to put only the note aside. Predict which edit will disappear from the working tree. A stash saves work locally, including a snapshot of the index.

```bash
git stash push -m 'Awaiting label' -- notes.txt
git stash show --name-only 'stash@{0}'
git diff --name-only 'stash@{0}^2' 'stash@{0}'
git status --short
cat notes.txt
```

The stash summary can list both files because the rack was already staged. The second comparison uses the stash’s saved index (its second parent) as the starting point. Only notes.txt differs from that snapshot. The status still lists the staged rack. The note on disk reads `pending`. To bring the draft back while retaining a recovery copy, apply the stash.

```bash
git stash apply 'stash@{0}'
git stash list
cat notes.txt
bash "$kit/check.sh" "$side"
```

Expect the stash to remain listed, the draft to mention the cable label and the score to return to 4/4. A successful `pop` would also remove the applied entry. Keep the saved copy in this disposable repo until you finish the ticket. Replay with a fresh ticket if the working files have changed.
