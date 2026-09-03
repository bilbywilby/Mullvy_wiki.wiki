# Troubleshooting connectivity

## Quick Troubleshooting Matrix
| Symptom | Probable Cause | Fix |
|---|---|---|
| Stuck on "Connecting..." | WireGuard UDP blocked | Set Obfuscation to **UDP-over-TCP (443)** or **QUIC** |
| Connected, but no internet | MTU fragmentation | Lower MTU from 1380 to 1280 |
| Webpages fail to resolve | Local DNS conflict | Revert to default Mullvad DNS |
| Local devices unreachable | Local network isolation | Enable **Local network sharing** |

## Diagnostic Tools
- Verify public IP and leakage: `https://am.i.mullvad.net`
- Verify DNS leak protection: `https://dnsleaktest.com`
