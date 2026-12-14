# Two checks before restoring

A report arrives in two pieces. Imagine that the last piece contains only the gzip trailer. Predict which check catches a missing second piece, then follow the branches.

```mermaid
flowchart TD
    A["Candidate export"] --> B{"Does gzip -t pass?"}
    B -->|No| C["Keep the original and request a replacement"]
    B -->|Yes| D{"Does the record match the approved change?"}
    D -->|No| E["Set aside the older record"]
    D -->|Yes| F["Restore a copy and read it back"]
```

| Simulated observation | Decision |
| --- | --- |
| Correct rack and port visible, test fails | Reject the incomplete stream even if the expected text appeared. |
| Test passes, port 7 appears | Keep it as an older record. The ticket requires port 8. |
| Test passes, correct rack and port 8 appear | Restore and compare the output with the request. |

[Run the two-rack exercise](../chapters/20-backup-triage.md)
