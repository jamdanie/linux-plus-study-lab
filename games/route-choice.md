# Route desk

Use the [training table](../fixtures/route-choice/main.txt). Score one point for each decision and one for naming the clue.

1. A report goes to 198.51.100.150. A technician chooses the /24 because its metric is lower. Which gateway should the host use?
2. A report goes to 192.0.2.60. Does its Ethernet frame need the default gateway on the first leg?
3. A route lookup returns a gateway and interface. Can you close a ticket claiming that the remote application received the report?

<details><summary>Check the shift</summary>

1. Use 192.0.2.3. The destination belongs to the upper /25, which is more specific than the /24.
2. Use the connected route on eth0. On this example LAN the sender resolves the destination host’s link-layer address directly.
3. Keep the ticket open until you have delivery evidence, such as a matching receipt at the application. The lookup establishes the local forwarding decision.

</details>

[Move the prefix boundary in a terminal](../labs/route-boundary.md)
