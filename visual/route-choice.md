# Follow a report through the first hop

This fictional host and its gateways share one Ethernet segment. The labels show which destination ranges the host sends to each gateway.

```mermaid
flowchart TD
 H["Inventory host .10"] --> S["Rack switch"]
 S --> A["Gateway .1 · default"]
 S --> B["Gateway .2 · 198.51.100.0/24"]
 S --> C["Gateway .3 · 198.51.100.128/25"]
```

Read the [route table](../fixtures/route-choice/main.txt). The /24 covers last octets 0 through 255. The upper /25 covers 128 through 255. Guess the next hop for .126 and .140 within 198.51.100.0/24, then for 203.0.113.9.

<details><summary>Trace each answer</summary>

.126 matches the /24 and default. Gateway 192.0.2.2 wins. The .140 destination also matches the /25, so it goes to 192.0.2.3 even though that route has metric 200. The third address falls outside both specific prefixes and uses 192.0.2.1.

</details>

To replay, move the destination from .130 to .125. Point to the exact prefix boundary where the decision changes.
