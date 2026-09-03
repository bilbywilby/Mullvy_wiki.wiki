# 🦡 Mullvad Wiki (Unofficial)

> **This is an independent, community-maintained reference — not affiliated with,
> endorsed by, or operated by Mullvad VPN AB.** For official documentation and
> support, go to [mullvad.net/help](https://mullvad.net/en/help).

This wiki documents Mullvad VPN's apps, features, protocols, and policies in one
organized place. Mullvad's own help content is accurate but scattered across blog
posts and per-page docs — this project's goal is a single, cross-linked reference
with an honest accounting of what's actually been verified.

---

## ⚠️ Read this before trusting anything here

Every page on this wiki is in one of three states. Check the **[[_status]]**
registry for the current breakdown before citing anything from here as fact.

| Marker | Meaning |
|---|---|
| ✅ | Verified against a primary source, with a link and a `Last verified:` date |
| ✍️ | Drafted, not yet independently verified |
| 🚧 | Stub — placeholder only, little or no real content yet |

As of this writing, **almost everything below is a 🚧 stub.** This wiki is under
active construction. Treat page content as a skeleton to be filled in, not as
settled fact — and if you find a claim without a source link, assume it hasn't
been checked yet.

---

## Where to start

**New to Mullvad or VPNs in general?**
→ [[Getting-started/Creating-an-account]] · [[Getting-started/Payment-options]] · [[Getting-started/Installing-the-app]]

**Setting up on a specific device?**
→ [[Platforms/Android]] · [[Platforms/iOS]] · [[Platforms/Windows]] · [[Platforms/macOS]] · [[Platforms/Linux]]

**Want to understand a specific feature?**
→ [[Features/WireGuard]] · [[Features/Multihop]] · [[Features/DAITA]] ·
[[Features/Obfuscation]] · [[Features/DNS-and-content-blockers]] ·
[[Features/Kill-switch-and-lockdown]] · [[Features/Split-tunneling]]

**Troubleshooting or going deeper technically?**
→ [[Advanced/CLI-reference]] · [[Advanced/MTU-tuning]] · [[Advanced/Troubleshooting]]

**Evaluating whether to trust Mullvad with your traffic?**
→ [[Trust/No-logging-policy]] · [[Trust/Audits]] · [[Trust/Primary-sources]]

**Quick answers or terminology?**
→ [[FAQ]] · [[Glossary]]

---

## Full page index

### 🚀 Getting started
- [[Getting-started/Creating-an-account]]
- [[Getting-started/Payment-options]]
- [[Getting-started/Installing-the-app]]

### 📱 Platforms
- [[Platforms/Android]]
- [[Platforms/iOS]]
- [[Platforms/Windows]]
- [[Platforms/macOS]]
- [[Platforms/Linux]]

### ⚙️ Features
- [[Features/WireGuard]]
- [[Features/Multihop]]
- [[Features/DAITA]]
- [[Features/Obfuscation]]
- [[Features/DNS-and-content-blockers]]
- [[Features/Kill-switch-and-lockdown]]
- [[Features/Split-tunneling]]

### 🔧 Advanced
- [[Advanced/CLI-reference]]
- [[Advanced/MTU-tuning]]
- [[Advanced/Troubleshooting]]

### 📜 Trust & policy
- [[Trust/No-logging-policy]]
- [[Trust/Audits]] — ⚠️ *currently flagged: contains unverified claims, see the page banner*
- [[Trust/Primary-sources]]

### ℹ️ Reference
- [[FAQ]]
- [[Glossary]]
- [[Contributing]]
- [[_status]] — page-by-page verification tracker

---

## Contributing

Short version: **paraphrase official docs, never copy them verbatim; every
factual claim needs a source link and a `Last verified: YYYY-MM` date before it
can be marked ✅.** Full rules in [[Contributing]].

This repo also ships a link checker (`_check_links.py`) that catches dangling
`[[wiki-links]]` and flags stale `Last verified:` dates over 18 months old — run
it before committing changes.

---

<p align="center"><sub>
Unofficial project · Content licensed CC BY-SA 4.0 unless noted otherwise ·
Not affiliated with Mullvad VPN AB
</sub></p>