# Two requests for the same directory

You know the name rack/note. Follow the branch for the command you typed. Assume you can reach rack from the current directory and own both items, with ordinary Linux mode bits.

```mermaid
flowchart TD
    A{"What do you want?"} -->|List names| B{"Read on rack?"}
    A -->|Open rack/note| C{"Search on rack?"}
    B -->|Yes| D["See note in the list"]
    B -->|No| E["Listing denied"]
    C -->|No| F["Path lookup stops"]
    C -->|Yes| G{"Read on note?"}
    G -->|No| H["File read denied"]
    G -->|Yes| I["Read the cable message"]
```

Cover the last two columns and predict each result. The file stays at 400.

| Directory mode | Owner bits | List names | Read known file |
| --- | --- | --- | --- |
| 400 | r-- | Yes | No |
| 100 | --x | No | Yes |
| 500 | r-x | Yes | Yes |

Try `ls -l rack` at 400. A long listing also asks for details about each entry. You may get question marks beside a perfectly readable name. Compare that with `ls -ld rack`, which asks for the directory’s own details.

[Play the three rounds](../games/locked-note/README.md) · [Linux path resolution manual](https://man7.org/linux/man-pages/man7/path_resolution.7.html)
