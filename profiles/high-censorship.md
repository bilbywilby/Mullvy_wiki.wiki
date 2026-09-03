# Profile 1: High‑Censorship & DPI Evasion
**Threat Model:** National censors, deep‑packet inspection, SNI filtering.

## Technical Matrix
| Feature | Value | Purpose |
|---|---|---|
| Transport | Shadowsocks / UDP‑over‑TCP | Wraps WireGuard inside TLS/TCP to dodge UDP blocks |
| Port | 443 / 80 | Blends with normal HTTPS/HTTP traffic |
| DAITA | Enabled | Pads packets & normalizes timing to resist AI/ML fingerprinting |
| API Access | Mullvad Bridges | Guarantees bootstrap when `api.mullvad.net` is blocked |
| Server IP Override | Pre‑populated static list | Bypasses DNS‑poison attacks during initial negotiation |
