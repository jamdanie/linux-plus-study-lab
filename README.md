# Linux+ study lab

Imagine you’ve just taken over a shift. Someone left you a note, the backup failed, and you’re staring at a blinking cursor. What do you type first?

**Start here if you’ve never used Linux.** [Open a terminal](setup.md), then [find the missing note](chapters/01-terminal.md). When you’re ready, [play First Shift](games/first-shift/README.md). You’ll track down the right log and decide which lines your teammate needs.

Keep these open while you practice.

- [I know what I want to do. Which command should I use?](choose.md)
- [Show me the commands with examples I can type.](commands.md)
- [I remember a word from the exam. Find the chapter.](topic-directory.md)

| Time | Pick a starting point |
| --- | --- |
| 5 minutes | [Try five mixed questions and retry your misses](review/README.md#terminal-quiz) or [choose browser cards](review/README.md). |
| 15 minutes | [Diagnose a broken link](games/broken-report/README.md) or [trace a cable](visual/rack-ticket.md). |
| 30 minutes | [Repair an inventory job](chapters/18-report-publish.md) and save the before-and-after output for your portfolio. |

## Table of contents

**Why can I see the file but still get “Permission denied”?** [Take the cable ticket](games/locked-note/README.md). In one round you can list a folder but can’t open the note. In the next you can open the note but can’t list the folder. Try both before looking at the [diagram](visual/locked-note.md).

[Games](games/README.md) · [Beginner chapters](#read-the-book) · [Exam objective tracker](objectives.md) · [Chapter flashcards](review/README.md) · [Restore challenge](review/restore-ticket.md)

| XK0-006 domain | Jump directly to a topic |
| --- | --- |
| 1. System management | [Filesystem space](chapters/03-storage.md) · [Interfaces and routes](chapters/05-interfaces.md) · [Search log text](chapters/02-logs.md) · [Separate output and errors](labs/streams.md) · [Restore a backup](labs/archive.md) · [Check a damaged export](chapters/20-backup-triage.md) |
| 2. Services and user management | [Paths and directories](chapters/01-terminal.md) · [Hard and symbolic links](labs/links.md) · [Owner and group](labs/identity.md) · [Processes and jobs](chapters/04-processes.md) · [Container storage](visual/container-layers.md) |
| 3. Security | [File permissions](labs/permissions.md) · [Verify a checksum](labs/checksum.md) · [Troubleshoot log rotation](chapters/21-log-shift.md) |
| 4. Automation, orchestration, and scripting | [Bash conditions and exit status](labs/script.md) · [Pipeline reports success with a missing input](chapters/18-report-publish.md) · [Git staging and diffs](labs/git.md) · [Scored Git handoff](chapters/19-git-handoff.md) |
| 5. Troubleshooting | [Investigate a storage ticket](chapters/03-storage.md) · [Trace a cable to an interface](chapters/05-interfaces.md) |

## Play DNS Shift

[Play four resolver tickets](games/dns-shift.md) · [Trace a DNS response](visual/dns-response.md) · [Review four flashcards](review/README.md#dns-shift-checkpoint)

The cable is connected, but a collector name fails. Read the response before deciding what to fix. [Compare the evidence in Bash](labs/dns-captures.md), then [predict when a cached answer expires](labs/dns-cache-clock.md).

## Play Container Shift

[Start the six-point ticket](games/container-shift.md) · [Trace the storage layers](visual/container-layers.md) · [Review four cards](review/README.md#container-shift-checkpoint)

A replacement collector is running, but yesterday's handoff is missing. [Compare its mount evidence offline](labs/container-inspect.md) or [run two disposable containers](labs/container-volume.md) and watch which file survives.

## Play a service desk shift

[Start three scored tickets](games/service-desk.md) · [Follow the service diagram](visual/service-state.md) · [Review four cards](review/README.md#service-desk-checkpoint)

A server is powered on, but the user still needs a fresh report. Diagnose a boot configuration issue, a failed collector, and a running service with stale output. Then [inspect a boot link](labs/offline-enable.md) or [read the journal](labs/unit-journal.md).

## Play a storage shift

[Play the terminal game](games/README.md) · [Use the paper ticket](review/inode-ticket.md) · [Review four flashcards](review/README.md#storage-shift-checkpoint)

A host has room on disk but cannot create a file. Read three simulated host reports and earn points for identifying the affected host, mount, and device. If you're new to storage, start with the [rack-to-mount diagram](visual/storage-map.md), then try the [inode lab](labs/inode-budget.md) and [mount lookup](labs/mount-destination.md).

## Visual labs

[Trace a rack cable](visual/rack-ticket.md) · [Step through a packet exchange](visual/packet-walk.md) · [Move a Git branch](visual/branch-map.md) · [Test yourself](review/README.md#visual-lab-checkpoint)

Start with the rack diagram if you're on a phone or don't have lab software installed. The packet exercise adds a simulator, and the Git exercise pairs a browser game with a real terminal.

## Night-shift exercises

| Pick a task | Practice | Check your understanding |
| --- | --- | --- |
| Investigate a slow rack | [Shared uplink diagram](visual/rack-capacity.md) · [Read counter changes](labs/counter-delta.md) | [Close the night-shift ticket](review/night-shift.md) |
| Count recurring alerts | [Pipeline puzzle](visual/pipeline-puzzle.md) | [Review cards](review/README.md#night-shift-checkpoint) |
| Identify what's installed | [Ubuntu package lookup](labs/trace-dpkg-query.md) · [Python inventory](labs/python-inventory.md) | Explain the difference between a software package and an asset record. |

## Read the book

| Chapter | What you'll do at the keyboard |
| --- | --- |
| [1. Find your way around the terminal](chapters/01-terminal.md) | Create a handoff note, reproduce a path error, and read the note from a different directory. |
| [2. Find the error inside a log](chapters/02-logs.md) | Locate a log, extract the lines a teammate needs, and verify the report. |
| [3. Investigate a storage ticket](chapters/03-storage.md) | Read a filesystem report, compare two directories, and decide what the evidence supports. |
| [4. Watch a process start and finish](chapters/04-processes.md) | Start a timer and follow its PID until it exits. |
| [5. Follow a cable to a Linux interface](chapters/05-interfaces.md) | Read interface and route output, then compare it with a cable observation. |
| [6. When should the rack report run?](chapters/06-scheduling.md) | Predict the next run and trace a missing inventory record. |
| [7. The report opens, but one drive is missing](chapters/07-disk-arrays.md) | Read a degraded mirror and predict which bays can fail together. |
| [8. Is the server out of RAM?](chapters/08-memory.md) | Measure one process and decide whether a memory alert needs action. |
| [9. Where did this command come from?](chapters/09-packages.md) | Find a package owner and preview an install before changing a VM. |
| [10. Which inventory do we restore?](chapters/10-restore-points.md) | Select backup sets, restore a cable record, and verify the recovered version. |
| [11. Which rack has the most ports marked down?](chapters/11-port-census.md) | Build a ranked report and check a misleading text match. |
| [12. Which gateway gets the report?](chapters/12-route-choice.md) | Predict the first hop, then inspect a Linux route lookup. |
| [13. Where did VLAN 20 go?](chapters/13-vlan-ticket.md) | Compare a host tag with a trunk and trace the frame. |
| [14. Who can read the next shift’s report?](chapters/14-creation-mask.md) | Predict permissions and compare new notes with an existing file. |
| [15. Can we close the ticket?](chapters/15-uplink.md) | Find a hidden note and solve a rack mystery. |
| [16. Why won’t the report open?](chapters/16-broken-report.md) | [Fix a broken link and earn four points](games/broken-report/README.md). |
| [17. Which report can the next shift trust?](chapters/17-checksum.md) | [Find the approved copy in Checksum shift](games/checksum-shift/README.md). |
| [18. Why did a failed inventory job say it succeeded?](chapters/18-report-publish.md) | Repair a Bash publisher and prove a failed read preserves the last good report. |
| [19. Which port will the next commit record?](chapters/19-git-handoff.md) | Stage the right rack change, keep a draft local and check your work for four points. |
| [20. Why did a damaged backup print the right port?](chapters/20-backup-triage.md) | Test three gzip exports, recover the approved record and replay with another rack. |
| [21. Why is yesterday’s log still growing?](chapters/21-log-shift.md) | Find a stale writer, repair a read-only descriptor and prove where the next event lands. |

[Play the missing uplink](games/missing-uplink/README.md) · [Free Linux games](games/free-terminal-games.md)

[Find a chapter by keyword](topic-directory.md)

[Free browser terminals, videos, and optional Steam games](practice.md)

Begin with [lab setup](setup.md) if you need a Linux terminal. Each chapter has a short lab and a question you can try without the walkthrough. After one chapter, review just its [flashcards](review/README.md).

Preparing for CompTIA Linux+ V8 (XK0-006)? Use the [objective tracker](objectives.md) to see exactly which skills these labs practice and which topics still need study. For a portfolio sample, the [storage ticket](chapters/03-storage.md) ends with directions for writing up your own findings.
