# One repair for the publisher

From the practice directory, replace your copy of the publisher, then run the checker again.

```bash
cat > publish.sh <<'BASH'
#!/usr/bin/env bash
set -o pipefail
stage=$(mktemp -- "${3}.XXXXXX") || exit 1
trap 'rm -f -- "$stage"' EXIT
cat -- "$1" "$2" | LC_ALL=C sort -u > "$stage" || exit 1
mv -- "$stage" "$3"
BASH
python3 "$kit/check.py" publish.sh
```

Expect 4/4. Bash's `pipefail` makes a failed reader visible in the pipeline's return code. The `|| exit 1` stops publication on that failure. `mktemp` creates a unique staging file beside the report, so the final `mv` can replace the name on the same filesystem. The exit trap removes any staging file left by a failed run. If the move itself fails, its status becomes the script's status.

Another valid approach is to let `sort -u` read both named files directly, stage its output and publish only if it succeeds. That removes the pipeline. Two readable empty feeds must still produce an empty report with status zero.

[Return to the ticket and collect your evidence](../../chapters/18-report-publish.md#close-the-ticket)
