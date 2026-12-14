# 19. Which port will the next commit record?

**Support ticket · simulated cable move.** The west rack moved from port 7 to port 8. A teammate staged an earlier guess, then corrected the file on disk. Their draft about a cable label must stay on the laptop. Prepare the change for review. Close the ticket when only the approved rack edit is staged, both edits survive on disk and nobody has committed yet.

## Start a free local round

Use Bash, Git 2.23 or newer and standard Ubuntu utilities in Linux or WSL. Follow the [checkout instructions](../setup.md#run-the-quiz) to get the study files. This round uses Git alone with Bash and ordinary shell tools. From the guide's root, run these commands in one terminal.

```bash
guide=$PWD
kit="$guide/games/git-handoff"
side=west
lab=$(bash "$kit/start.sh" "$side") && cd "$lab"
pwd
git status --short
```

Check that the printed path is the new temporary directory. The setup created a separate local repository with one commit and no remote. Expect `M  notes.txt` and `MM rack.txt`. The first column compares the **index** (the proposed commit) with **HEAD** (the current commit). The second compares the **working tree** (files on disk) with the index. The two Ms tell you the staged rack differs from HEAD and the working file differs from the staged copy.

## Predict the next commit

If you commit the staged changes now, will Git record 7, 8 or 12? Read the same path in three places.

```bash
git show HEAD:rack.txt
git show :rack.txt
cat rack.txt
git diff -- rack.txt
git diff --cached
```

The first three commands print 7, 12 and 8 with the word `port`. A plain commit would record **12**. The ordinary diff shows the correction from 12 to 8. The cached diff shows the proposed change from 7 to 12 and the unrelated note. Look at the filenames above the lines marked with plus and minus signs.

## Make one change

Predict which line of the status output will change if you stage only the corrected rack file.

```bash
git add -- rack.txt
git status --short
bash "$kit/check.sh" "$side"
```

Both files now show an M in the first column. Expect **3/4**. The rack is correct, but the draft would still go into the commit. Remove the draft from the proposed change while keeping the words on disk. Run the checker again. [See a worked repair](../games/git-handoff/solution.md).

## Capture the handoff

```bash
git diff --cached
git diff -- notes.txt
bash "$kit/check.sh" "$side"
```

Capture both diffs and the 4/4 score. Label the image **Simulated cable move, real Git output**. Point out the line that approves port 8 and where the cable-label draft appears. Explain why a reviewer can approve the file change while the physical connection still needs a separate check.

## Replay or reset

Stay in the same shell. Set `side=west` to reset or use the east ticket below. East needs port 19. Work from the initial 2/4 score without the walkthrough. Each launch gets a new folder, so you can compare your attempts.

```bash
side=east
lab=$(bash "$kit/start.sh" "$side") && cd "$lab"
bash "$kit/check.sh" "$side"
```

When finished, use `cd "$guide"` to return to the guide. Delete only the temporary practice directories you recorded with `pwd` once you have saved your evidence.

## After the ticket

[Compare the snapshots visually](../visual/git-snapshots.md) or [review six decisions](../review/README.md#chapter-19). For a longer session, [stash the draft](../labs/git-stash.md) after scoring 4/4 and then [audit a local commit](../labs/git-commit.md). [Return to the book](../README.md#read-the-book).
