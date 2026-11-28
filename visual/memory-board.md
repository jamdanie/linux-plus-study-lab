# Which server needs a closer look?

These are fictional readings from two 8 GiB lab servers during the same minute. Each column is a separate observation. The available estimate overlaps with cache.

| Server | Free RAM | Available RAM | Swap currently used | User observation |
| --- | ---: | ---: | ---: | --- |
| Cedar | 180 MiB | 4,200 MiB | 120 MiB | Report opens immediately |
| Birch | 220 MiB | 310 MiB | 120 MiB | Report takes longer than usual |

Cover the available column. Which server looks worse on free RAM alone? Uncover it. Which server would you investigate first?

<details><summary>Compare your call</summary>

Cedar has less unused RAM, yet much more headroom. Investigate Birch first because its low available estimate coincides with a reported slowdown. Both have the same swap occupancy. Take interval samples to see whether pages are moving while the slowdown occurs. These snapshots alone cannot establish the cause.

</details>

[Take interval samples](../labs/memory-samples.md)
