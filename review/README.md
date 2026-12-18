# Chapter review cards

[Can you see a file and still be locked out? Try six permission questions.](#locked-note)

**New to Bash?** [Try six First Shift questions](#first-shift) on hidden files, spaces in names and the difference between an error and an alert about one.

Pick a chapter below to practice in your browser. Choose an answer before opening the explanation. For a scored round, use the [terminal quiz](#terminal-quiz). [Return to the study guide](../README.md).

| Lesson | Browser cards | Quiz and Anki tag |
| --- | --- | --- |
| [1. Terminal](../chapters/01-terminal.md) | [Practice](#chapter-1) | `chapter_01` |
| [2. Logs](../chapters/02-logs.md) | [Practice](#chapter-2) | `chapter_02` |
| [3. Storage](../chapters/03-storage.md) | [Practice](#chapter-3) | `chapter_03` |
| [4. Processes](../chapters/04-processes.md) | [Practice](#chapter-4) | `chapter_04` |
| [5. Interfaces](../chapters/05-interfaces.md) | [Practice](#chapter-5) | `chapter_05` |
| [6. Scheduling](../chapters/06-scheduling.md) | [Practice](#scheduling-shift) | `chapter_06` |
| [7. Disk arrays](../chapters/07-disk-arrays.md) | [Practice](#disk-array-review) | `chapter_07` |
| [8. Memory](../chapters/08-memory.md) | [Practice](#memory-review) | `chapter_08` |
| [9. Packages](../chapters/09-packages.md) | [Practice](#package-review) | `chapter_09` |
| [10. Restore points](../chapters/10-restore-points.md) | [Practice](#restore-point-review) | `chapter_10` |
| [11. Port census](../chapters/11-port-census.md) | [Practice](#port-census-review) | `chapter_11` |
| [12. Route choice](../chapters/12-route-choice.md) | [Practice](#route-choice-review) | `chapter_12` |
| [13. Vlan ticket](../chapters/13-vlan-ticket.md) | [Practice](#vlan-review) | `chapter_13` |
| [14. Creation mask](../chapters/14-creation-mask.md) | [Practice](#creation-mask-review) | `chapter_14` |
| [15. Uplink](../chapters/15-uplink.md) | [Practice](#uplink-review) | `chapter_15` |
| [16. Broken report](../chapters/16-broken-report.md) | [Practice](#broken-report-review) | `chapter_16` |
| [17. Checksum](../chapters/17-checksum.md) | [Practice](#checksum-shift-review) | `chapter_17` |
| [18. Report publish](../chapters/18-report-publish.md) | [Practice](#chapter-18) | `chapter_18` |
| [19. Git handoff](../chapters/19-git-handoff.md) | [Practice](#chapter-19) | `chapter_19` |
| [20. Backup triage](../chapters/20-backup-triage.md) | [Practice](#chapter-20) | `chapter_20` |
| [21. Log rotation](../chapters/21-log-shift.md) | [Practice](#chapter-21) | `chapter_21` |

## Terminal quiz

From the repository root, run one command at a time with Python 3.9 or newer. [Set up your checkout](../setup.md#run-the-quiz).

```bash
python3 review/quiz.py
python3 review/quiz.py --list
python3 review/quiz.py --topic chapter_06
python3 review/quiz.py --topic dns_shift --count 2 --seed 7
```

The first command draws five mixed questions. The second lists tags and counts. A topic by itself gives you all its cards. The last command draws two DNS questions in a repeatable order.

Enter A, B or C. Each answer reveals the explanation. After a miss, write down the printed ID and review the linked chapter above. Enter **y** at the end for a separate score on just the missed questions. Your first score stays visible. To repeat selected questions later, replace the sample IDs below with yours.

```bash
python3 review/quiz.py --ids chapter_01-01 scheduling-02
```

IDs use the first tag and the question's position within that tag. Chapter 6 uses the original `scheduling` prefix. Save IDs with the version of the deck you practiced. The quiz keeps scores in the terminal only.

## Import into Anki

In Anki Desktop, download [the tab-separated deck](linux-plus.tsv) using the raw download button, then choose **File → Import**. Use the Basic note type and a deck named `Linux+ XK0-006`. In the preview, check that columns 1, 2, and 3 map to Front, Back, and Tags. In Browse, try `tag:chapter_06` for the four scheduling decisions. [Anki text import guide](https://docs.ankiweb.net/importing/text-files.html)

## Chapter 1

**You changed directories and want the absolute path of your current location. Which command do you run?**

- A. ls
- B. pwd
- C. cd ..

🧠 Think: Do you need a listing, a location, or a move?

<details><summary>Show answer</summary>

**B. pwd**

- A. ls: Lists entries in the current directory.
- B. pwd: Prints the current working directory.
- C. cd ..: Moves to the parent directory.

📦 Key Idea: Check your location before diagnosing a missing file.

</details>

**You are inside notes, and ls shows handoff.txt. Which command reads it from here?**

- A. cat handoff.txt
- B. cat notes/handoff.txt
- C. ls handoff.txt

🧠 Think: Resolve each path from the directory you're in.

<details><summary>Show answer</summary>

**A. cat handoff.txt**

- A. cat handoff.txt: Reads the file in the current directory.
- B. cat notes/handoff.txt: Looks for another notes directory below the current one.
- C. ls handoff.txt: Lists the entry without reading its text.

📦 Key Idea: A relative path begins at the current directory.

</details>

**You are in the notes directory. Which command moves up exactly one directory?**

- A. cd /
- B. cd .
- C. cd ..

🧠 Think: Where does each path lead?

<details><summary>Show answer</summary>

**C. cd ..**

- A. cd /: Moves to the filesystem root.
- B. cd .: Stays in the current directory.
- C. cd ..: Moves to the parent directory.

📦 Key Idea: A single dot means here. Two dots mean the parent.

</details>

## Chapter 2

**You know the filename ends in .log but don't know its directory under logs. Which command finds matching regular files?**

- A. grep ERROR logs/backup.log
- B. find logs -type f -name '*.log'
- C. ls logs

🧠 Think: Are you searching names or contents, and should the search include subdirectories?

<details><summary>Show answer</summary>

**B. find logs -type f -name '*.log'**

- A. grep ERROR logs/backup.log: Reads matching lines in one named file.
- B. find logs -type f -name '*.log': Searches the directory tree for regular files matching the quoted name pattern.
- C. ls logs: Lists the immediate entries without filtering by name or descending into each directory.

📦 Key Idea: Use find for a search by file properties.

</details>

**Which command displays matching error lines with their original line numbers?**

- A. grep -c '^ERROR ' logs/backup.log
- B. wc -l logs/backup.log
- C. grep -n '^ERROR ' logs/backup.log

🧠 Think: What information needs to remain attached to each matching line?

<details><summary>Show answer</summary>

**C. grep -n '^ERROR ' logs/backup.log**

- A. grep -c '^ERROR ' logs/backup.log: Prints the number of matching lines.
- B. wc -l logs/backup.log: Counts every newline in the file.
- C. grep -n '^ERROR ' logs/backup.log: Prints each matching line with its source line number.

📦 Key Idea: Use -n to locate a match and -c to count matching lines.

</details>

**Your log already has three entries. Which operator adds a fourth entry at the end?**

- A. &gt;&gt;
- B. &gt;
- C. |

🧠 Think: What should happen to the first three entries?

<details><summary>Show answer</summary>

**A. &gt;&gt;**

- A. &gt;&gt;: Appends new output to the existing file.
- B. &gt;: Replaces the file contents with new output.
- C. |: Sends output to another command.

📦 Key Idea: Use append redirection to preserve existing entries.

</details>

## Chapter 3

**A teammate asks how much room is available on the filesystem holding backups. Which command answers that?**

- A. du -sh backups
- B. ls backups
- C. df -h backups

🧠 Think: Does the question concern one directory or the filesystem holding it?

<details><summary>Show answer</summary>

**C. df -h backups**

- A. du -sh backups: Summarizes space used under the directory.
- B. ls backups: Lists its entries.
- C. df -h backups: Reports filesystem capacity and available space.

📦 Key Idea: Read Avail in df when planning another write.

</details>

**Which command compares allocated space under backups and reports separately?**

- A. du -sh backups reports
- B. df -h backups reports
- C. pwd

🧠 Think: Both directories are on the same mount.

<details><summary>Show answer</summary>

**A. du -sh backups reports**

- A. du -sh backups reports: Reports a total for each named directory.
- B. df -h backups reports: Reports space at filesystem scope.
- C. pwd: Prints the working directory path.

📦 Key Idea: Two directories on one filesystem can have very different totals.

</details>

**The backups directory uses 4 MiB. What else do you need to assess whether a 100 MiB backup will fit?**

- A. The number of lines in the backup log
- B. Available space on the destination filesystem
- C. The name of your current shell

🧠 Think: Which measurement can be compared with the requested capacity?

<details><summary>Show answer</summary>

**B. Available space on the destination filesystem**

- A. The number of lines in the backup log: Describes log length, not available storage.
- B. Available space on the destination filesystem: Lets you compare available capacity with the size of the planned write.
- C. The name of your current shell: Identifies the command interpreter.

📦 Key Idea: A directory's current size alone cannot establish free capacity.

</details>

## Chapter 4

**Two timers named sleep are running. What identifies one of those running processes?**

- A. Its command name
- B. Its PID
- C. The terminal title

🧠 Think: Which value distinguishes two instances of one program?

<details><summary>Show answer</summary>

**B. Its PID**

- A. Its command name: Both commands have the same name.
- B. Its PID: Linux gives each live process a distinct process ID.
- C. The terminal title: The same terminal can start both timers.

📦 Key Idea: Record the PID while the process is running.

</details>

**Which Bash command waits for your background timer and gives you its exit status?**

- A. jobs -l
- B. ps -p "$timer_pid"
- C. wait "$timer_pid"

🧠 Think: Do you need a snapshot or the completion result?

<details><summary>Show answer</summary>

**C. wait "$timer_pid"**

- A. jobs -l: Lists jobs tracked by this shell.
- B. ps -p "$timer_pid": Reports whether the process is present at that moment.
- C. wait "$timer_pid": Waits for this child process and returns its status.

📦 Key Idea: Read $? immediately after wait to capture its result.

</details>

**Which value should you save immediately after starting sleep 120 & to identify that child?**

- A. $!
- B. $?
- C. $$

🧠 Think: Which shell value changes when a background job starts?

<details><summary>Show answer</summary>

**A. $!**

- A. $!: Expands to the most recent background PID.
- B. $?: Holds the preceding command’s exit status.
- C. $$: Identifies the shell itself.

📦 Key Idea: Capture $! before starting another background job.

</details>


## Chapter 5

**You want to see which IPv4 gateway the host uses by default. Which check fits?**

- A. ip -brief link
- B. ip route show default
- C. ps -p 1

🧠 Think: Which output describes the next hop?

<details><summary>Show answer</summary>

**B. ip route show default**

- A. ip -brief link: Shows interfaces and link information.
- B. ip route show default: Displays the default IPv4 route if one exists. Look for via and dev.
- C. ps -p 1: Shows process information for PID 1.

📦 Key Idea: Read the route to identify the next hop.

</details>

**A wired adapter stays UP but changes from LOWER_UP to NO-CARRIER. What should you inspect first?**

- A. The DNS search suffix
- B. The backup directory
- C. The cable and peer switch port

🧠 Think: At what layer was a change observed?

<details><summary>Show answer</summary>

**C. The cable and peer switch port**

- A. The DNS search suffix: Name resolution cannot explain a lost carrier signal.
- B. The backup directory: Storage usage does not establish Ethernet link state.
- C. The cable and peer switch port: The local link lost carrier. Check both cable ends and the peer port.

📦 Key Idea: Administrative state and carrier answer different questions.

</details>

**Which interface lets software address this same Linux host through loopback?**

- A. lo
- B. A physical switch port
- C. The default gateway

🧠 Think: Which path stays within the host?

<details><summary>Show answer</summary>

**A. lo**

- A. lo: lo is the Linux loopback interface.
- B. A physical switch port: This is a connection point on a switch.
- C. The default gateway: This is a next hop used by a default route.

📦 Key Idea: Loopback traffic stays on the host.

</details>

## Visual lab checkpoint

After trying the rack, branching, or storage exercise, answer these from memory.

**A new host pings a neighbor on the same IPv4 subnet. What does an ARP reply normally supply?**

- A. The neighbor's MAC address
- B. The default gateway's password
- C. The application's port number

🧠 Think: What address does an Ethernet frame need?

<details><summary>Show answer</summary>

**A. The neighbor's MAC address**

- A. The neighbor's MAC address — Maps the neighbor's IPv4 address to a link-layer address.
- B. The default gateway's password — Credentials are outside this exchange.
- C. The application's port number — Transport ports belong to a different layer.

📦 Key Idea: Check the neighbor table for a local address mapping.

</details>

**A technician reseats a cable and the host now reports LOWER_UP. What has the host observed?**

- A. A successful web request
- B. A working link at the lower layer
- C. A valid DNS answer

🧠 Think: Which evidence came from the adapter?

<details><summary>Show answer</summary>

**B. A working link at the lower layer**

- A. A successful web request — Requires a test involving the service.
- B. A working link at the lower layer — The driver reports the lower layer is up.
- C. A valid DNS answer — Requires a name lookup.

📦 Key Idea: Verify the service separately after a link recovers.

</details>

**On cable-check, you commit a corrected rack note. Where does main point immediately afterward?**

- A. To cable-check's newest commit
- B. To the staged file
- C. To its previous commit

🧠 Think: Which branch was checked out?

<details><summary>Show answer</summary>

**C. To its previous commit**

- A. To cable-check's newest commit — Only the checked-out branch advanced here.
- B. To the staged file — Branches reference commits.
- C. To its previous commit — Main did not move during the commit on cable-check.

📦 Key Idea: Read the branch labels alongside the commit IDs.

</details>

**Which check ranks directories by allocated space with the largest first?**

- A. df -h
- B. du -sk backups reports | sort -nr
- C. ls -lt

🧠 Think: Which command measures directory trees in the same unit?

<details><summary>Show answer</summary>

**B. du -sk backups reports | sort -nr**

- A. df -h — Shows filesystem capacity.
- B. du -sk backups reports | sort -nr — Measures both directory totals in KiB and sorts numerically in reverse order.
- C. ls -lt — Sorts entries by modification time.

📦 Key Idea: Choose the measurement before sorting its output.

</details>

[Back to the book](../README.md)

## Night-shift checkpoint


**A TX byte counter rises by 8,000,000 bytes in four seconds. What average rate does that show?**

- A. 2 Mb/s
- B. 16 Mb/s
- C. 64 Mb/s

🧠 Think: Convert bytes to bits, then divide by elapsed time.

<details><summary>Show answer</summary>

**B. 16 Mb/s**

- A. 2 Mb/s — Divides by time but leaves the result in megabytes per second.
- B. 16 Mb/s — Eight million bytes times eight divided by four seconds equals sixteen million bits per second.
- C. 64 Mb/s — Converts to bits but omits the interval.

📦 Key Idea: Use two readings of the same counter and record the time interval.

</details>

**Your event tags appear as disk, link, disk. Which method produces one total per tag?**

- A. Count adjacent tags immediately
- B. Sort the tags, then count adjacent matches
- C. Count the lines in the entire file

🧠 Think: Which operation brings identical tags together?

<details><summary>Show answer</summary>

**B. Sort the tags, then count adjacent matches**

- A. Count adjacent tags immediately — The separated disk entries form two groups.
- B. Sort the tags, then count adjacent matches — Sorting groups identical tags so uniq -c can count them.
- C. Count the lines in the entire file — A line count gives a single total across tags.

📦 Key Idea: Use the original timeline for sequence and a sorted stream for totals.

</details>

**You have the exact filename recorded in Ubuntu's package database. Which query returns its owning package?**

- A. dpkg-query -L coreutils
- B. command -v ls
- C. dpkg-query -S followed by the path

🧠 Think: Which direction are you searching?

<details><summary>Show answer</summary>

**C. dpkg-query -S followed by the path**

- A. dpkg-query -L coreutils — Starts with a package and lists its files.
- B. command -v ls — Shows how the shell resolves the command.
- C. dpkg-query -S followed by the path — Starts with a path and looks for its package owner.

📦 Key Idea: Package-to-files and path-to-package are opposite lookups.

</details>

**An asset dictionary has fields name and role. Which expression reads its role value?**

- A. asset["role"]
- B. len(asset)
- C. asset[0]

🧠 Think: What identifies an entry in this dictionary?

<details><summary>Show answer</summary>

**A. asset["role"]**

- A. asset["role"] — Uses the existing string key.
- B. len(asset) — Returns the number of entries.
- C. asset[0] — Looks for an integer key that this dictionary does not contain.

📦 Key Idea: Choose the field by key.

</details>

## Storage shift checkpoint


**A host cannot create a file under /srv. Blocks are 42% used and free inodes are zero. Which check best confirms the suspected limit?**

- A. df -i /srv
- B. du -sh /srv
- C. pwd

🧠 Think: Which resource tracks file records?

<details><summary>Show answer</summary>

**A. df -i /srv**

- A. df -i /srv — Reports inode availability for that path.
- B. du -sh /srv — Summarizes allocated space under a directory.
- C. pwd — Shows the shell's current location.

📦 Key Idea: Check inode and block availability separately.

</details>

**Which command identifies the mount covering an existing directory?**

- A. ls -i directory
- B. findmnt --target directory
- C. wc -c file

🧠 Think: The job specifies a path. You need the backing mount.

<details><summary>Show answer</summary>

**B. findmnt --target directory**

- A. ls -i directory — Shows the inode number of listed entries.
- B. findmnt --target directory — Resolves the path to its covering mount.
- C. wc -c file — Counts bytes in a file.

📦 Key Idea: A directory name alone cannot establish which volume is mounted.

</details>

**Two hard-linked names on the same filesystem identify how many distinct inodes?**

- A. Two
- B. One per directory
- C. One

🧠 Think: What does creating a hard link add?

<details><summary>Show answer</summary>

**C. One**

- A. Two — Two directory entries can share the record.
- B. One per directory — The file can have names in different directories.
- C. One — Both names refer to the same inode.

📦 Key Idea: Count distinct device and inode pairs.

</details>

**A restored file passes its checksum. Which extra check documents the filesystem it was restored onto?**

- A. Run findmnt --target on the restore directory
- B. Repeat the checksum
- C. Count lines in the file

🧠 Think: What evidence identifies storage placement?

<details><summary>Show answer</summary>

**A. Run findmnt --target on the restore directory**

- A. Run findmnt --target on the restore directory — Reports the covering mount and backing source.
- B. Repeat the checksum — Confirms the same content again.
- C. Count lines in the file — Describes text length.

📦 Key Idea: Verify both contents and destination.

</details>

## Service desk checkpoint


**Which query checks whether a unit is active right now?**

- A. systemctl is-enabled
- B. systemctl is-active
- C. journalctl --list-boots

🧠 Think: Which question concerns the present run?

<details><summary>Show answer</summary>

**B. systemctl is-active**

⚡ Why:

- A. systemctl is-enabled — Reports the unit's enablement state.
- B. systemctl is-active — Queries the current active state.
- C. journalctl --list-boots — Lists boots represented in the journal.

📦 Key Idea: Check current state separately from boot configuration.

</details>

**A unit with WantedBy=multi-user.target is disabled. What does enabling it normally create?**

- A. An installation link in the target's wants directory
- B. A new executable binary
- C. A successful application sample

🧠 Think: What did the offline lab change?

<details><summary>Show answer</summary>

**A. An installation link in the target's wants directory**

⚡ Why:

- A. An installation link in the target's wants directory — The link expresses a dependency for activation through the target.
- B. A new executable binary — The installed executable stays the same.
- C. A successful application sample — An output sample requires the application to run and do its work.

📦 Key Idea: Inspect the link and verify the application separately.

</details>

**Which journalctl options narrow entries to one unit during the current boot?**

- A. -n 20 alone
- B. --list-boots
- C. -u UNIT -b

🧠 Think: Filter by both source and boot.

<details><summary>Show answer</summary>

**C. -u UNIT -b**

⚡ Why:

- A. -n 20 alone — Limits the count but leaves source and boot unrestricted.
- B. --list-boots — Lists available boots.
- C. -u UNIT -b — Selects the named unit and current boot.

📦 Key Idea: Scope the evidence to the affected run.

</details>

**A long-running reporter is active after restart. Which observation supports closing a missing-output ticket?**

- A. The old report still exists
- B. A new valid sample arrived at the intended path
- C. The unit is enabled

🧠 Think: What did the user need from the service?

<details><summary>Show answer</summary>

**B. A new valid sample arrived at the intended path**

⚡ Why:

- A. The old report still exists — An old file can predate the incident.
- B. A new valid sample arrived at the intended path — Confirms the expected work completed after restart.
- C. The unit is enabled — Describes activation configuration.

📦 Key Idea: Check the deliverable the user depends on.

</details>

## Container shift checkpoint


**A collector is removed and replaced from the same image. Which new file should survive when the same volume is reattached?**

- A. A note in its old writable layer
- B. A handoff written in the mounted volume
- C. Every new file from the old container

🧠 Think: Where were the bytes written?

<details><summary>Show answer</summary>

**B. A handoff written in the mounted volume**

⚡ Why:

- A. A note in its old writable layer — The old layer belongs to the removed container.
- B. A handoff written in the mounted volume — The named volume holds data across replacement.
- C. Every new file from the old container — Sharing an image does not copy writes from an earlier container.

📦 Key Idea: Record the mount for every path that must persist.

</details>

**Which inspect field gives the path visible to the application inside a container?**

- A. Destination
- B. Name of the volume
- C. RW

🧠 Think: The ticket asks where the process reads its file.

<details><summary>Show answer</summary>

**A. Destination**

⚡ Why:

- A. Destination — Identifies the mount path inside the container.
- B. Name of the volume — Identifies the volume being mounted.
- C. RW — Describes whether the mount permits writes.

📦 Key Idea: Compare both volume identity and destination.

</details>

**The correct volume is mounted at /archive. The collector reads /reports/handoff. Where should you inspect for the old handoff first?**

- A. /reports/handoff on the physical host
- B. The image tag
- C. /archive/handoff inside the container

🧠 Think: Follow the data to the actual mount.

<details><summary>Show answer</summary>

**C. /archive/handoff inside the container**

⚡ Why:

- A. /reports/handoff on the physical host — That host path is not established by the mapping.
- B. The image tag — A tag identifies an image reference.
- C. /archive/handoff inside the container — The mounted data is visible under /archive.

📦 Key Idea: A path mismatch can resemble missing data.

</details>

**A read-only verifier sees yesterday's report after replacement. What is established?**

- A. The writer produced a fresh sample
- B. The verifier can read that existing report
- C. Every process can update it

🧠 Think: Which action was actually observed?

<details><summary>Show answer</summary>

**B. The verifier can read that existing report**

⚡ Why:

- A. The writer produced a fresh sample — Requires evidence after replacement.
- B. The verifier can read that existing report — A successful read verifies visibility for this reader.
- C. Every process can update it — A read-only mount prevents writes through that mount.

📦 Key Idea: Verify fresh application output separately.

</details>

## DNS shift checkpoint


**A DNS client times out and receives no response header. What can you conclude?**

- A. The queried name does not exist
- B. No reply reached the client within its timeout
- C. The record has a zero TTL

🧠 Think: Was any response code observed?

<details><summary>Show answer</summary>

**B. No reply reached the client within its timeout**

⚡ Why:

- A. The queried name does not exist — Requires evidence such as an NXDOMAIN response.
- B. No reply reached the client within its timeout — Describes the observation without guessing its cause.
- C. The record has a zero TTL — Requires information from a record.

📦 Key Idea: Distinguish a missing reply from a negative reply.

</details>

**A troubleshooting ticket asks for the IPv6 address of a host. Which DNS record type should you request?**

- A. A
- B. AAAA
- C. PTR

🧠 Think: Which record carries a forward IPv6 address?

<details><summary>Show answer</summary>

**B. AAAA**

⚡ Why:

- A. A — Supplies an IPv4 address.
- B. AAAA — Supplies an IPv6 address.
- C. PTR — Maps a reverse lookup name to a domain name.

📦 Key Idea: Match the query type to the address family.

</details>

**The resolver cached an A record at 09:00:00 with a 120-second TTL. In the simple cache model, when does that entry expire?**

- A. 09:00:30
- B. 09:01:20
- C. 09:02:00

🧠 Think: Add the lifetime to the time the answer was cached.

<details><summary>Show answer</summary>

**C. 09:02:00**

⚡ Why:

- A. 09:00:30 — Only 30 seconds have elapsed.
- B. 09:01:20 — Only 80 seconds have elapsed.
- C. 09:02:00 — Exactly 120 seconds have elapsed.

📦 Key Idea: Each cache has its own insertion time.

</details>

**getent returns an address for localhost. Which claim does that support?**

- A. The configured system name-service lookup returned an address
- B. A public DNS server answered
- C. A web application is running

🧠 Think: Which parts of the path did this command actually exercise?

<details><summary>Show answer</summary>

**A. The configured system name-service lookup returned an address**

⚡ Why:

- A. The configured system name-service lookup returned an address — The result can come from a local source such as the hosts file.
- B. A public DNS server answered — A DNS network exchange is not required.
- C. A web application is running — A name lookup does not test the application.

📦 Key Idea: Choose a tool that tests the layer named in the ticket.

</details>

## Scheduling shift

**Which user crontab runs at 09:15 on weekdays?**

- A. 15 9 * * 1-5
- B. 9 15 * * 1-5
- C. 15 9 * * *

<details><summary>Show answer</summary>

**A. 15 9 * * 1-5**

Minute 15 and hour 9 match the request. These fields select 15:09. This includes weekends.

</details>

**Which tool queues one run after a maintenance window?**

- A. cron
- B. at
- C. anacron

<details><summary>Show answer</summary>

**B. at**

Cron describes recurring clock matches. at queues a command for a specified time. Anacron handles periodic jobs.

</details>

**A daily cleanup is overdue because a laptop was off. Which tool fits?**

- A. atq
- B. ps
- C. anacron

<details><summary>Show answer</summary>

**C. anacron**

atq lists pending at jobs. ps displays processes. Anacron can run an overdue periodic job when the machine is available.

</details>

**A timer triggered at 09:15, but the inventory still shows yesterday. Which check explains a failed run?**

- A. Read the next trigger time
- B. Read the activated service journal around 09:15
- C. List interface names

<details><summary>Show answer</summary>

**B. Read the activated service journal around 09:15**

A future trigger says when another run is due. The service journal can show a missing input or other execution error. Interface names alone reveal no report outcome.

</details>

## Disk array review

Filter by `chapter_07` in Anki or try these on GitHub.

**A two-member RAID 1 reads [2/1] [U_]. A file opens. What should the ticket say?**

- A. Both copies are healthy
- B. The file is readable and the mirror is degraded
- C. The filesystem is full

<details><summary>Show answer</summary>

**B. The file is readable and the mirror is degraded**

A. Two working members would be needed for full redundancy.

B. One active member can serve this read.

C. The status does not measure available space.

</details>

**Which command identifies the filesystem mounted at the path /?**

- A. findmnt -T /
- B. df -i /
- C. cat /proc/mdstat

<details><summary>Show answer</summary>

**A. findmnt -T /**

A. findmnt resolves a path to its mount and source.

B. df -i reports inode usage.

C. mdstat describes software array state.

</details>

**Pairs 1+2 and 3+4 form a four-drive RAID 10. After drive 1 fails, which second loss removes the remaining copy in its pair?**

- A. Drive 3
- B. Drive 4
- C. Drive 2

<details><summary>Show answer</summary>

**C. Drive 2**

A. Drive 3 belongs to the other pair.

B. Drive 4 belongs to the other pair.

C. Drive 2 holds the surviving copy in the first pair.

</details>

**A correct report was overwritten on a healthy mirror. Where should you look first for the earlier contents?**

- A. The second member
- B. A retained backup from before the overwrite
- C. The mount table

<details><summary>Show answer</summary>

**B. A retained backup from before the overwrite**

A. Working members receive the overwrite.

B. The older backup can contain the required version.

C. Mount records identify filesystems and paths.

</details>

**Which layout distributes data across drives with no redundancy?**

- A. RAID 0
- B. RAID 1
- C. RAID 6

<details><summary>Show answer</summary>

**A. RAID 0**

A. Striping splits data across members.

B. Mirroring keeps copies.

C. Dual parity supports recovery from two member failures.

</details>

**Which clue best supports closing a degraded mirror ticket?**

- A. A file opens
- B. The device still has the same name
- C. Both members are up and recovery has completed

<details><summary>Show answer</summary>

**C. Both members are up and recovery has completed**

A. One surviving copy can serve a read.

B. A name can remain unchanged after a failure.

C. The expected working member count and completed recovery address the alert.

</details>

## Memory review

**Which field estimates headroom for a new application?**

- A. MemFree
- B. MemAvailable
- C. SwapTotal

<details><summary>Check answer</summary>

B. MemAvailable. MemFree counts unused RAM. MemAvailable estimates usable headroom. SwapTotal measures configured swap capacity.

</details>

**Which measure describes resident pages for one process?**

- A. RSS
- B. SwapFree
- C. MemTotal

<details><summary>Check answer</summary>

A. RSS. RSS measures resident process memory. SwapFree measures unused swap and MemTotal describes usable physical memory across the system.

</details>

**Which readings show recent swap traffic?**

- A. Installed DIMM count
- B. Swap capacity
- C. Interval si and so in vmstat

<details><summary>Check answer</summary>

C. Interval si and so in vmstat. Interval counters show page transfers. Module count and swap capacity describe resources.

</details>

**After a RAM upgrade, which comparison tests visible capacity?**

- A. MemTotal on the same server before and after
- B. MemFree on a different VM
- C. RSS of one editor

<details><summary>Check answer</summary>

A. MemTotal on the same server before and after. MemTotal compares kernel-visible capacity. Another VM and a single process measure different things.

</details>

**Which pattern warrants investigating a possible leak?**

- A. One temporary peak
- B. Idle RSS keeps climbing after comparable jobs
- C. Cache grows during a file read

<details><summary>Check answer</summary>

B. Idle RSS keeps climbing after comparable jobs. A rising baseline warrants more investigation. A temporary peak and file caching can both occur during ordinary work.

</details>

## Package review

**Which value belongs in an inventory of software on this VM?**

- A. Installed version
- B. Candidate version
- C. Repository name

<details><summary>Check answer</summary>

A. Installed version. Installed records current local state. Candidate predicts a selection, and a repository names a source.

</details>

**Which action previews installing tree?**

- A. apt update
- B. apt-get -s install tree
- C. dpkg-query -L tree

<details><summary>Check answer</summary>

B. apt-get -s install tree. The simulation resolves a proposed transaction. Update refreshes metadata. The dpkg listing shows recorded paths.

</details>

**Which query maps a recorded path to its package?**

- A. apt-cache policy
- B. command -v
- C. dpkg-query -S

<details><summary>Check answer</summary>

C. dpkg-query -S. The ownership search matches a path. Policy shows version selection, while command lookup asks the shell.

</details>

**Two packages need the same already-installed compatible library. How many new copies of that library are needed?**

- A. Zero
- B. One per dependency edge
- C. Two

<details><summary>Check answer</summary>

A. Zero. The installed library satisfies both requirements. Counting arrows as installations double-counts shared dependencies.

</details>

**A repository page lists a utility. Which question still needs local evidence?**

- A. What distribution is the page for?
- B. Is this version installed on my VM?
- C. What name appears on the page?

<details><summary>Check answer</summary>

B. Is this version installed on my VM?. A repository describes available software. Local package records establish installed state. The page identifies its distribution and package name.

</details>

## Restore point review

**Which sets restore a Friday differential?**

- A. Friday differential only
- B. Matching full and Friday differential
- C. All earlier differentials

<details><summary>Check answer</summary>

B. Matching full and Friday differential. The full supplies unchanged data. Friday supplies changes since that baseline. Earlier differentials are unnecessary.

</details>

**A full is followed by I1, I2 and I3. Which sets recover the complete I3 point?**

- A. Full and I3
- B. I1 through I3 only
- C. Full, I1, I2 and I3

<details><summary>Check answer</summary>

C. Full, I1, I2 and I3. Each incremental depends on the preceding state. Skipping earlier changes or the baseline can omit required data.

</details>

**The service returns 18 minutes after an outage. Which target measures this interval?**

- A. RTO
- B. RPO
- C. Backup retention

<details><summary>Check answer</summary>

A. RTO. RTO concerns downtime. RPO concerns lost work measured in time. Retention governs how long copies are kept.

</details>

**Which evidence verifies a requested port assignment was recovered?**

- A. Archive size
- B. Successful extraction alone
- C. Restored record matches the expected rack and port

<details><summary>Check answer</summary>

C. Restored record matches the expected rack and port. Size and exit status do not establish the content of that record. Reading and comparing it tests the user’s request.

</details>

**A backup completed after a mistaken overwrite. Which point should you investigate first?**

- A. Newest copy regardless of content
- B. Latest known-good copy before the overwrite
- C. Oldest copy available

<details><summary>Check answer</summary>

B. Latest known-good copy before the overwrite. The newest copy may preserve the mistake. The oldest may discard avoidable work. A verified pre-change point addresses both concerns.

</details>

## Port census review

**Which command counts consecutive identical lines?**

- A. uniq -c
- B. sort -u
- C. wc -l

<details><summary>Check answer</summary>

A. uniq -c. uniq -c counts each run. sort -u discards repeats. wc -l counts newline characters across the stream.

</details>

**Which field holds state in rack,port,state?**

- A. First
- B. Second
- C. Third

<details><summary>Check answer</summary>

C. Third. Rack identifies the enclosure, port identifies the connection and the third field describes state.

</details>

**Which step puts a count of 12 before a count of 3?**

- A. sort -u
- B. sort -nr
- C. uniq

<details><summary>Check answer</summary>

B. sort -nr. Numeric reverse sort ranks the larger count first. Unique sorting and adjacent duplicate removal do not rank counts.

</details>

**Which command saves a report while also displaying it?**

- A. tee counts.txt
- B. wc -l
- C. cut -d, -f1

<details><summary>Check answer</summary>

A. tee counts.txt. tee copies the stream to the file and standard output. wc counts and cut selects fields.

</details>

**Two ports are marked down. Which conclusion follows?**

- A. Two cables failed
- B. Two switches failed
- C. Two records have the down state

<details><summary>Check answer</summary>

C. Two records have the down state. The report counts recorded states. Determining a cable or switch fault requires separate evidence.

</details>

## Route choice review

**What wins for 198.51.100.140 when matching /24 and upper /25 routes share a table?**

- A. The /24
- B. The /25
- C. The default route

<details><summary>Check answer</summary>

B. The /25. The /25 matches more leading bits. The /24 and /0 also match but are less specific.

</details>

**Which command asks for a route decision for one IPv4 destination?**

- A. ip -4 route get
- B. ip link show
- C. ip neigh show

<details><summary>Check answer</summary>

A. ip -4 route get. Route get resolves a destination. Link lists interfaces and neigh shows neighbor mappings.

</details>

**What does via identify in an IPv4 route?**

- A. Source address
- B. Switch port label
- C. Next-hop router

<details><summary>Check answer</summary>

C. Next-hop router. Via names the gateway. Src can name a source address. A physical switch port label requires other evidence.

</details>

**A lookup succeeds. What is established?**

- A. The application accepted the report
- B. Linux selected a route
- C. The cable passed a physical test

<details><summary>Check answer</summary>

B. Linux selected a route. A local decision establishes the route. Application receipt and physical cable condition require separate checks.

</details>

## VLAN review

**Which field establishes a Linux VLAN device’s configured tag?**

- A. Its name suffix
- B. The id in detailed VLAN output
- C. The switch port label

<details><summary>Check answer</summary>

B. The id in detailed VLAN output. The id records the configuration. Names and physical labels can be chosen independently.

</details>

**A trunk permits tagged IDs 12 and 20. What happens to tagged VLAN 2 under this policy?**

- A. It is permitted by 12
- B. It is permitted by 20
- C. It is outside the list

<details><summary>Check answer</summary>

C. It is outside the list. Compare complete VLAN IDs. Sharing a digit does not make two VLANs equal.

</details>

**What assigns ordinary untagged ingress traffic on an access port to VLAN 20?**

- A. The switch access VLAN setting
- B. A DNS query
- C. A default route

<details><summary>Check answer</summary>

A. The switch access VLAN setting. The access VLAN classifies the frame. DNS resolves names and a default route selects an IP forwarding path.

</details>

**Which evidence confirms inventory delivery after a trunk repair?**

- A. Carrier alone
- B. A fresh report received by the collector
- C. The interface name

<details><summary>Check answer</summary>

B. A fresh report received by the collector. Receipt tests the application outcome. Carrier and a device name alone leave delivery unverified.

</details>

## Creation mask review

**Which mode normally results from a 666 request and a 027 mask?**

- A. 640
- B. 750
- C. 600

<details><summary>Check answer</summary>

A. 640. Group read survives. The request lacks execute bits, ruling out 750. The mask leaves group read enabled, ruling out 600.

</details>

**A shell switches to 077 after creating a 644 file. What happens to its mode immediately?**

- A. Becomes 600
- B. Stays 644
- C. Becomes 777

<details><summary>Check answer</summary>

B. Stays 644. The mask applies when creating objects. A preexisting file keeps its mode. Changing the mask grants no new bits.

</details>

**Which directory permission allows traversal by a known name?**

- A. Read
- B. Write
- C. Search (execute)

<details><summary>Check answer</summary>

C. Search (execute). Read lists names, write helps modify directory entries, and search permits traversal.

</details>

**A program requests 600 with mask 022. What is the resulting mode without a default ACL?**

- A. 644
- B. 600
- C. 622

<details><summary>Check answer</summary>

B. 600. The program requested owner access only. A mask cannot add group or other permissions.

</details>

**Where should you inspect the mask for a scheduled report?**

- A. The creating process or its launch environment
- B. Any unrelated login shell
- C. The existing report’s name

<details><summary>Check answer</summary>

A. The creating process or its launch environment. The creator inherits its mask from its launch environment. Another shell and a filename do not establish that value.

</details>

## Uplink review

**Which command reveals .shift-note in handoff?**

- A. ls handoff
- B. ls -a handoff
- C. pwd

<details><summary>Check answer</summary>

B. ls -a handoff. The -a option includes dotfiles. Ordinary ls omits them and pwd prints your location.

</details>

**R07 appears in a comment. Which check restricts the match to the rack column?**

- A. Compare field two with R07
- B. Search the entire line
- C. Count all rows

<details><summary>Check answer</summary>

A. Compare field two with R07. The rack is field two in the training log. A line search includes comments and a count alone cannot identify the rack.

</details>

**What establishes that a new report arrived?**

- A. Carrier returned
- B. A port is marked active
- C. A matching receipt event

<details><summary>Check answer</summary>

C. A matching receipt event. The receipt documents delivery. Carrier and inventory state describe other parts of the path.

</details>

**What does a leading dot do to a filename?**

- A. Encrypts its contents
- B. Hides it from ordinary ls output
- C. Changes its owner

<details><summary>Check answer</summary>

B. Hides it from ordinary ls output. The dot affects listing conventions. Encryption and ownership are separate operations.

</details>

## Broken report review

**Which tool prints a symbolic link’s stored target?**

- A. readlink
- B. pwd
- C. chmod

<details><summary>Check answer</summary>

A. readlink. readlink prints the target. pwd shows your working directory and chmod changes permissions.

</details>

**Where does a relative symbolic link target start?**

- A. The user’s home
- B. The directory holding the link
- C. The filesystem root

<details><summary>Check answer</summary>

B. The directory holding the link. The link’s parent supplies the base. The home directory and root apply only if the path leads there.

</details>

**Which Bash test recognizes a symbolic link even when its target is missing?**

- A. -e
- B. -d
- C. -L

<details><summary>Check answer</summary>

C. -L. -L tests the link itself. -e checks existence through the link and -d checks for a directory.

</details>

**A source file changes after a regular copy is made. Which path keeps the earlier content?**

- A. The independent copy
- B. A symbolic link to the source
- C. The source itself

<details><summary>Check answer</summary>

A. The independent copy. The copy holds its own data. A symbolic link resolves to the updated source.

</details>

## Checksum shift review

**What changes a file’s SHA-256 digest in this lab?**

- A. Renaming it
- B. Appending a newline
- C. Changing its mode

<details><summary>Check answer</summary>

B. Appending a newline. A newline changes the bytes. The filename and mode are filesystem metadata.

</details>

**Which command verifies a saved manifest?**

- A. sha256sum -c rack.sha256
- B. wc -c rack.txt
- C. cat rack.sha256

<details><summary>Check answer</summary>

A. sha256sum -c rack.sha256. The check option recomputes and compares. wc counts bytes and cat displays text.

</details>

**A digest matches yesterday’s report. What does that establish?**

- A. The cable is still connected
- B. The report was created today
- C. The bytes match the reference with high confidence

<details><summary>Check answer</summary>

C. The bytes match the reference with high confidence. A match supports integrity relative to that reference. It cannot establish live connectivity or creation time.

</details>

**Two files have equal byte counts. What checks their contents directly?**

- A. ls -l
- B. cmp
- C. pwd

<details><summary>Check answer</summary>

B. cmp. cmp compares file bytes. A listing shows metadata and pwd shows the working directory.

</details>

**Who can establish that a reference digest came from the intended publisher?**

- A. A verified publisher signature using a trusted key
- B. A matching filename
- C. An identical byte count

<details><summary>Check answer</summary>

A. A verified publisher signature using a trusted key. A verified signature supports source authentication. Names and sizes can be duplicated.

</details>

## Chapter 18

Try these after the [publisher ticket](../chapters/18-report-publish.md). Use the tag `chapter_18` in Anki.

A two-stage Bash pipeline prints a missing-file error and returns zero with pipefail off. Which observation explains both?

- A. The shell suppressed the diagnostic
- B. The reader failed and the sorter succeeded
- C. Zero proves both feeds were readable

<details><summary>Show answer</summary>

**B. The reader failed and the sorter succeeded**

- A. The message reached the terminal.
- B. The final stage supplied the pipeline status.
- C. A successful sorter can process a partial stream.

Takeaway: Read each stage’s status before deciding the job succeeded.

</details>

Immediately after the pipeline, which Bash value gives the status of each stage in order?

- A. $?
- B. $$
- C. ${PIPESTATUS[*]}

<details><summary>Show answer</summary>

**C. ${PIPESTATUS[*]}**

- A. This holds one overall status.
- B. This identifies the shell process.
- C. The array contains the stage results from left to right.

Takeaway: Inspect the array before another command replaces it.

</details>

With pipefail on, a missing input now returns 1, but the published file lost a rack. Which change protects the previous report?

- A. Write a staging file and rename it after success
- B. Send error messages to a log
- C. Append every run to the report

<details><summary>Show answer</summary>

**A. Write a staging file and rename it after success**

- A. A failed run can discard its draft and leave the published name alone.
- B. Moving diagnostics leaves output redirection unchanged.
- C. Appending mixes old and new inventories.

Takeaway: Check the status before replacing the published file.

</details>

Both feed files exist and have zero rows. Which outcome meets this inventory ticket?

- A. Fail because the files are empty
- B. Keep yesterday’s rack IDs
- C. Publish an empty list and return zero

<details><summary>Show answer</summary>

**C. Publish an empty list and return zero**

- A. The ticket accepts a readable empty feed.
- B. Stale IDs would describe a different run.
- C. Both reads succeeded and there are zero IDs to publish.

Takeaway: Test empty input separately from missing input.

</details>

## Chapter 19

[Replay the rack ticket](../chapters/19-git-handoff.md) or run `python3 review/quiz.py --topic chapter_19` from the guide root.

**HEAD has port 7, the index has port 12 and the working file has port 8. What does a plain git commit record for this file?**

- A. Port 8
- B. Port 12
- C. Port 7

<details><summary>Show answer</summary>

**B. Port 12**

- A. The latest edit still needs staging.
- B. The plain commit uses the index.
- C. HEAD holds the previous snapshot.

Takeaway: Read the index before approving a commit.

</details>

**Which command lists every filename currently staged for the next commit?**

- A. git diff --cached --name-only
- B. git diff --name-only
- C. git log -1 --oneline

<details><summary>Show answer</summary>

**A. git diff --cached --name-only**

- A. This compares the index with HEAD and prints changed paths.
- B. The ordinary diff shows working edits relative to the index.
- C. The log describes an existing commit.

Takeaway: Check the scope of the proposed change.

</details>

**A tracked note has a staged edit you want to keep on disk but exclude from the commit. Which command fits?**

- A. git add notes.txt
- B. git restore notes.txt
- C. git restore --staged notes.txt

<details><summary>Show answer</summary>

**C. git restore --staged notes.txt**

- A. Adding the path stages the current draft.
- B. Plain restore reads from the index and writes to disk.
- C. The staged form restores the index entry from HEAD and preserves the working edit.

Takeaway: Choose which copy to change before restoring a path.

</details>

**A new *.log rule hides fresh.log, but tracked.log remains staged. Why?**

- A. The rule only covers empty files.
- B. The index already contains tracked.log.
- C. The rule needs a commit before Git reads it.

<details><summary>Show answer</summary>

**B. The index already contains tracked.log.**

- A. The wildcard matches names regardless of file size.
- B. Ignore rules apply to untracked files. The staged path already has an index entry.
- C. Git already applied the working rule to fresh.log.

Takeaway: Use git ls-files to check whether a path is in the index.

</details>

**Which command restores the latest stash while keeping the saved entry available after success?**

- A. git stash apply
- B. git stash pop
- C. git stash list

<details><summary>Show answer</summary>

**A. git stash apply**

- A. Apply restores saved changes while retaining the entry.
- B. A successful pop drops the applied entry.
- C. List displays entries without applying them.

Takeaway: Use apply when you want to verify recovery first.

</details>

**After a normal single-parent commit, which command lists the paths changed by that commit?**

- A. git status --short
- B. git diff --cached --name-only
- C. git diff HEAD~1 HEAD --name-only

<details><summary>Show answer</summary>

**C. git diff HEAD~1 HEAD --name-only**

- A. Status reports current local changes.
- B. The cached diff compares the current index with HEAD.
- C. These two revisions compare the parent and the new commit.

Takeaway: Use two committed snapshots to audit a completed change.

</details>

## Chapter 20

[Open the backup ticket](../chapters/20-backup-triage.md) or run `python3 review/quiz.py --topic chapter_20` from the repository root.

**A gzip reader printed R07 port=8, then returned status 1 with unexpected end of file. Which action fits the ticket?**

- A. Publish the visible row
- B. Reject the incomplete stream and check another export
- C. Rename the file to a .txt extension

<details><summary>Show answer</summary>

**B. Reject the incomplete stream and check another export**

- A. A reader can emit bytes before detecting damage.
- B. The failed read means this copy needs replacement.
- C. A different name leaves the damaged bytes intact.

Takeaway: Check completion even when the output looks right.

</details>

**Which command checks a gzip stream without printing its decoded records?**

- A. gzip -t rack.gz
- B. cat rack.gz
- C. zcat rack.gz

<details><summary>Show answer</summary>

**A. gzip -t rack.gz**

- A. Test mode verifies the stream without emitting the records.
- B. cat sends compressed bytes to the terminal.
- C. zcat writes decompressed records to standard output.

Takeaway: Use test mode when you only need the integrity result.

</details>

**Two exports pass gzip -t. The approved R07 record is port 8. What distinguishes the correct version?**

- A. The shorter filename
- B. A second identical integrity test
- C. Compare the decoded rack and port with the approved record

<details><summary>Show answer</summary>

**C. Compare the decoded rack and port with the approved record**

- A. Names can be arbitrary.
- B. Both copies already passed that test.
- C. The rack and port identify the requested state.

Takeaway: An intact older copy can still describe the wrong change.

</details>

**Which search selects the exact line R07 port=8 and excludes R07 port=80?**

- A. zgrep 'port=8' racks.gz
- B. zgrep -Fx 'R07 port=8' racks.gz
- C. zgrep -n 'R07' racks.gz

<details><summary>Show answer</summary>

**B. zgrep -Fx 'R07 port=8' racks.gz**

- A. The shorter pattern also matches port 80.
- B. Fixed text plus whole-line matching excludes a trailing zero.
- C. Line numbers help locate hits but the rack alone matches both rows.

Takeaway: Match the entire record when the format is fixed.

</details>

**A job appends the same valid gzip member twice. What should GNU zcat display?**

- A. Two copies of the line
- B. Only the last copy
- C. Only the first copy

<details><summary>Show answer</summary>

**A. Two copies of the line**

- A. Both members are decoded in sequence.
- B. Appending preserves the earlier bytes.
- C. GNU zcat continues into the next complete member.

Takeaway: Count the records as well as checking stream integrity.

</details>

**Which approach keeps a previous report available if decompression fails halfway through?**

- A. Redirect straight into the report
- B. Append all decoded bytes to the report
- C. Decode into a draft and replace the report only on success

<details><summary>Show answer</summary>

**C. Decode into a draft and replace the report only on success**

- A. Redirection truncates the destination before completion.
- B. A partial append mixes two runs.
- C. A failed draft can be discarded while the previous report stays available.

Takeaway: Publish only after checking the reader status.

</details>

## Chapter 21

[Run the log shift](../chapters/21-log-shift.md) or use `python3 review/quiz.py --topic chapter_21` from the repository root.

**A process keeps app.log open. Rotation renames it to app.log.1 and creates a new app.log. Where does the next write through the original descriptor land?**

- A. The new app.log
- B. The renamed app.log.1
- C. Both files

🧠 Think: Which file did the process open?

<details><summary>Show answer</summary>

**B. The renamed app.log.1**

- A. Opening the replacement requires another lookup.
- B. The open reference follows the original file across the rename.
- C. One ordinary write through this descriptor has one destination.

📦 Key Idea: Renaming a file leaves existing descriptors attached to it.

</details>

**Which Linux observation identifies the file behind descriptor 3 in the current Bash shell?**

- A. The tail of app.log
- B. The shell’s working directory
- C. The target of /proc/$$/fd/3

🧠 Think: Which observation belongs to the running process?

<details><summary>Show answer</summary>

**C. The target of /proc/$$/fd/3**

- A. The tail shows recent text regardless of its writer.
- B. The working directory gives context for relative paths.
- C. The descriptor link identifies the open target.

📦 Key Idea: Inspect the process that owns the writer.

</details>

**Which pair from stat -L can identify the same live file across two paths?**

- A. Device number and inode number
- B. Filename and line count
- C. Size and owner

🧠 Think: An inode number is local to a filesystem.

<details><summary>Show answer</summary>

**A. Device number and inode number**

- A. The device identifies the filesystem and the inode identifies its record.
- B. Different files can share both values in separate directories.
- C. Many unrelated files have equal size and ownership.

📦 Key Idea: Follow the descriptor link before comparing identities.

</details>

**A shell descriptor points to app.log but has read-only access. The ready line must survive. Which Bash command repairs it for append?**

- A. exec 3>app.log
- B. exec 3>>app.log
- C. exec 3<app.log

🧠 Think: Which redirection keeps existing bytes?

<details><summary>Show answer</summary>

**B. exec 3>>app.log**

- A. A single output redirect truncates the log.
- B. Append mode opens for writing at the end.
- C. Input redirection leaves the descriptor read-only.

📦 Key Idea: Check the open mode as well as the path.

</details>

**An operator appended a test by filename. What best demonstrates that the collector itself recovered?**

- A. A current collector event through its reopened descriptor in the active log
- B. The active filename exists
- C. The collector has a process ID

🧠 Think: Who produced the evidence?

<details><summary>Show answer</summary>

**A. A current collector event through its reopened descriptor in the active log**

- A. This tests the writer and destination together.
- B. A replacement path can exist while the old file is open.
- C. A running process can still write to an archive.

📦 Key Idea: Verify the real output path with a fresh event.

</details>

**A file has no remaining directory names. A process can still read it through an open descriptor. What explains this?**

- A. The filename was automatically recreated
- B. Every deletion creates a backup
- C. The open reference keeps the file available

🧠 Think: Which reference still exists?

<details><summary>Show answer</summary>

**C. The open reference keeps the file available**

- A. The application can read without recreating a name.
- B. Removing a directory entry creates no backup.
- C. The open file persists until its last open reference closes.

📦 Key Idea: An empty listing alone cannot prove that storage has been released.

</details>

## First Shift

[Play the ticket](../games/first-shift/README.md) or run `python3 review/quiz.py --topic first_shift` in the repository root.

**You’re in the practice room. A plain ls shows two folders. Which command will also show the hidden .ticket file?**

- A. ls -A
- B. pwd
- C. cat ticket

🧠 Think: A dot at the start of a name matters.

<details><summary>Show answer</summary>

**A. ls -A**

- A. The listing includes dotfiles other than . and ..
- B. This prints your current location.
- C. The missing dot names a different file.

📦 Key Idea: Use ls -A when a directory looks incomplete.

</details>

**From the game room, which command reads the backup log inside Day Shift?**

- A. cat Day Shift/backup.log
- B. cat 'Day Shift/backup.log'
- C. cd 'Day Shift/backup.log'

🧠 Think: How many path arguments will Bash pass?

<details><summary>Show answer</summary>

**B. cat 'Day Shift/backup.log'**

- A. The space divides the path into two arguments.
- B. The quotes keep the full path together.
- C. The target is a file. cd needs a directory.

📦 Key Idea: Quote paths that contain spaces.

</details>

**A log contains ERROR drive missing and INFO ERROR alert sent. Which search selects only the first record?**

- A. grep 'ERROR' backup.log
- B. grep -n 'ERROR' backup.log
- C. grep '^ERROR ' backup.log

🧠 Think: Where must the label appear?

<details><summary>Show answer</summary>

**C. grep '^ERROR ' backup.log**

- A. Both lines contain the word.
- B. Line numbers leave both matches in place.
- C. The caret anchors the label to the beginning of the line.

📦 Key Idea: Search for the label in its expected position.

</details>

**A draft contains an extra alert. Which command replaces it with just the matching error records?**

- A. grep '^ERROR ' backup.log &gt; handoff.txt
- B. grep '^ERROR ' backup.log &gt;&gt; handoff.txt
- C. grep -c '^ERROR ' backup.log &gt; handoff.txt

🧠 Think: Do you want the old draft or the corrected lines?

<details><summary>Show answer</summary>

**A. grep '^ERROR ' backup.log &gt; handoff.txt**

- A. The redirect writes the replacement text.
- B. Appending leaves the mistake in place.
- C. The count alone drops the messages.

📦 Key Idea: Check the destination before replacing a draft.

</details>

**Two identical queue errors occur before the retry limit is reached. The ticket asks for every occurrence in order. What do you send?**

- A. One copy of each distinct message
- B. Both queue errors followed by the retry-limit line
- C. An alphabetical frequency table

🧠 Think: Does the reader need a timeline or a summary?

<details><summary>Show answer</summary>

**B. Both queue errors followed by the retry-limit line**

- A. Removing repeats loses an event.
- B. This preserves all three events and their order.
- C. The totals are useful but sorting loses chronology.

📦 Key Idea: Keep the original sequence for an incident timeline.

</details>

**The last log line says INFO retry queued. What can you tell your teammate?**

- A. The backup recovered
- B. The retry failed
- C. A retry was queued and its outcome still needs checking

🧠 Think: Which event did you actually observe?

<details><summary>Show answer</summary>

**C. A retry was queued and its outcome still needs checking**

- A. A successful completion has yet to be shown.
- B. There is no failure result for that retry either.
- C. The line records scheduling. Look for the later result of the same job.

📦 Key Idea: Tie your conclusion to the last confirmed event.

</details>

## Locked note

[Play the live ticket](../games/locked-note/README.md) or run `python3 review/quiz.py --topic locked_note --count 6` from the repository root. Assume an ordinary account with no extra privileges or ACLs.

You own rack and its note. A plain listing shows note, but cat fails. Rack is 400 and note is 400. What is missing?

A. Owner execute on note

B. Owner search on rack

C. Owner write on rack

🧠 Think: Which object does Linux have to cross first?

<details><summary>Check your answer</summary>

B. Owner search on rack

⚡ Why:

A. Executing a file would try to run it. Reading text needs file read.

B. Directory search lets Linux follow the name to the file.

C. Directory write is for changing entries. It won’t let you cross the directory by itself.

📦 Key Idea: Check the path before changing the file.

</details>

You own rack at mode 100 and rack/note at 400. Both have ordinary mode bits. Which request works?

A. Read rack/note by its exact path

B. List the names in rack

C. Create rack/new

🧠 Think: Do you already know the name?

<details><summary>Check your answer</summary>

A. Read rack/note by its exact path

⚡ Why:

A. Search on rack plus read on note is enough here.

B. Listing requires directory read.

C. Creating a name also requires directory write.

📦 Key Idea: Knowing a filename and discovering one are different operations.

</details>

The owner can now read the message. Rack is 700 and note is 400. How do you keep listing and search while removing the ability to change entries?

A. chmod u-w rack/note

B. chmod u-x rack

C. chmod u-w rack

🧠 Think: Where are the names stored?

<details><summary>Check your answer</summary>

C. chmod u-w rack

⚡ Why:

A. The note already lacks write. Its folder controls changes to names.

B. This prevents traversal and leaves write set.

C. Removing directory write leaves owner read and search, mode 500.

📦 Key Idea: Verify every permission the ticket asks you to limit.

</details>

You own rack at 500. You can inspect rack/note with stat, but the file is mode 000. What lets only you read it?

A. chmod u+r rack/note

B. chmod u+r rack

C. umask 077

🧠 Think: Which check succeeded already?

<details><summary>Check your answer</summary>

A. chmod u+r rack/note

⚡ Why:

A. This gives owner read on the existing file.

B. The folder already permits listing and traversal.

C. A mask affects creation. The note already exists.

📦 Key Idea: Seeing metadata and reading contents require different checks.

</details>

From the parent folder, which command shows the permissions of rack itself without listing its contents?

A. ls -l rack

B. ls -ld rack

C. cat rack/note

🧠 Think: Which flag treats the directory as the item to inspect?

<details><summary>Check your answer</summary>

B. ls -ld rack

⚡ Why:

A. This asks for details of the entries inside rack.

B. The d flag selects the directory itself and l shows the long format.

C. This attempts to read the note and prints no mode.

📦 Key Idea: Use ls -ld to inspect a directory along the path.

</details>

You own a directory at mode 400. Which symbolic change produces 500 while leaving group and others untouched?

A. chmod g+x rack

B. chmod u+w rack

C. chmod u+x rack

🧠 Think: Which digit changes by one?

<details><summary>Check your answer</summary>

C. chmod u+x rack

⚡ Why:

A. Group search changes the middle digit, producing 410.

B. Owner write adds two here, producing 600.

C. Owner search adds the missing one to the first digit.

📦 Key Idea: Read the owner, group and others digits separately.

</details>
