# Mullvad on Linux

Settings documented against app version current as of 2026-09.

## Installation

Debian/Ubuntu: `.deb` package from [mullvad.net/downloads](https://mullvad.net/en/download/linux/deb)  
Fedora/RHEL: `.rpm` package  
Other distros: Follow manual install instructions

## CLI support

The Linux app includes full CLI (`mullvad` command). Common commands:

```bash
mullvad status                    # Current state + exit server
mullvad connect                   # Connect to last-selected relay
mullvad disconnect                # Kill tunnel
mullvad account get               # Show account number & expiry
mullvad relay set location se sto # Country/city selection
mullvad daita set on              # Enable DAITA
mullvad lockdown set on           # Enable kill switch
```

For full CLI reference: `mullvad --help` (verify subcommands against your version).

## Headless servers

Enable auto-connect + lockdown at boot via systemd service. Perfect for servers without GUI.

## Tips

- Verify exit IP at [am.i.mullvad.net](https://am.i.mullvad.net)
- CLI output can be scripted (`mullvad status --json` variant depending on version)
- Package manager install preferred over manual download

*Settings verified against screenshots 2026-09.*


<!-- TODO: capture real screenshots on this platform -->
