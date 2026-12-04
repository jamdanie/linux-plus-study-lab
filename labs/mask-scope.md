# Compare three shift notes

Run the block in Bash on Ubuntu. Parentheses start a subshell. All mask changes and files in this exercise stay inside the lab shell and a fresh temporary directory.

```bash
(
  cd "$(mktemp -d)" || exit 1
  umask 022
  printf 'morning\n' > first
  (
    umask 077
    printf 'night\n' > second
    printf 'checked\n' >> first
  )
  printf 'handoff\n' > third
  stat -c '%a %n' first second third
)
```

Predict the three modes before running it. On a directory without a default ACL, expect 644, 600 and 644. Appending a line opened the existing first file. The inner shell created second with a private mode and exited. The outer lab shell still had its original 022 mask when it created third.

Replay in a new directory with 027 in place of 077. Record which file changed mode between the runs. For a handoff, explain why changing one shell’s mask today leaves yesterday’s note untouched.
