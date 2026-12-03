# Where does the tag appear?

Follow one frame from each host. These two switch ports belong to the same example switch. VLAN 20 is tagged on the trunk in this exercise.

```mermaid
flowchart TD
 A["Office PC"] -->|"untagged"| B["Access port · VLAN 20"]
 C["Linux inventory interface · ID 20"] --> D["Parent ens3"]
 D -->|"tag 20"| E["Trunk · allows 10 and 20"]
 B --> F["Switch VLAN 20"]
 E --> F
```

Cover the trunk’s allowed list. Predict what happens to the Linux frame if the list changes to 10 and 30. Does the office PC’s access-port assignment change too?

<details><summary>Check the paths</summary>

The trunk no longer permits the tagged VLAN 20 frame. The separate access port still assigns its untagged PC traffic to VLAN 20. A lit link on the trunk is consistent with this fault. Check which traffic is affected before replacing hardware.

</details>

[Compare three rack records](../labs/vlan-audit.md)
