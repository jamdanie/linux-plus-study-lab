# Would you release this report?

```mermaid
flowchart TD
 A[Candidate report] --> B{Trusted reference?}
 B -->|No| C[Obtain an approved digest]
 B -->|Yes| D{Full digest matches?}
 D -->|No| E[Keep original and compare copies]
 D -->|Yes| F{Correct rack and date?}
 F -->|No| G[Request intended version]
 F -->|Yes| H[Stage and verify the copy]
```

**Browser round.** A file passes against Monday’s approved digest. Tuesday’s shift needs a report reflecting a cable move made Tuesday morning. Should you release Monday’s file?

<details><summary>Check the decision</summary>

Request the Tuesday record. Monday’s digest can establish a match to Monday’s bytes. The requested change occurred afterward.

</details>

[Play the three-copy terminal challenge](../games/checksum-shift/README.md)
