# A direct append can hide a broken writer

Use Bash in a fresh Ubuntu terminal. This block runs in parentheses so the extra descriptor closes when the experiment finishes. Predict where the two messages will land.

```bash
(
    work=$(mktemp -d) && cd "$work" || exit 1
    exec 3>>app.log
    mv app.log app.log.1
    printf 'operator test\n' >> app.log
    printf 'collector event\n' >&3
    tail -n 2 app.log app.log.1
)
```

The operator’s test appears in app.log. The collector event appears in app.log.1. Each use of the filename opens the path again. The collector reuses an existing descriptor.

Replay with `exec 3>>app.log` inserted immediately before the collector event. Expect both messages in app.log and an empty archive. [Use this distinction to close a scored ticket](../chapters/21-log-shift.md).
