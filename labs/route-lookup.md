# Ask Linux where a packet would go

Open a [free Ubuntu terminal](https://killercoda.com/playgrounds/scenario/ubuntu). These read-only commands use iproute2. A route lookup asks the kernel for a decision without sending a probe to the destination.

```bash
ip -4 route show
ip -4 route get 203.0.113.9
ip -4 route get 127.0.0.1
```

In the first lookup, record the interface after dev, the gateway after via if present, and the selected source after src if shown. A VM with a default route may choose it for the documentation address. A disconnected VM can report that the network is unreachable. The loopback lookup normally reports a local route through lo.

A route listing and a lookup answer different questions. The listing displays entries in the selected table. The lookup resolves one destination using the kernel’s routing rules. A successful lookup alone leaves remote delivery untested.

No terminal? Read the [sample routes](../fixtures/route-choice/main.txt). For 192.0.2.20, identify the directly connected /24 and eth0. The example has no gateway on that path.

[ip route manual](https://man7.org/linux/man-pages/man8/ip-route.8.html)
