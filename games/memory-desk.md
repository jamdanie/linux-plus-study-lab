# Memory desk

Give yourself one point for each decision and another for the evidence. Play all three tickets from GitHub.

1. A dashboard shows 150 MiB free, 3 GiB available, and normal application latency. Would you order RAM based on this alert?
2. Swap usage is 400 MiB. Four one-second samples show zero swap in and zero swap out. Can you report that the machine is actively swapping during the samples?
3. A worker's RSS increases during a job. After each of five identical jobs its idle RSS returns near the original value. Does this demonstrate a leak?

<details><summary>Check the shift</summary>

1. Keep observing. The available estimate and application response give you headroom and user-impact evidence that the free figure alone misses.
2. Report occupied swap and zero observed transfer in those four intervals. Check again during the reported slowdown.
3. The observed pattern fits temporary allocations. For a leak investigation, look for sustained growth across comparable runs, then use application-level measurements to explain it.

</details>

[Reproduce a temporary allocation](../labs/memory-pulse.md)
