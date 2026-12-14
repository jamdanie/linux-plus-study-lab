# Recover a verified rack record

Work in the [ticket directory](../../chapters/20-backup-triage.md). Check both conditions before selecting an export. The first test reads the entire compressed stream. The second searches for a fixed string that spans the whole line.

```bash
for file in a.gz b.gz c.gz; do
    if gzip -t "$file" && zgrep -Fx "$rack port=8" "$file"; then
        cp -- "$file" selected.gz
        gzip -dc selected.gz > restored.txt
        break
    fi
done
python3 "$kit/check.py" "$rack"
```

On R07, a.gz ends early and b.gz contains port 7. Select c.gz. On R12, a.gz contains port 7 and b.gz is current. The loop stops before c.gz, which is damaged. Both rounds should score 4/4. The diagnostic for a damaged candidate is expected.

The ticket supplies one line per export. On a multi-line file, a match proves that one line exists. Compare the full recovered contents with an approved reference if the entire file matters.

[Capture the handoff](../../chapters/20-backup-triage.md#close-and-replay)
