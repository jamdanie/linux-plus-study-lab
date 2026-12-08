# Checksum shift

Three copies of a rack report arrive. Two look identical in the terminal. Recover the approved version, preserve the originals and score three points. The exercise treats the reference manifest as trusted.

From the root of an extracted repository copy, run these commands in Linux Bash with GNU Coreutils. Keep this terminal open.

```bash
cd games/checksum-shift
lab=$(bash start.sh)
cat "$lab/trusted.sha256"
sha256sum "$lab"/inbox/*.txt
bash check.sh "$lab"
```

You start with one point for preserving the inbox. Compare the full reference digest with the candidates. Copy the matching candidate into the existing restored directory under the name report.txt. Leave both manifests untouched. Run `bash check.sh "$lab"` after each attempt. Replay with a fresh directory by repeating the setup from the lab assignment onward.

[Hints](hints.md) · [Solution](solution.md) · [Browser puzzle](../../visual/digest-board.md) · [Chapter 17](../../chapters/17-checksum.md)
