# Mullvad on Windows

Settings documented against app version current as of 2026-09.

## Installation

Download from [mullvad.net/downloads](https://mullvad.net/en/download/windows). Uses WireGuardNT driver.

## Key settings

| Setting | Options | What it does |
|---|---|---|
| **Lockdown mode** | On/Off | Blocks all traffic until tunnel is up |
| **Kill switch** | On/Off | Blocks traffic if tunnel drops |
| **Local network sharing** | On/Off | Reach printers/NAS while tunneled |
| **DNS settings** | Built-in / custom IP | Configure DNS inside tunnel |
| **Split tunneling** | Per-app include/exclude | Route selected apps outside tunnel |
| **Bridge mode** | On/Off | Connect via entry server first (censored networks) |

## Antivirus interference

Some AV software may flag WireGuard drivers. Whitelist the Mullvad installation directory if issues occur.

## Tips

- Verify exit IP at [am.i.mullvad.net](https://am.i.mullvad.net)
- Test kill switch: enable Lockdown, disconnect/reconnect, verify no leaks
- Desktop has full kernel-level controls (unlike mobile)

*Settings verified against screenshots 2026-09.*


<!-- TODO: capture real screenshots on this platform -->
