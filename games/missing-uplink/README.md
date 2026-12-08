# The missing uplink

You have the R07 ticket. Someone moved a cable and the old port is retired. Find the active port, the time the collector received a report, and the closing code. A second rack has a similar name.

**Play in a terminal.** From the root of a downloaded copy of this repo, run the following in Bash. If you downloaded a ZIP, extract it first. Run the commands one at a time.

```bash
cd games/missing-uplink
ls -a handoff
cat handoff/.shift-note
grep -w R07 events.log
cat ports.csv
bash check.sh
```

The checker asks three questions and gives a hint for each miss. Try again with `bash check.sh`. For a harder round, start with only the ticket description and find the evidence yourself.

**Play on GitHub.** Open the [handoff directory](handoff/), [port list](ports.csv) and [events](events.log). Write down your answers, then [check the solution](solution.md). Award one point per match.

[Learn the commands](../../chapters/15-uplink.md) · [More free games](../free-terminal-games.md)
