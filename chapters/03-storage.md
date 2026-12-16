# 3. Investigate a storage ticket

A teammate points at the biggest file in the backups folder. “There’s our problem. The disk’s full.”

Maybe. If that folder holds 4 MiB and you’ve got 20 GiB free, deleting it won’t explain why a 100 MiB backup failed. Before touching anything, get two numbers. How much room is left, and how much of it did the backups use?

A **filesystem** organizes files and tracks space. Its **mount point** is the directory where you can enter it. Several directories can share the same filesystem. Giving a directory to `df` selects the filesystem containing it. Giving that directory to `du` selects the files underneath it to measure.

## Would you delete the backup?

Make one small report and a much larger backup. Guess which output will change if you move the backup into the reports folder.

```bash
lab=$(mktemp -d)
cd "$lab"
mkdir backups reports
dd if=/dev/zero of=backups/sample.bin bs=1M count=4 status=none
printf '%s\n' 'Daily totals' > reports/today.txt
df -h .
du -h --max-depth=1 .
```

The `dd` command writes four 1 MiB blocks to a new practice file. In `df`, read **Avail**, **Use%**, and **Mounted on**. These describe the filesystem shared by the practice directories. In `du`, look for the lines ending in `./backups` and `./reports`. The line ending in a single dot is their parent total. Exact sizes depend on the filesystem, but on a typical Ubuntu filesystem the backups directory uses roughly 4 MiB and the text report uses much less. Transparent compression can change the allocated size.

**Check the scope of your evidence.** Run the following before deciding what to tell your teammate.

```bash
df -h backups reports
du -sh backups reports
```

The two paths refer to the same filesystem and have the same filesystem-wide availability here. Their directory totals can differ. A large file in one directory is evidence about that directory. To decide whether space is running low, use the actual available space and the workload's needs.

## Put your guess to the test

```bash
mv backups/sample.bin reports/
du -sh backups reports
df -h .
mv reports/sample.bin backups/
```

The larger total moves to reports. Both folders share a filesystem, so moving the file between them frees no file data. Other activity on the machine can still shift the available space a little. The last line puts the sample back.

**Try it without the steps.** Which command would you use to answer “How much space does the backups directory use?” Which output would you attach if someone asked whether there was space for another 100 MiB backup?

<details><summary>Check your answer</summary>

Use `du -sh backups` for the directory. Use `df -h backups` and compare **Avail** with the requested space for the capacity question. The large practice file stays in place, so you can repeat both checks.

</details>

**For your portfolio:** Capture your two command outputs in one screenshot or text block. Under it, name the filesystem, report its available space, identify the larger practice directory, and explain whether the evidence supports the ticket. Label it a simulated ticket and use the numbers from your own run.

[Previous: search a log](02-logs.md) · [Review cards](../review/README.md#chapter-3) · [Next: watch a process](04-processes.md) · [Terminal quiz](../review/README.md#terminal-quiz) `--topic chapter_03`

## Rank two directories

From the storage lab directory, run `du -sk backups reports | sort -nr`. Read the first row as the larger directory by allocated KiB. Sorting numeric values works here because both rows use the same unit. If you switch to human-readable sizes, use `du -sh backups reports | sort -hr` so the suffixes are interpreted. Which output would you paste into a ticket about a single growing folder?

## Choose a second check when blocks are available

A writer reports “No space left on device,” but df -h shows free space. Ask which path the writer used. Check that path with `findmnt --target` and compare its block and inode availability. The [three-host game](../games/README.md) asks you to identify the affected host, mount and device from separate reports.

## Investigate a report missing after replacement

The filesystem still has room, but a report vanished immediately after a collector was replaced. A capacity reading alone won't tell you whether the application is looking at its old data. Compare the old and new volume names, then their destinations. Try the [six-point replacement ticket](../games/container-shift.md) before checking the answers.

## A missing file can still occupy storage

[Read an unlinked log through an open descriptor](../labs/log-unlinked.md). This is one possible explanation for a gap between filesystem usage and the files you can see. To connect that explanation to an incident, identify an open deleted file on the affected filesystem and check its size.
