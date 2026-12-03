# Read the actual VLAN ID

In an Ubuntu terminal with iproute2, run:

```bash
ip -br link
ip -d link show type vlan
```

The first listing gives a short interface overview. The second requests details for VLAN interfaces. A sandbox may print nothing for the second command. That means no matching VLAN device was listed in this network namespace. Its host or upstream switch can still use VLANs.

**Read a sample.** An abbreviated training capture shows `inventory@ens3` on the device line and `vlan protocol 802.1Q id 20` below it. Write down the logical name, parent and actual tag. The answers are inventory, ens3 and 20. Neither line identifies the physical switch port. Use the cable record for that.

For a second round, imagine the device name changes to inventory99 and the detail line stays the same. Which ID should the technician compare with the switch? Use 20, the configured value.

[ip link manual](https://man7.org/linux/man-pages/man8/ip-link.8.html) · [Frame diagram](../visual/vlan-frame.md)
