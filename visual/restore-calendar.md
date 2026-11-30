# Pick the sets for Wednesday

These are two independent backup plans for the same rack. Each night’s backup completes at 18:00. The request is for Wednesday at 18:00.

| Night | Change that day | Plan A | Plan B |
| --- | --- | --- | --- |
| Sunday | Rack inventoried | Full F | Full F |
| Monday | Switch moved to bay 4 | Incremental I1 | Differential D1 |
| Tuesday | Server moved to bay 7 | Incremental I2 | Differential D2 |
| Wednesday | Uplink moved to port 12 | Incremental I3 | Differential D3 |

Write the restore order for each plan before opening the answer. Then cross out Tuesday’s backup in each column. Which plan can still deliver Wednesday’s complete inventory?

<details><summary>Check the calendar</summary>

Plan A needs F, I1, I2 and I3. Losing I2 leaves a gap in the chain. Plan B needs F and D3. D3 includes changes since Sunday, including Tuesday’s server move. Losing D2 leaves Wednesday recoverable if F and D3 are readable.

</details>

[Try a real two-set restore](../labs/rack-restore-chain.md)
