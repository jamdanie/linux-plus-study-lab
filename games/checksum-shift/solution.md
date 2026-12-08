# Close the checksum ticket

Candidate A lists port 71. Candidate C lists port 17 but lacks the final newline. B matches the full reference digest. After [setup](README.md), run:

```bash
cp "$lab/inbox/b.txt" "$lab/restored/report.txt"
(cd "$lab/restored" && sha256sum -c ../trusted.sha256)
bash check.sh "$lab"
```

Expect report.txt to pass verification and a score of 3/3. For a second round, stage C first in a fresh lab. The checker should award the preservation and staging points while withholding the digest point.

In a real handoff, identify who supplied the reference digest and how you verified its source. Anyone able to replace both the file and its reference can make a changed file pass a simple checksum test.
