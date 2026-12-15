# Reopen the log without losing the ready event

Inside the [practice shell](../../chapters/21-log-shift.md), inspect the link and change only the writer.

```bash
ls -l /proc/$$/fd/3
exec 3>>app.log
ls -l /proc/$$/fd/3
python3 "$shift_kit/check.py"
```

West changes its target from app.log.1 to app.log. East starts with `lr-` and ends with `l-w` while the target stays app.log. The original east descriptor was open for reading. Appending requires write access. The checker also tests the append flag because a writable descriptor can still overwrite earlier bytes.

At 3/4, [send the event from the chapter](../../chapters/21-log-shift.md#repair-the-writer) once. If you already sent it successfully, rerun only the checker. An extra line or a missing archive event is easiest to fix by starting a fresh round.

This command affects the practice shell. A real service has its own descriptors. Its documented log-reopen procedure determines how it picks up a replacement file.
