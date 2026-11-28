# Hand off a memory upgrade ticket

Use the hardware-ticket view in the paid [Data Center Simulator](https://store.steampowered.com/app/4535710/) to practice recording the rack, component and symptom the simulation actually shows. For a free exercise, sketch a fictional server with two populated 4 GiB slots. Draw the proposed configuration after replacing one 4 GiB module with a compatible 8 GiB module. The proposed installed capacity is 12 GiB.

In a separate Linux practice terminal run `grep -E '^(MemTotal|MemAvailable):' /proc/meminfo`. Label those readings with the VM name or “practice VM.” Its output describes that environment. Verifying a real upgrade would require before-and-after measurements on the same server plus the hardware inventory.

For a portfolio page, place your drawing or simulation observation beside the terminal capture. Explain which measurement describes visible capacity, which estimates current headroom, and what evidence you would still need to close the upgrade ticket.
