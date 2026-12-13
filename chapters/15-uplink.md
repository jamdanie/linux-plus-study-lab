# Chapter 15. A cable moved. Can we close the ticket?

Two racks have similar labels. One port number appears on both switches. The only instructions for closing the ticket are inside a directory that looks empty. Start by finding the instructions, then narrow the evidence to the right rack.

| Command | What it does | When it helps |
| --- | --- | --- |
| `ls -a handoff` | Includes names beginning with a dot | The directory looks empty in an ordinary listing |
| `cat handoff/.shift-note` | Prints a small text file | You know the path and want to read the instructions |
| `grep -w R07 events.log` | Searches for a complete word | You want a quick timeline without matching R070 |
| `awk -F, '$1=="R07"' ports.csv` | Compares the first comma-separated field exactly | The same label might appear elsewhere in a record |

A leading dot affects ordinary listings. Permissions determine who can read the file. A word match can still pick up R07 in a comment, so use a field comparison when the position matters. The supplied CSV uses simple values without embedded commas.

[Play the mystery](../games/missing-uplink/README.md) · [Trace the evidence](../visual/uplink-evidence.md) · [Test your filter](../labs/uplink-filter.md) · [Book contents](../README.md)

[Review Chapter 15](../review/README.md#uplink-review) · [Terminal quiz](../review/README.md#terminal-quiz) `--topic chapter_15`
