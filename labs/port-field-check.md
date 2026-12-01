# Why did a healthy port appear in the report?

A new notes column mentions “down” even when the port state is up. Run both searches against the same two practice records.

```bash
work=$(mktemp -d)
cd "$work" || exit
printf '%s\n' 'R07,7,up,was down yesterday' 'R08,2,down,investigate' > notes.csv
grep -F down notes.csv
awk -F, '$3 == "down"' notes.csv
```

The first search returns both records because it looks for text anywhere on the line. The second returns only R08 because it compares the state field. Keep both outputs for a handoff explaining how a free-text note inflated the first count.

**Try it.** Add a note containing “downstream” to another up record. Predict which search will include it. The difference comes from where the tools look and what constitutes a match.
