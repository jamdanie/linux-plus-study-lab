# Three matches, two matches, one match

Paste this block into a [free Ubuntu terminal](https://killercoda.com/playgrounds/scenario/ubuntu). Predict which rows survive each filter.

```bash
(
  cd "$(mktemp -d)" || exit 1
  printf '%s\n' '09:00 R07 up' '09:01 R070 down' '09:02 R70 mentions R07' > events
  grep R07 events
  grep -w R07 events
  awk '$2=="R07"' events
)
```

The first search finds the string anywhere. The second drops R070 but keeps the comment. The final command requires R07 in field two, leaving the 09:00 row. Replay with R07 in the second field of the last line. The final command should now print two rows.

[Try the full mystery](../games/missing-uplink/README.md)
