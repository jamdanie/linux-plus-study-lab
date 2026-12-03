# Which rack records disagree?

Use Python 3 in a [free Ubuntu playground](https://killercoda.com/playgrounds/scenario/ubuntu). This exercise reads supplied observations. It requires no switch access or administrator privileges. The last field lists individual tagged VLAN IDs separated by vertical bars.

```bash
work=$(mktemp -d)
cd "$work" || exit
cat > endpoints.csv <<'EOF'
host,parent,tagged_vid,switch_port,allowed_tagged_vids
collector,ens3,20,Gi0/1,10|30
backup,ens4,30,Gi0/2,10|20|30
monitor,ens5,2,Gi0/3,12|20
EOF
python3 - <<'PY'
import csv

with open("endpoints.csv", newline="") as records:
    for row in csv.DictReader(records):
        permitted = row["allowed_tagged_vids"].split("|")
        result = "allowed" if row["tagged_vid"] in permitted else "missing"
        print(row["host"], row["switch_port"], row["tagged_vid"], result)
PY
```

Expect collector missing, backup allowed, and monitor missing. The monitor uses VLAN 2. A raw text search might find the digit 2 in 12 or 20. Splitting the list into individual IDs avoids that mistake.

**Replay.** Add 20 to the collector’s list in the temporary CSV and rerun only the Python block. One result should change. A match verifies agreement between these two recorded fields. It still takes a working service check to close the original delivery ticket.

[Original records](../fixtures/vlan-ticket/endpoints.csv)
