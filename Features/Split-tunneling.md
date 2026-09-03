# Split tunneling

Route selected apps **outside** the tunnel while everything else goes through Mullvad (or vice versa, depending on platform semantics).

## Platform support

| Platform | Support | Notes |
|---|---|---|
| Android | ✅ | Per-app include/exclude list in app settings |
| iOS | ✅ | Via NetworkExtension framework |
| Windows | ✅ | Full per-app control |
| macOS | ✅ | Per-app include/exclude |
| Linux | ⚠️ | Varies by distro; some have partial support |

## Typical use cases

- Banking apps that dislike VPNs
- Games requiring direct connections
- Local devices (NAS, printers) that need LAN access
- Regional apps (streaming) you want to exclude

## Caveats

1. **Split-tunneled traffic reveals your real IP** — this is intentional but deliberate
2. **DNS may still leak** for split apps; verify with leak tests
3. **Lockdown mode conflicts** with split tunneling (blocks split apps too)
4. **Android Lockdown + split = incompatibility** (tested limitation)

## Testing your setup

1. Enable split tunneling for app X
2. Run [ipinfo.io](https://ipinfo.io) with app X open
3. Should see your real ISP IP (not Mullvad)
4. Test other apps — should see Mullvad exit IP

## See also
[[Features/Kill-switch-and-lockdown]] · [[Advanced/Troubleshooting]]
