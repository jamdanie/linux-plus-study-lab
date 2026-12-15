# Two ways a line reaches a log

During rename-and-create rotation, a program can keep its original file open. Trace the two writes after the rename. Cover the last row of each path and predict which line reaches the archive.

```mermaid
flowchart TD
    R["Rename app.log and create a replacement"] --> A["Print through existing descriptor 3"]
    R --> B["Open app.log by name"]
    A --> C["Original inode"]
    B --> D["Replacement inode"]
    C --> E["app.log.1 receives late"]
    D --> F["app.log receives ready"]
    G["Reopen descriptor 3 for append"] --> D
```

In the [west ticket](../chapters/21-log-shift.md), find the device and inode pair shared by descriptor 3 and the archive. After reopening, move your finger from the original inode to the replacement. Which two rows of the stat output now agree?

On east the two rows agree from the start. The link’s access mode explains why that observation alone is insufficient.
