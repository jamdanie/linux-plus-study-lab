# Why did the port search return two records?

Use Bash and GNU gzip in a free Ubuntu terminal. The first record is the approved change. Predict what a substring search will do with port 80.

```bash
work=$(mktemp -d) && cd "$work"
printf '%s\n' 'R07 port=8' 'R07 port=80' 'R12 port=8' | gzip -c > racks.gz
zgrep -n 'R07 port=8' racks.gz
zgrep -nFx 'R07 port=8' racks.gz
```

The first search returns lines 1 and 2 for the same rack. The second returns only line 1. The line number comes from `-n`. Fixed-string mode (`-F`) treats pattern characters literally. Whole-line mode (`-x`) requires an exact line. Here the second flag removes the false match.

Change the requested rack to R12 and repeat the exact search. Expect line 3. To reset, repeat the first block in a new folder. [Apply the search to a damaged export](../chapters/20-backup-triage.md).
