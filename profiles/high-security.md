# Profile 2: High‑Security & Threat Mitigation
**Threat Model:** Hostile networks (public Wi‑Fi, shared cellular), side‑channel interception.

## Technical Matrix
| Feature | Value | Purpose |
|---|---|---|
| Routing Topology | Multihop | Jurisdiction hopping for added anonymity |
| Post‑Quantum Crypto | Kyber (enabled) | Quantum‑resistant key exchange |
| System VPN Profile | Always‑on + Lockdown | OS kills non‑tunneled traffic if tunnel drops |
| DNS Server | Custom Encrypted + Blockers | DoH/DoT with ad, tracker, malware filtering |
| IPv6 Leak Protection | Active Tunneling or Disabled | Prevents IPv6 bypass leaks |
