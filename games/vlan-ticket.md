# Take the VLAN shift

Earn a point for the decision and another for naming the evidence behind it.

1. The host has carrier and sends tag 20. The switch trunk permits 10 and 30. Which check would you raise with the switch owner?
2. A PC sends ordinary untagged frames to an access port assigned to VLAN 20. Must you add a Linux VLAN 20 interface to make that access-port design work?
3. The ticket says ens3.20 is configured for VLAN 20. The detailed link output shows id 30. Which value belongs in the handoff?

<details><summary>Score your shift</summary>

1. Confirm the intended VLAN and whether 20 belongs on the trunk’s allowed list. Replacing a cable does not change that list.
2. No. The switch assigns ordinary untagged ingress traffic on that access port to VLAN 20.
3. Record the observed ID 30, the interface name and the expected ID 20. The mismatch gives the owner a specific configuration to investigate.

</details>

[Try the visual round](../visual/vlan-frame.md) · [Run the record comparison](../labs/vlan-audit.md)
