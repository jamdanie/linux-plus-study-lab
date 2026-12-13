# Chapter 11. Which rack has the most ports marked down?

A shift handoff lists six switch ports across three racks. You need a count for each rack with a down port. Counting every row would include healthy ports and the header. Counting unique rack names would tell you how many racks appear, but would throw away how often each appears.

| Tool or term | What it does | Where it fits in this report |
| --- | --- | --- |
| Pipe | Feeds one command’s standard output into the next command’s standard input | Pass matching rack labels to the sorter |
| Field | One value in a record | In this inventory the third comma-separated field holds the state |
| awk | Selects records and prints fields | Keep records whose state equals down and print the rack |
| sort | Orders lines | Bring repeated rack names together |
| uniq -c | Counts adjacent identical lines | Produce one count per rack after sorting |
| sort -nr | Sorts numerically from largest to smallest | Put the largest count first |

These exercises use a simple comma-delimited file with no quoted commas or multiline values. A spreadsheet export with those features needs a CSV parser. The report describes the recorded state. Before dispatching a technician, check how recently the inventory was collected and whether each port was expected to be in use.

[See each stage](../visual/port-census.md) · [Run the report](../labs/port-census.md) · [Play the shift](../games/port-census.md) · [Table of contents](../README.md)

[Review Chapter 11](../review/README.md#port-census-review) · [Terminal quiz](../review/README.md#terminal-quiz) `--topic chapter_11`
