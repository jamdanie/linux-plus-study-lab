# Chapter 12. Which gateway gets the inventory report?

A Linux host sends reports to 198.51.100.140. Two gateways advertise paths into that address range. Before tracing cables, predict which gateway the host will use.

| Term | Meaning | How it helps on a ticket |
| --- | --- | --- |
| Prefix | A network address and the number of leading bits that identify the network | A /25 describes a smaller range than a /24 |
| Next hop | The router to which the host sends the packet on this leg | Read the address after `via` |
| Connected route | A destination range reachable directly on an interface | Look for a device and link scope on the example Ethernet host |
| Default route | The /0 route that matches every IPv4 address | Use it when no more specific route matches |
| Metric | A preference among otherwise comparable routes | A lower metric can break a tie between equally specific routes |

For this chapter, assume ordinary unicast routes in one routing table. First keep the routes that match the destination. Then choose the longest matching prefix. A more specific route can win even when its metric is larger. Linux systems with policy routing can select different tables based on rules.

[Predict the gateway](../visual/route-choice.md) · [Ask the kernel](../labs/route-lookup.md) · [Play the routing tickets](../games/route-choice.md) · [Table of contents](../README.md)

[Review Chapter 12](../review/README.md#route-choice-review) · [Terminal quiz](../review/README.md#terminal-quiz) `--topic chapter_12`
