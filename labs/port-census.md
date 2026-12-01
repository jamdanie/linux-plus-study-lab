# Count down ports by rack

In Bash on Ubuntu, create a practice file. Each row after the header describes one port.

```bash
work=$(mktemp -d)
cd "$work" || exit
cat > ports.csv <<'EOF'
rack,port,state
R07,7,up
R08,2,down
R07,12,down
R09,1,up
R08,5,down
R07,9,up
EOF
awk -F, 'NR > 1 && $3 == "down" {print $1}' ports.csv
```

Expect R08, R07, R08 in that order. Before adding more commands, predict what uniq would do with two R08 labels separated by R07.

```bash
awk -F, 'NR > 1 && $3 == "down" {print $1}' ports.csv |
  sort | uniq -c | sort -nr | tee counts.txt
```

Expect 2 R08 and 1 R07. The sum of the counts equals the three matching rows. R09 is absent because its only observed port is up. The tee command prints the result and writes it to counts.txt.

**Replay.** Run `printf '%s\n' 'R07,14,down' >> ports.csv`, then run the pipeline again. Both counts should now be two. Either order conveys the same tie. For a clean replay, run the setup block in a new temporary directory.

[Original fixture](../fixtures/port-census/ports.csv) · [Visual answer key](../visual/port-census.md)
