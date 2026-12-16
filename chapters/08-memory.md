# Chapter 8. The server is slow. Is it out of RAM?

A technician sees 180 MiB free on an 8 GiB machine and asks for more RAM. You’ve got time to check one more number before they place the order. Which one?

Look for **available** memory. Linux uses spare memory to cache files and can reclaim some of it when an application needs room. The free column alone can make a healthy machine look short on memory.

| Term | What it tells you | When to use it |
| --- | --- | --- |
| MemTotal | Usable physical memory visible to the kernel | Compare two boots of the same lab machine after a hardware change. Firmware and kernel reservations can make this lower than the installed capacity. |
| MemFree | RAM currently unused | Read alongside MemAvailable when a dashboard shows little free space. |
| MemAvailable | An estimate of memory available for starting applications without swapping | Judge how much room a workload has. This already accounts for reclaimable memory, so adding the cache again overcounts it. |
| Swap | Disk-backed or compressed space Linux can use for memory pages | Check activity over time when investigating latency. Previously swapped pages can stay in swap after pressure subsides. |
| RSS | Resident set size, the physical memory currently resident for one process, including shared pages | Compare one process over time. Summing every process can count shared pages more than once. |

Start with the [two-server puzzle](../visual/memory-board.md), then [measure a process you launch yourself](../labs/memory-pulse.md). Finish by deciding what you could actually tell a technician in the [memory desk tickets](../games/memory-desk.md).

[free manual](https://man7.org/linux/man-pages/man1/free.1.html) · [Table of contents](../README.md)

[Review Chapter 8](../review/README.md#memory-review) · [Terminal quiz](../review/README.md#terminal-quiz) `--topic chapter_08`
