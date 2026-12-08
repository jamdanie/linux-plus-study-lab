# Which clue answers which question?

```mermaid
flowchart TD
 A[Hidden shift note] --> B[Required evidence]
 C[Port inventory] --> D[Active port for R07]
 E[Event log] --> F[Report receipt for R07]
 B --> G{All three clues agree?}
 D --> G
 F --> G
 G -->|Yes| H[Submit ticket code]
 G -->|No| I[Check rack and event type]
```

Cover the event log. Can the port inventory tell you when a new report arrived? Now cover the inventory. Can a report timestamp tell you which switch port carried it? The [mystery](../games/missing-uplink/README.md) requires both records.

For a visual extension, sketch the old and new cable positions or use the optional paid [Data Center Simulator](https://store.steampowered.com/app/4535710/). Label the drawing separately from the fictional log so a reader can see where each observation came from.
