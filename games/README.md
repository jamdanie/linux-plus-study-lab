# Linux practice games

**Got ten minutes?** [Find out why the rack note won’t open](locked-note/README.md). Three rounds, four points each. If you can read the message but score 3/4, check what else you just gave yourself permission to do. Use a regular Linux account.

**First time playing?** [Start with First Shift](first-shift/README.md). One terminal, two folders and a hidden note. The day round walks you through a misleading alert. The night round lets you try again with a different problem.

[Pick a command](../choose.md) · [Study the examples](../commands.md) · [Play six questions in your browser](../review/README.md#first-shift)

## Play a storage shift

A host reports “No space left on device,” but its disk still has room. Earn one point for each finding: the host, the mount point, and the device. Each prompt allows two tries. Open two terminals in the same Linux environment. The game uses Python 3 and creates small text reports in a temporary directory.

From the repository root in terminal one:

```bash
python3 games/storage-shift.py
```

If you haven't cloned the repo, open [the game file](storage-shift.py), use GitHub's download raw file button, and run `python3 storage-shift.py` from the download directory. In terminal two, run the two inspection commands printed by the game. Each file is a simulated host report. Compare the available inodes and block usage before answering.

To replay a fixed case, add `--seed 7` to the launch command. Leave it off for a fresh draw. The score appears after the third question. Quitting closes the temporary workspace. On a phone or with only one terminal, use the [paper version](../review/inode-ticket.md).

[What an inode measures](../labs/inode-budget.md) · [Table of contents](../README.md)

## Switch to the service desk

For a second game with no download, take the [three-ticket service shift](service-desk.md). Storage Shift tests whether you can identify a constrained resource. Service Desk Shift tests which observation can justify closing a ticket. For a mixed round, diagnose a storage shortage first, then decide how to verify that the reporting service has recovered.

## Play a container replacement shift

[Container Shift](container-shift.md) gives you two running replacement candidates and a missing report. Score yourself on the mount evidence and recovery check. Choose this round when you want to practice reading configuration captures in a browser without downloading an image.

## Take a DNS shift

[Play four resolver tickets](dns-shift.md) in one terminal with Python 3, or open each evidence file directly on GitHub. Each round asks you to classify a different outcome. Replay with a fixed seed if you want a classmate to see the same questions in the same order.

## Work the dispatch desk

[Play three scheduling tickets](dispatch.md). Earn points for predicting a run time, choosing a catch-up tool, and tracing a stale report back to its input.

## Which drive failed?

[Play Drive desk](drive-desk.md) when you want to decide whether a storage ticket can close. Three rounds cover a degraded mirror, two failures in a four-bay layout, and a report overwrite.

## Take the memory desk

[Play three memory tickets](memory-desk.md). Choose when to investigate low free RAM, swap activity, or a growing process. Score the observations you used to make each decision.

## Play the package desk

[Count the missing packages](../visual/package-map.md) before taking [three inventory and installation tickets](package-desk.md). Both activities work directly on GitHub.

## Work the recovery desk

[Choose a restore point and verify a cable record](recovery-desk.md). For a timed follow-up, [score the recovery against two service targets](../labs/restore-clock.md).

## Count ports by rack

[Play the census shift](port-census.md). Trace a duplicate count, identify a misleading note and decide what the ticket can say about physical cabling.

## Take the route desk

[Play three first-hop tickets](route-choice.md). Decide between a connected route, a more specific gateway and a default, then identify what a local route lookup proves.

## Work the VLAN shift

[Trace a tagged frame](../visual/vlan-frame.md), then [play three VLAN tickets](vlan-ticket.md). Score the decision and the field that supports it.

## Play the permissions shift

[Predict two modes visually](../visual/mask-board.md), then [work three access tickets](mask-shift.md). Check each decision against the actual request, mask or parent directory.

## Find the missing uplink

[Investigate a moved cable](missing-uplink/README.md) in your browser or run the Bash checker for a score. [Choose another free game](free-terminal-games.md) by setup and learning goal.

## Repair the report after the cable move

[The broken report](broken-report/README.md) picks up after the R07 mystery. Change a link and a file mode in a temporary directory. The Bash checker grades four conditions.

## Verify the repaired report

[Play Checksum shift](checksum-shift/README.md). Choose among three reports, preserve the originals and verify the staged copy for three points.

## Rescue the morning inventory

[Open the publisher ticket](../chapters/18-report-publish.md). Earn four points by repairing a real Bash script. A fix that reports an error but still overwrites the last complete list earns partial credit.

## Practice after a game

Run the [terminal quiz](../review/README.md#terminal-quiz) from the repo root. Pair Storage Shift with `--topic storage_shift`, Service Desk with `--topic service_desk`, Container Shift with `--topic container_shift` and DNS Shift with `--topic dns_shift`. Each includes four decisions. Retry a miss, then return to the ticket and identify the line that supports your answer.

## Prepare a Git handoff

[Start the west ticket](../chapters/19-git-handoff.md). Score four points for the proposed port, staged paths, local edits and baseline history. Then switch to east and repeat with a different approved port. [Read the snapshots without a terminal](../visual/git-snapshots.md).

## Recover a rack export

[Play backup triage](../chapters/20-backup-triage.md). Earn one point each for keeping the original files, choosing an intact stream, selecting the approved version and restoring the right bytes. Replay R12 after R07. [Practice the decision in a browser](../visual/backup-decision.md).

## Follow the log writer

[Start Log Shift](../chapters/21-log-shift.md). West keeps writing to a renamed file. East reopens the correct path with the wrong access mode. Earn four points per round by preserving both earlier records, restoring append access and delivering one verification event. [Trace the paths visually](../visual/log-writer.md).
