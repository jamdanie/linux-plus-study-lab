# Read three versions of one rack record

The west ticket has two files. Cover the middle column and predict what the reviewer would see based on the working files alone. Then reveal the index.

| Path | HEAD | Index | Working tree |
| --- | --- | --- | --- |
| rack.txt | port 7 | port 12 | port 8 |
| notes.txt | pending | waiting for cable label | waiting for cable label |

```mermaid
flowchart TD
    H["HEAD · port 7"] --> C["git diff --cached"]
    I["Index · port 12"] --> C
    I --> D["git diff"]
    W["Working tree · port 8"] --> D
    C --> P["Proposed change · 7 to 12"]
    D --> U["Unstaged correction · 12 to 8"]
```

Move only the rack's working value into the index. Which comparison is empty for that path? Would the note still appear in the proposed commit?

<details><summary>Check the prediction</summary>

The rack's index and working value both say 8, so the ordinary rack diff is empty. The cached diff still includes the note because its index entry differs from HEAD. Run `git diff --cached --name-only` to check every staged filename.

</details>

[Try the ticket in Git](../chapters/19-git-handoff.md)
