# Profile 1: High-Censorship & DPI Evasion

**Threat Model:** National censors, Deep Packet Inspection (DPI), SNI filtering, UDP rate-limiting/blocking.

## Technical Matrix

| Feature | Value | Purpose |
|---|---|---|
| Transport | Shadowsocks / UDP-over-TCP | Bypasses direct UDP blocks and protocol identification |
| Port | 443 / 80 | Blends traffic with standard TLS/HTTP egress |
| DAITA | Enabled | Obfuscates packet size distribution and timing to resist ML traffic analysis |
| API Access | Mullvad Bridges | Bypasses direct API domain blocking during server listing fetching |
| MTU Clamping | 1280 - 1380 bytes | Prevents fragmentation drop on strict ISP gateways |

## Deployment Steps

1. Navigate to **Settings -> Anti-censorship**.
2. Select **Shadowsocks** or **UDP-over-TCP** as the active transport method.
3. Set port selection to **Custom -> 443**.
4. Enable **DAITA** under **Settings -> DAITA**.
5. Set **API Access** method to **Mullvad Bridges**.
