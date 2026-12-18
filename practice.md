# Where to practice

**Playing [Locked note](games/locked-note/README.md)?** Run `id -u` first. A zero means you’re root and may skip the very check you want to see. Use your regular Ubuntu or WSL account for this one. If you only have a root shell, [predict the outcomes](visual/locked-note.md) and [score six decisions](review/README.md#locked-note) in your browser.

**For a first session, open the free Ubuntu playground.** Your commands run on a temporary Linux machine in the browser. Its free session lasts up to one hour and is then deleted. Copy any notes you want to keep before it expires. [Launch Killercoda Ubuntu](https://killercoda.com/playgrounds/scenario/ubuntu) · [Session rules](https://killercoda.com/faq/)

Try this in that terminal. The first listing should be empty. The second should show the words you wrote. Run the first line again whenever you want a fresh practice directory.

```bash
cd "$(mktemp -d)"
ls
printf '%s\n' 'Cable A goes to switch port 7' > cable-note.txt
cat cable-note.txt
```

**Another free browser option:** On JSLinux, choose an Alpine Linux **Console** and click its startup link. Try the four commands above. Alpine's utilities can support different options from Ubuntu's, so use Ubuntu for chapters that specify GNU utilities or Bash. [Launch JSLinux](https://bellard.org/jslinux/)

## Watch a command, then run it

| Free lesson | One thing to try while watching |
| --- | --- |
| [Learn Linux TV: The ps Command](https://www.learnlinux.tv/linux-essentials-the-ps-command/) | Pause when the process list appears. Start the timer in [Chapter 4](chapters/04-processes.md) and find its PID in your own terminal. |
| [Learn Linux TV: How to Use the ip Command in Linux](https://www.learnlinux.tv/how-to-use-the-ip-command-in-linux-a-beginners-guide/) | Pause at the interface listing. Run the display commands in [Chapter 5](chapters/05-interfaces.md) and identify loopback and the interface used by your default route. |

## If you like learning through games

Two paid Steam games have similar names. Pick by what you want to practice. The free browser labs are enough to do the command exercises in this guide.

| Steam game | What the developer describes | Pair it with Linux |
| --- | --- | --- |
| [Data Center](https://store.steampowered.com/app/4170200/) | Place servers and switches in racks, connect Ethernet cables, and watch colored traffic move through the layout. | Follow one cable and name both endpoints. Then inspect the server side of a virtual connection in Chapter 5. |
| [Data Center Simulator](https://store.steampowered.com/app/4535710/) | Work through technician scenarios with cable connections, component replacements, VLAN setup, and terminal commands with simulated output. | Try a network scenario, then reproduce the interface and route checks in Ubuntu. The store describes a simulated terminal and doesn't document full Bash support. |

For a short session, do one of these pairings. A screenshot of the layout explains where you connected the cable. A terminal capture explains what Linux could see from one end.

## Pick one activity for this session

| If you want to see… | Start here | Evidence to keep |
| --- | --- | --- |
| A physical fault | [Rack ticket, with a free diagram or optional Steam game](visual/rack-ticket.md) | Both cable endpoints and the layer you verified after the fix |
| A packet exchange | [Same-subnet ping in Packet Tracer](visual/packet-walk.md) | ARP request and ICMP reply from one simulated network |
| A branch move | [Free browser game and local Git graph](visual/branch-map.md) | Two branch labels and the file content at each one |
| A process disappear | [Live timer and process viewer](chapters/04-processes.md#watch-one-timer-in-a-process-viewer) | The PID and the observation after the timer exits |

[Back to the chapters](README.md)

## Play one round, then repeat it in Linux

| Start with | Do one thing | Check it in the guide |
| --- | --- | --- |
| [Data Center on Steam](https://store.steampowered.com/app/4170200/) (paid, optional) | Trace two servers to their first shared uplink. | [Predict whether a shared link can carry the load](visual/rack-capacity.md). The free diagram works too. |
| [CMD Challenge](https://cmdchallenge.com/) (browser puzzles) | Solve one shell prompt, then explain one option you chose. | [Follow the rows through a local pipeline](visual/pipeline-puzzle.md). |
| [explainshell](https://explainshell.com/) (visual command reference) | Inspect how a pipe separates two commands. | Run the same pipeline on three known inputs and compare the intermediate rows. |

For a single study session, start with the puzzle if you're learning command syntax or the rack if you're practicing a technician interview.

## Try a storage shift without buying a game

Start with the [two-disk rack diagram](visual/storage-map.md). Predict where a file goes if an expected mount disappears. Next [play the three-question terminal game](games/README.md), or use the [paper ticket](review/inode-ticket.md) on a phone. For a closer look at a partition editor, the [GParted manual](https://gparted.org/display-doc.php?name=help-manual) includes a labeled interface and graphical partition display. No partition changes are needed.

## Try a service ticket in the browser

Choose [Service Desk Shift](games/service-desk.md) to play directly on GitHub. Each round gives you evidence, a choice, and a scoring explanation. For a browser workspace focused on unit files, explore [systemd by example](https://systemd-by-example.com/). Compare the directives in one service example with the [offline enablement lab](labs/offline-enable.md). If you already play Data Center Simulator, pair one physical inspection with the [service diagram](visual/service-state.md) and label which observations came from which environment.

## Choose a container practice environment

| Your setup | First activity | What to keep |
| --- | --- | --- |
| Phone or browser only | [Play Container Shift](games/container-shift.md) using the linked evidence. | The original mapping and one correction for each replacement. |
| Linux terminal with Python 3 | [Read simulated Docker inspect captures](labs/container-inspect.md). | The two printed candidate mappings. |
| Docker-capable sandbox | [Run the real volume experiment](labs/container-volume.md). The [iximiuz Labs playground catalog](https://labs.iximiuz.com/playgrounds) lists browser environments; check the selected playground's access tier and installed tools. | Output showing which file survived replacement. |

For the visual route, compare [Docker's illustrated storage lesson](https://docs.docker.com/learn/content/keep-data-with-volumes-and-bind-mounts/) with the guide's [rack-to-container diagram](visual/container-layers.md).

## Watch a DNS change

Start with [How DNS Works](https://dnsimple.com/comics/how-dns-works/) and trace the query from client to resolver. Then use [Mess With DNS](https://messwithdns.net/) to add an A record under the practice subdomain the site assigns you. Use a lab label such as rack and the documentation address 192.0.2.10. Query the exact name shown using dig in your Linux practice environment and look at the site's request list. The address is for practicing lookups; there is no web service to visit. Repeating a query can hit a cache and produce no new authoritative request. Compare that with the [offline TTL clock](labs/dns-cache-clock.md).

## Practice a technician handoff

[Trace one cable and identify a Linux interface](visual/rack-handoff.md). Choose the free rack exercise or a paid Steam scenario. For a five-minute browser exercise, [move one field on the cron clock](visual/cron-clock.md) and predict when the next rack inventory should start.

## Practice a drive ticket

Start with [four bays on screen](visual/four-bays.md) if you have five minutes. For a portfolio sample, use the [hardware handoff](visual/drive-handoff.md) to pair a drawing or a paid Steam scenario with Linux evidence. The [mirror lab](labs/mirror-status.md) also works in a free Ubuntu terminal using ordinary text files.

## Watch memory change

[Start a small Python process](labs/memory-pulse.md) and measure what it uses. For a visual hardware exercise, [compare installed RAM with kernel-visible capacity](visual/memory-handoff.md) using a free sketch or an optional paid Steam simulation.

## Explore software dependencies

[Follow a dependency on Debian’s package site](visual/package-map.md), then [preview a transaction in Ubuntu](labs/package-preview.md). For a portfolio entry, [document the diagnostic tool used in a rack handoff](visual/software-handoff.md).

## Restore a cable record

Start with the [free backup timeline](visual/restore-calendar.md), then run the [GNU tar lab](labs/rack-restore-chain.md) in the Ubuntu playground. The [portfolio exercise](visual/restore-handoff.md) pairs a restore with a free rack drawing or a cable observed in the paid Steam simulator.

## Build a port report

Open the [Ubuntu playground](https://killercoda.com/playgrounds/scenario/ubuntu) and run the [six-port census](labs/port-census.md). For visual practice, [survey a rack](visual/port-survey-handoff.md) and compare what a cable observation establishes with what the inventory records.

## Follow the first hop

[Predict which gateway wins](visual/route-choice.md), then [query a Linux practice VM](labs/route-lookup.md). To document the result, [pair a Packet Tracer or Steam cabling observation with your terminal capture](visual/route-handoff.md).

## Trace a tagged frame

[Follow the access and trunk paths](visual/vlan-frame.md), then [compare the Linux and switch records](labs/vlan-audit.md). For a recruiter sample, [document the two cable endpoints](visual/vlan-handoff.md) using Packet Tracer, the optional paid simulator or the free diagram.

## Create a shift note with predictable access

[Cover the masked bits](visual/mask-board.md) on screen, then [compare three files in Bash](labs/mask-scope.md). For a portfolio exercise, [document a cable and inspect its note’s permissions](visual/mask-handoff.md).

## Play without installing a game

[Choose a free game](games/free-terminal-games.md) or [start the rack mystery on GitHub](games/missing-uplink/README.md). For real command practice, repeat the [three-filter experiment](labs/uplink-filter.md) in a browser terminal.

## Practice a broken shortcut

[Watch the target disappear](labs/report-copy.md) in a free terminal. Then [repair the shift report](games/broken-report/README.md) and keep your before-and-after scores.

## Verify a rack change

[Find one invisible byte](labs/invisible-byte.md) in the Ubuntu playground, then [pair a cable drawing or Steam observation with a checksum test](visual/checksum-handoff.md).

## A first round with no download

In a fresh Ubuntu terminal, [work through the command sheet](commands.md) down to the first grep example. Before you try it, count how many lines mention ERROR and how many begin with it. If you got two different numbers, you’ve found the trick in [First Shift](games/first-shift/README.md). For a phone-only round, [answer the six questions](review/README.md#first-shift).
