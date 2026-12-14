# Chapter 10. Which inventory do we restore?

At 14:05 someone saves a blank rack inventory over the correct one. The 14:10 backup completes successfully. The technician asks for the last copy that still lists the switch ports. Which backup do you open first?

Start with the time of the unwanted change. A recent successful backup can contain the blank inventory. Find the newest known-good recovery point before 14:05, extract it into a separate directory, and read back a port assignment the technician can confirm.

| Term | What it captures | What you need for a restore |
| --- | --- | --- |
| Full backup | All selected data at one point | The full set from the point you want |
| Incremental backup | Changes since the previous backup in its chain | The full baseline and each required incremental in order |
| Differential backup | Changes since the full baseline | The baseline and the differential for the desired point |
| Recovery point objective (RPO) | How much recent work the organization can afford to lose, measured in time | Compare the incident time with the latest usable recovery point |
| Recovery time objective (RTO) | How long the service can be unavailable | Time the recovery through a successful service check |

Work through the [backup timeline](../visual/restore-calendar.md), then [restore an actual inventory](../labs/rack-restore-chain.md). The [recovery desk](../games/recovery-desk.md) asks you to decide whether the ticket can close.

[GNU tar incremental backup manual](https://www.gnu.org/software/tar/manual/html_node/Incremental-Dumps.html) · [Book contents](../README.md)

[Review Chapter 10](../review/README.md#restore-point-review) · [Terminal quiz](../review/README.md#terminal-quiz) `--topic chapter_10`

## Verify the chosen copy

[Work the backup ticket](20-backup-triage.md) to see why a recovery point still needs a read test. For a multi-rack export, [match the exact port in compressed text](../labs/zgrep-records.md).
