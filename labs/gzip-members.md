# Can a valid gzip file repeat a record?

A collection job ran twice. Predict whether appending a second complete gzip stream causes the test to fail. Use Bash and GNU gzip in a fresh temporary directory.

```bash
work=$(mktemp -d) && cd "$work"
printf 'R07 port=8\n' | gzip -c > shift.gz
gzip -t shift.gz && zcat shift.gz
printf 'R07 port=8\n' | gzip -c >> shift.gz
gzip -t shift.gz && zcat shift.gz
zcat shift.gz | sort | uniq -c
```

The first read shows one line. The second shows two. Each independent compressed section is a **member**. GNU gzip can decode consecutive members. Both pass the integrity test, while the final count of 2 breaks a one-record-per-rack requirement. Sorting puts matching lines together so `uniq -c` counts them as a group.

Restart the block for a new file. Try replacing the second rack ID with R12. Expect two counts of 1. [Compare with an incomplete stream](../chapters/20-backup-triage.md).
