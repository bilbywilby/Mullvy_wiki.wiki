# Profile 3: Low‑Latency & Local Infrastructure Co‑existence
**Threat Model:** Mixed environments needing local device access (NAS, SSH) while routing external traffic.

## Technical Matrix
| Feature | Value | Purpose |
|---|---|---|
| Local Network Sharing | Enabled | Injects routing for 192.168.x.x, 10.x.x.x subnets |
| Split Tunneling | Selective Application Bypass | Excludes local apps from VPN tunnel |
| WireGuard MTU | 1280 – 1360 | Prevents fragmentation on cellular/NAT |
| Transport | Automatic (UDP WireGuard) | Lowest framing overhead |
