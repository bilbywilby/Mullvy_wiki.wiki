# WireGuard config files and routers

For devices unable to run the official Mullvad app (e.g., GL.iNet, OPNsense, OpenWrt), standard WireGuard configuration files must be generated from the account settings page.

## Generating Configs
1. Authenticate on mullvad.net using the 16-digit account number.
2. Navigate to **WireGuard config generator**.
3. Select the target location, DNS content-blocking preferences, and port configurations.
4. Download the `.conf` file.

## Architectural Requirements
- **Slot Limits:** WireGuard configurations consume key pairs bound to the account limit (up to 5 devices).
- **Firewall Rules:** Router deployments require manual kill-switch firewall rules to prevent unencrypted traffic leaks during tunnel drops.
