# FAQ

Common questions about Mullvad VPN.

> **Disclaimer:** This is an unofficial, community-maintained wiki. For official support, see [mullvad.net/en/help](https://mullvad.net/en/help).

## Account

**Q: What if I lose my account number?**  
A: There is no recovery path — the 16-digit number *is* your credential. Store it in a password manager or on paper. Losing it means losing remaining time.

**Q: How many devices can I use?**  
A: 5 simultaneous connections per account.

**Q: Does Mullvad require email?**  
A: No. Ever. Anonymous signup with random 16-digit account number only.

## Billing

**Q: Is there auto-renewal?**  
A: No. Time is prepaid; accounts expire when time runs out.

**Q: Are there free trials?**  
A: No free trial, but crypto payments get ~10% discount. Some resellers exist with different terms.

**Q: What payment methods are accepted?**  
A: Credit card, PayPal, bank wire, cryptocurrency (BTC, XMR, Lightning), cash by mail to Gothenburg, Sweden.

## Technical

**Q: Which VPN protocol does Mullvad use?**  
A: WireGuard only. OpenVPN was removed on January 15, 2026.

**Q: Does Mullvad log my activity?**  
A: No. They operate a RAM-only, no-logging architecture. See [[Policies-and-trust/No-logging-policy]].

**Q: What is the default MTU setting?**  
A: 1380 (not 1420). Valid range: 1280–1420. See [[Advanced/MTU-tuning]].

**Q: Can I use Mullvad behind restrictive firewalls?**  
A: Yes. Obfuscation options include LWO, QUIC, Shadowsocks, and UDP-over-TCP. See [[Features/Obfuscation]].

## Privacy

**Q: What happened during the 2023 Swedish police raid?**  
A: On April 18, 2023, officers from NOA visited the Gothenburg office with a search warrant intending to seize customer data. None existed; they left empty-handed. See [[Policies-and-trust/No-logging-policy]].

**Q: What is DAITA?**  
A: Defense Against AI-guided Traffic Analysis. Adds cover traffic to hide patterns in encrypted tunnel traffic. See [[Features/DAITA]].

## See also
[[Glossary]] · [[Advanced/Troubleshooting]]
