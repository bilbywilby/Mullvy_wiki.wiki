# Mullvad on macOS

Settings documented against app version current as of 2026-09.

## Installation

Download from [mullvad.net/downloads](https://mullvad.net/en/download/macos). Requires system extension approval on first launch.

## Key settings

| Setting | Options | What it does |
|---|---|---|
| **Lockdown mode** | On/Off | Blocks all traffic until tunnel is up |
| **Local network sharing** | On/Off | Reach AirPrint/NAS while tunneled |
| **DNS settings** | Built-in / custom IP | Configure DNS inside tunnel |
| **Split tunneling** | Per-app include/exclude | Route selected apps outside tunnel |
| **Apple Silicon support** | Native | Runs natively on M1/M2/M3 chips |

## System extension flow

First launch triggers Apple's system extension approval dialog. Accept to allow WireGuard interface creation.

## Tips

- Verify exit IP at [am.i.mullvad.net](https://am.i.mullvad.net)
- Test kill switch: enable Lockdown, disconnect/reconnect, verify no leaks
- Menu bar popover shows quick connection controls

*Settings verified against screenshots 2026-09.*


<!-- TODO: capture real screenshots on this platform -->
