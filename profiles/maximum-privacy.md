# Profile 2: Multi-Hop & High Privacy

**Threat Model:** Egress location correlation, local ISP metadata tracking, untrusted entry nodes.

## Technical Matrix

| Feature | Value | Purpose |
|---|---|---|
| Topology | WireGuard Multi-hop | Separates ingress identity from egress IP address |
| Ingress / Egress | Distinct Jurisdictions | Prevents single-jurisdiction legal sub-poenas |
| DNS | Strict Local Blockers | Filters telemetry, ads, and malicious domains via 10.64.0.1 |
| IPv6 | Enabled / Clamped | Prevents dual-stack IPv6 leakage on dual-stack local interfaces |
| Split Tunneling | Disabled | Guarantees all system traffic routes through WireGuard interfaces |

## Deployment Steps

1. Navigate to **Settings -> Multihop**.
2. Select an **Entry location** geographically close to your physical location.
3. Select an **Exit location** matching your target egress jurisdiction.
4. Enable **DNS Content Blockers** under **Settings -> DNS settings**.
