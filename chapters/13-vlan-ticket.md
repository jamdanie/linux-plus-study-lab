# Chapter 13. The cable is up. Where did VLAN 20 go?

A rack collector stopped delivering inventory after a switch change. Its cable is seated and Linux reports carrier. Before replacing the cable, check whether the host and the switch agree about how the traffic travels across it.

| Keyword | What it means | Evidence to look for |
| --- | --- | --- |
| Virtual LAN (VLAN) | A logical Layer 2 broadcast domain | Which VLAN the two endpoints intend to use |
| 802.1Q tag | A field in an Ethernet frame carrying a VLAN identifier | The VLAN ID configured on the Linux interface and the tagged VLANs permitted on the switch link |
| Access port | A port that usually assigns ordinary untagged host traffic to one VLAN | The switch’s access VLAN and whether the host sends untagged frames |
| Trunk | A link that carries multiple VLANs | Allowed VLAN list and native or untagged VLAN behavior at both ends |
| Parent interface | The underlying interface carrying a Linux VLAN interface’s traffic | In the sample name inventory@ens3, ens3 is the parent |

A host can use an ordinary Ethernet interface on an access port. On a tagged trunk it can use a VLAN interface with a specific ID. Seeing carrier tells you the physical link is active. Matching the configured VLAN at both ends is a separate check. An interface name such as ens3.20 is a naming convention. Read its configured ID before drawing a conclusion.

[Trace the frame](../visual/vlan-frame.md) · [Inspect Linux](../labs/vlan-inspection.md) · [Compare both endpoints](../labs/vlan-audit.md) · [Book contents](../README.md)

[Review Chapter 13](../review/README.md#vlan-review) · [Terminal quiz](../review/README.md#terminal-quiz) `--topic chapter_13`
