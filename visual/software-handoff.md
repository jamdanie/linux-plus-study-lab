# Document the diagnostic tool in a rack ticket

Choose a ticket in the optional paid [Data Center Simulator](https://store.steampowered.com/app/4535710/). Record the component and diagnostic action you actually see. For the free route, use the guide’s [rack ticket](rack-ticket.md).

On a separate Ubuntu VM, run `command -v lsblk`, then `dpkg-query -L util-linux | grep '/lsblk$'`. The package listing gives the recorded path. Search that exact path with `dpkg-query -S` and record the returned package name. On merged-directory systems the shell and package database can show different spellings for the same executable.

For a recruiter-facing note, pair the observed rack symptom with a VM capture showing the diagnostic command and its package owner. Label each environment. Explain what lsblk can show about Linux block devices and which enclosure or physical bay details would require separate evidence. [Disk inspection lab](../labs/disk-tree.md)
