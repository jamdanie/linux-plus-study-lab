# Does opening the same file twice share a reading position?

Use Bash on Linux. A **file offset** is the position where the next read starts. Predict whether the second reader sees the first or second record.

```bash
(
    work=$(mktemp -d) && cd "$work" || exit 1
    printf 'start\nready\nlate\n' > events
    exec 3<events
    exec 4<&3
    exec 5<events
    read -r first <&3
    read -r second <&4
    read -r third <&5
    printf '3=%s 4=%s 5=%s\n' "$first" "$second" "$third"
)
```

Expect `3=start 4=ready 5=start`. Descriptor 4 duplicates 3, so both refer to a single open file description and share a position. Descriptor 5 opens the path independently and starts at the beginning.

Replay with `exec 4<events` instead. All three reads now return start. Use this distinction when two readers of one file report different events. [Return to the collector ticket](../chapters/21-log-shift.md).
