# XK0-006 objective tracker

The domain weights below come from the [CompTIA Linux+ V8 exam objectives, version 5.0](https://lecbyo.files.cmp.optimizely.com/download/90b9ac985c0e11f0b004a2a93c999a21). Use the PDF for the full list of commands and concepts. The links below identify the part of each objective you can practice here.

| Exam domain | Weight | Practice available |
| --- | ---: | --- |
| 1. System management | 23% | 1.3: [filesystem and directory space](chapters/03-storage.md). 1.4: [interface and route inspection](chapters/05-interfaces.md). 1.5: [shell output, pipes, and text filtering](chapters/02-logs.md), [error redirection](labs/streams.md). 1.6: [restore an archive](labs/archive.md). |
| 2. Services and user management | 20% | 2.1: [paths and directories](chapters/01-terminal.md) and [finding files](chapters/02-logs.md). 2.1: [hard and symbolic links](labs/links.md). 2.2: [inspect account and group identity](labs/identity.md). 2.3: [process IDs, jobs, and exit status](chapters/04-processes.md). |
| 3. Security | 18% | 3.3: [file mode changes](labs/permissions.md), [repair a directory and file using symbolic or octal modes](games/locked-note/README.md) and [check your choices](review/README.md#locked-note). 3.5: [SHA-256 integrity checks](labs/checksum.md). |
| 4. Automation, orchestration, and scripting | 17% | 4.2: [script conditions and exit status](labs/script.md). 4.4: [staging and comparing changes](labs/git.md). |
| 5. Troubleshooting | 22% | 5.2: [initial storage diagnosis](chapters/03-storage.md). 5.3: [link state versus routing](chapters/05-interfaces.md). |

These are introductory exercises within broader objectives. For example, using `df` and `du` covers two tools in 1.3. Partitioning, mounts, RAID, and logical volumes still need separate practice. When reviewing a skill, try the chapter challenge in a fresh terminal and explain which output supports your answer.

### Visual practice by objective

Use the [same-subnet packet walk](visual/packet-walk.md) to practice reading neighbor evidence for 1.4, the [branch graph](visual/branch-map.md) to trace a commit for 4.4, and the [rack ticket](visual/rack-ticket.md) to distinguish link recovery from application recovery for 5.3. Review those skills in the [visual lab checkpoint](review/README.md#visual-lab-checkpoint).

[Back to the book](README.md)

## Night-shift practice by objective

| Objective | What you can demonstrate |
| --- | --- |
| 1.5 · Shell operations | [Group and count repeating labels](visual/pipeline-puzzle.md). |
| 2.4 · Software management | [Look up a package's installation status and file ownership](labs/trace-dpkg-query.md). |
| 4.3 · Python basics | [Filter a list of rack asset records](labs/python-inventory.md). |
| 5.1 · Monitoring | [Calculate an interval rate from cumulative counters](labs/counter-delta.md). |

Use the [night-shift ticket](review/night-shift.md) to practice deciding which conclusion the measurements support.

## Storage shift practice

| XK0-006 objective | Task | Evidence |
| --- | --- | --- |
| 1.3 · Storage | [Identify the destination filesystem](labs/mount-destination.md) | Match the path to TARGET and SOURCE. |
| 5.2 · Storage troubleshooting | [Diagnose a file-creation failure](review/inode-ticket.md) | Compare block and inode readings on the affected mount. |

[Replay the ticket with a new dataset](games/README.md).

## Practice systemd unit management

For objective **2.5**, [build and remove an enablement link](labs/offline-enable.md) and [inspect a unit's recent journal](labs/unit-journal.md). Check your judgment in the [service desk shift](games/service-desk.md). A complete answer distinguishes activation at boot, current state, and evidence that the application produced the expected result.

## Practice container storage under objective 2.6

Follow the [image, writable layer, and volume diagram](visual/container-layers.md). [Inspect the replacement candidates](labs/container-inspect.md), then [reattach a disposable volume](labs/container-volume.md). Success means you can predict which file survives and show which mapping gives the replacement access. This covers part of the container objective; image builds and container networking remain separate topics.

## DNS practice by exam objective

| XK0-006 objective | What to demonstrate |
| --- | --- |
| 1.4 · Linux network services and configuration | Explain which resolver answered, the record type requested, and whether the system name-service lookup could use a local source. [Command lab](labs/dns-captures.md) |
| 5.3 · Network troubleshooting | Distinguish NXDOMAIN, a missing requested type, and a timeout, then pick a check consistent with the evidence. [DNS Shift](games/dns-shift.md) |

Use the [cache clock](labs/dns-cache-clock.md) when two resolvers report different addresses after a change.

## Scheduling and timers

| Objective | Show what you can do |
| --- | --- |
| 2.3 · Processes and jobs | Read the fields in a user crontab and choose between recurring, one-time and catch-up jobs. [Chapter 6](chapters/06-scheduling.md) |
| 2.5 · systemd | Identify the unit activated by a timer and inspect its execution result. [Timer inspection](labs/timer-inspection.md) |

## Disk arrays and mount points

For XK0-006 objective 1.3, [identify disks, partitions and mounted filesystems](labs/disk-tree.md), then [compare RAID levels](chapters/07-disk-arrays.md). Check your reasoning about redundancy with the [four-bay failure puzzle](visual/four-bays.md). These exercises cover inspection and layout choices. Creating and configuring an array needs separate practice.

## Memory troubleshooting

For XK0-006 objective 5.2, practice investigating a suspected memory leak. [Measure a controlled allocation](labs/memory-pulse.md), then [decide which observations justify investigating a leak](games/memory-desk.md). A growing process is a starting clue. Repeated measurements under comparable conditions help narrow the cause.

## Software management

For XK0-006 objective 2.4, [identify a package owner](labs/trace-dpkg-query.md), [inspect candidate and installed versions](labs/package-preview.md), and [trace dependency relationships](visual/package-map.md). These exercises use the Debian and Ubuntu toolchain.

## Validate a recovery point

For XK0-006 objective 1.6, [restore a full and incremental archive into an empty directory](labs/rack-restore-chain.md) and verify the resulting inventory. The [backup timeline](visual/restore-calendar.md) adds practice choosing which sets to stage.

## Shell pipelines

For XK0-006 objective 1.5, [filter structured text and pass results between commands](labs/port-census.md). Explain what each stage contributes, then [diagnose a whole-line match that selected an up port](labs/port-field-check.md).

## Select a route

For XK0-006 network troubleshooting objective 5.3, [interpret a routing table](visual/route-choice.md) and [inspect the kernel decision for one destination](labs/route-lookup.md). Explain what further evidence would confirm delivery.

## Troubleshoot a VLAN mismatch

For XK0-006 objective 5.3, [read Linux VLAN detail](labs/vlan-inspection.md) and [compare configured IDs with trunk observations](labs/vlan-audit.md). Explain why a working physical link can coexist with a VLAN configuration fault.

## File creation and access

Extend XK0-006 objective 3.3 permissions practice by [reading file modes after creation](labs/mask-scope.md) and [testing which requested bits survive a mask](labs/mask-request.md).

## Find a hidden instruction and isolate the right event

For 2.1, [locate the hidden shift note](games/missing-uplink/README.md). For 1.5, [compare substring, word and field searches](labs/uplink-filter.md) and explain why their results differ.

## Repair an inventory link

For 2.1, [compare a copy and a symbolic link](labs/report-copy.md). For 3.3, [restore the approved report’s file mode](games/broken-report/README.md) and explain why parent directory access still matters.

## Integrity practice

For XK0-006 objective 3.5, [identify a changed byte](labs/invisible-byte.md) and [verify a recovered report](games/checksum-shift/README.md). Explain how you obtained the expected digest.

## Shell scripting and return codes

For XK0-006 objective 4.2, [repair an inventory publisher](chapters/18-report-publish.md). Use arguments, a conditional publication step and return codes. Demonstrate that a caller can detect a missing feed and that the previous complete report survives.

## Check one objective at a time

From the repository root, run `python3 review/quiz.py --topic objective_5_3` for network troubleshooting. Use `--list` to find other tagged questions. Some cards carry only a chapter or activity tag. For shell scripting under 4.2, use `--topic chapter_18` and [test the publisher](chapters/18-report-publish.md). A quiz score describes the selected cards. Use the official objectives above to track skills still needing practice.

## Version control with Git

For XK0-006 objective 4.4, [stage one approved change](chapters/19-git-handoff.md), [test an ignore rule](labs/git-ignore.md), [stash a draft](labs/git-stash.md) and [audit a local commit](labs/git-commit.md). These local tasks cover part of the objective. Remote synchronization and rebasing need separate practice. [Review six decisions](review/README.md#chapter-19).

## Compressed backup recovery

For XK0-006 objective 1.6, [test and read gzip streams](chapters/20-backup-triage.md), [search with zgrep](labs/zgrep-records.md) and [inspect duplicate records](labs/gzip-members.md). Explain why a readable export can fail the business requirement. [Review the six decisions](review/README.md#chapter-20).

## Logging and rotation

For XK0-006 objective 3.1, [inspect a service journal](labs/unit-journal.md) and [diagnose a writer after rotation](chapters/21-log-shift.md). The ticket models rename-and-create rotation in a temporary directory. Configuring a system logrotate policy is a separate skill. [Review the logging decisions](review/README.md#chapter-21).

## First Shift for beginners

[Build an incident report](games/first-shift/README.md) to practice parts of 2.1 (paths and file searches) and 1.5 (shell utilities and redirection). Keep the two matching lines from day shift and explain why the third match was misleading. [Review the decisions](review/README.md#first-shift).
