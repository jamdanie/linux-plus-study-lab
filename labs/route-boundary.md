# Move one address across the boundary

Run this Python 3 block in a terminal. It uses the standard library and sends no traffic.

```bash
python3 - <<'PY'
from ipaddress import ip_address, ip_network

routes = [("0.0.0.0/0", ".1"), ("198.51.100.0/24", ".2"),
          ("198.51.100.128/25", ".3")]
for suffix in (126, 127, 128, 129):
    address = ip_address(f"198.51.100.{suffix}")
    matches = [(ip_network(prefix), gateway) for prefix, gateway in routes
               if address in ip_network(prefix)]
    prefix, gateway = max(matches, key=lambda item: item[0].prefixlen)
    print(address, prefix, gateway)
PY
```

Read the final column as the last octet of the example gateway. Expect .2 twice, then .3 twice. The program checks prefix membership only. The boundary addresses are useful for the arithmetic even when they are reserved within a subnet. For a real host decision use [ip route get](route-lookup.md).

Try replacing /25 with 198.51.100.128/26 in the route list and comparing suffixes 190 and 193. Only 190 falls inside the smaller prefix.
