# 🦡 The Unofficial Mullvad Wiki

An independent, community-maintained guide to **Mullvad VPN** — its apps, features, protocols, policies, and the reasoning behind them.

> ⚠️ **Unofficial.** Not affiliated with Mullvad VPN AB. Official docs: [mullvad.net/en/help](https://mullvad.net/en/help).

## 📊 Wiki Status

Pages tagged by verification level:

- **✅** = Primary-source verified (links to official Mullvad blog/help)
- **✍️** = Drafted but unverified (needs primary link)
- **🚧** = Stub (placeholder)
- **⚠️** = Needs attention (suspected drift)

See the full [_status registry](_status) for details.

## What is Mullvad?

A Sweden-based VPN known for radical anonymity: **no email, no username, no password** — just a randomly generated 16-digit account number. Flat pricing of **€5/month** (no tiers, no discounts except ~10% for crypto), up to **5 devices**, and open-source clients.

| Feature | Page |
|---|---|
| Anonymous account creation, cash by mail | [[Getting-started/Creating-an-account]] |
| DAITA — anti-AI traffic analysis | [[Features/DAITA]] |
| Post-quantum tunnels | [[Features/Quantum-resistant-tunnels]] |
| Obfuscation toolbox for censored networks | [[Features/Obfuscation]] |
| No-logging policy & 2023 raid | [[Policies-and-trust/No-logging-policy]] |

## Where to Start

1. New to VPNs? → [[Getting-started/Creating-an-account]]
2. Setting up a phone? → [[Platforms/Android]] / [[Platforms/iOS]]
3. Behind a firewall? → [[Features/Obfuscation]]
4. Curious? → [[FAQ]] and [[Glossary]]

---
<sub>Content: CC BY-SA 4.0 · Unofficial wiki · Structure updated 2026-09</sub>


## Deployment Profiles
Ensure your connection matches your threat model using our standardized configurations:
* [[High-Censorship & DPI Evasion|profiles/high-censorship]]
* [[Multi-Hop & High Privacy|profiles/maximum-privacy]]
* [[Network-Wide Router Deployment (OpenWrt)|profiles/router-openwrt]]

Verify your active tunnel utilizing the [Verification Script](profiles/verification/verify_vpn.sh).
