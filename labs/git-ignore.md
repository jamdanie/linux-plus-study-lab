# Why does an ignored file still show up?

In a fresh Bash terminal with Git, predict whether adding a rule for all log files will hide both of these simulated logs. This experiment uses an empty temporary repository.

```bash
lab=$(mktemp -d) && cd "$lab"
git init -q
printf 'old\n' > tracked.log
git add -f -- tracked.log
printf 'new\n' > fresh.log
printf '*.log\n' > .gitignore
git status --short --ignored
git check-ignore -v fresh.log
git ls-files -- tracked.log
```

Look for `A  tracked.log` and `!! fresh.log`. The rule matches new logs, while the first log already has an index entry. The untracked .gitignore file may also appear. The verbose check identifies the matching rule. The last command shows which path has an index entry.

Predict what happens to the file on disk if you remove that entry.

```bash
git rm --cached -- tracked.log
git status --short --ignored
cat tracked.log
```

Both logs now have `!!` and the terminal still prints `old`. Run the setup again for a fresh round. [Compare this with unstaging an edit to a committed file](../chapters/19-git-handoff.md).
