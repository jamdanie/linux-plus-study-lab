# Which path reaches the approved report?

```mermaid
flowchart TD
 A[Practice directory] --> B[current]
 A --> C[reports]
 C --> D[approved.txt · port 17]
 C --> E[draft.txt · port 7]
 B -. stored target .-> F[reports/retired.txt · missing]
```

You can redraw one dotted arrow. Which destination should it reach, and what relative path should the link store?

<details><summary>Check the drawing</summary>

Point current to approved.txt using reports/approved.txt. The target starts beside current. A bare approved.txt would look one directory too high.

</details>

For a portfolio sample, pair your corrected drawing with the [game’s score](../games/broken-report/README.md). If you use the paid [Data Center Simulator](https://store.steampowered.com/app/4535710/), trace a visible cable and record its actual labels separately. Explain how you would verify the simulated port against a technician’s written inventory. The game’s R07 records are fictional.
