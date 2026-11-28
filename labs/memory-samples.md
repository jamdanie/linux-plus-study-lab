# Is the system swapping right now?

Run these read-only commands in a Linux VM with procps installed.

```bash
free -h
vmstat 1 5
```

Read the available column of the Mem row in the first command. In the second command, find si (swap in) and so (swap out). The first data row generally summarizes activity since boot. Read the following four rows as one-second samples.

If si and so stay zero, record that you saw no swap traffic in those intervals. Swap usage can still be nonzero. If you see repeated activity while a report is slow, capture both the sample times and the application's response time before assigning a cause. VM and container views can differ, so record where you ran the commands.

**Replay without a VM.** Suppose the four interval rows show so values of 0, 0, 256 and 0. Which claim can you make? You observed swap-out in one interval. You need more evidence to decide whether it explains a user's slowdown.

[vmstat manual](https://man7.org/linux/man-pages/man8/vmstat.8.html)
