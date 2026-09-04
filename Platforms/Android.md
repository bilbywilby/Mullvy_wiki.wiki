# Mullvad on Android

> Documented directly from device screenshots, app version **2026.9-beta1**.
> Menu paths and defaults may shift in later releases — if something here
> doesn't match your version, note the version you're seeing and update this
> page rather than assuming it's wrong.

## Main screen

Shows connection status, current location (e.g. `USA, New York, NY`), and —
when Multihop is active — the entry server it's routed through underneath
(`via USA, San Jose, CA`). Server hostnames follow a
`<country>-<city>-wg-<number>` pattern (e.g. `us-nyc-wg-504`).

When connected, a row of feature badges shows what's active for that session
— for example `DAITA`, `Quantum resistance`, `Multihop`, `Local network
sharing`, plus a "+N more" overflow. Tapping **Switch location** opens the
server picker; the circular arrow next to it reconnects using a new relay
within the same constraints.

## Settings menu

Top-level settings list, in order:

- **DAITA** — on/off, shows current state inline (e.g. "On")
- **Multihop** — shows current mode inline (e.g. "Always")
- **VPN settings** — the bulk of tunnel configuration (below)
- **Split tunneling**
- **API access**
- **Appearance**
- **Notifications**
- **App info** — shows installed version
- **Report a problem**
- **Privacy policy**

## VPN settings

![Full VPN settings list](assets/img/android-05-vpn-settings.png)

| Setting | Behavior |
|---|---|
| **Auto-connect & Lockdown mode** | Guided setup via Android system VPN settings — see walkthrough below |

## What's new in 2026.9-beta1 (release notes shown in-app)

- Made the globe interactive, with support for pan, pinch-to-zoom, and fling
- Added new multihop setting, "when needed", that automatically multihops if required
- Improved search in Select location
- Filters are split into entry and exit filters

## API access

How the **app itself talks to Mullvad's API** (login, fetching server lists) when the API servers are blocked — distinct from the tunnel's anti-censorship transport selection.

| Method | What it does |
|---|---|
| **Auto-connect & Lockdown mode** | Guided setup via Android system VPN settings — see walkthrough below |
| **Direct** | Ordinary direct connection to the API |
| **Mullvad Bridges** | Routes API requests through Mullvad's own bridge infrastructure |
| **Encrypted DNS proxy** | Proxy address retrieved from a DoH server (Quad9 or Cloudflare); uses your non-VPN IP if the VPN is off |

Each method screen has **Enable method**, **Test method** (pass/fail "API reachable"), and **Use method** buttons. Custom methods via **Add** (Shadowsocks: Name, Server, Port, optional Password, Cipher).

## Split tunneling

Apps that bypass the tunnel. Warnings: split apps get no Internet under Lockdown mode, and *"Always keep in mind that split tunneling is a privacy risk."*

Controls: **Enable** toggle, **Show system apps** toggle (off by default), searchable app list with `+` buttons.

## Local network sharing

Private IP ranges that bypass the tunnel when enabled: `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`, `169.254.0.0/16`, `fe80::/10`, `fc00::/7`.

Incompatible with Lockdown mode; can make the device visible to others on the local network.

## App icon disguise

Changes the launcher icon and title. Disguises: **Mullvad VPN** (default), **Whack-a-mole**, **Ninja Mole**, **Weather**, **Notes**, **Browser**.

## Report a problem

Log file is anonymised and sent over an encrypted channel. Optional email, message body, unchecked "Include my account token" checkbox, and a **View app logs** preview button.

## Interface

![VPN Settings with In-tunnel IPv6](../assets/img/android-in-tunnel-ipv6.png)
![Anti-censorship Transport Selection](../assets/img/android-obfuscation.png)
![Device IP Version](../assets/img/android-device-ip-version.png)
![MTU Dialog](../assets/img/android-mtu-dialog.png)
![DNS Custom Server Validation](../assets/img/android-dns-add-server.png)

## Advanced Screens

![WireGuard Port Picker](../assets/img/android-wireguard-port.png)
![WireGuard Port Valid Ranges](../assets/img/android-wireguard-port-ranges.png)
![Shadowsocks Server Range Warning](../assets/img/android-shadowsocks-ports.png)
![UDP-over-TCP Fixed Ports](../assets/img/android-udp-over-tcp.png)
![Quantum-Resistant Tunnels Overhead](../assets/img/android-quantum-resistant.png)

## What's new in 2026.9-beta1 (release notes shown in-app)

- Made the globe interactive, with support for pan, pinch-to-zoom, and fling
- Added new multihop setting, "when needed", that will automatically
  multihop if required (this is the mode documented above)
- Improved search in Select location
- Filters are split into entry and exit filters

## API access

A distinct mechanism from the VPN tunnel's own Anti-censorship transport
selection — this one covers how the **app itself talks to Mullvad's API**
(login, fetching server lists) when the VPN isn't connected or when API
servers specifically are blocked, separately from your actual VPN traffic.
In-app description: *"Manage and add custom methods to access the Mullvad
API... On some networks, where various types of censorship are being used,
the API servers might not be directly reachable. This feature allows you to
circumvent that censorship by adding custom ways to access the API via
proxies and similar methods."*

Built-in methods, each independently toggleable and testable:

| Method | What it does |
|---|---|
| **Direct** | Ordinary direct connection to the API |
| **Mullvad Bridges** | Routes API requests through Mullvad's own bridge infrastructure |
| **Encrypted DNS proxy** | *"the app will communicate with our Mullvad API through a proxy address. It does this by retrieving an address from a DNS over HTTPS (DoH) server and then using that to reach our API servers. If you are not connected to our VPN, then the Encrypted DNS proxy will use your own non-VPN IP when connecting. The DoH servers are hosted by one of the following providers: Quad9 or Cloudflare."* |

Each method screen has **Enable method**, **Test method** (returns an "API
reachable" pass/fail result), and **Use method** buttons. A custom method
can also be added via the **Add** button — the form shown offers Shadowsocks
as a type, with fields for Name, Server, Port, optional Password, and
Cipher (default "none").

## Split tunneling

In-app description: *"Lets you select apps that should access the Internet
directly without going through the VPN tunnel."* Two warnings shown
directly in the UI: *"If 'Block connections without VPN' is enabled, split
apps will not have Internet."* and *"Always keep in mind that split
tunneling is a privacy risk."*

Controls: an **Enable** toggle, a **Show system apps** toggle (off by
default, hiding OS-level packages from the list), then a searchable list of
installed apps each with a `+` button to add them to the split-tunnel
exclusion list.

## Local network sharing (detail)

Beyond the toggle described in the VPN settings table above, the screen
includes an expandable **"How it works"** section:

*"The app allows local multicast and broadcast network traffic, as well as
traffic to and from private IP ranges, to bypass the VPN tunnel."*

Private IP ranges explicitly listed as bypassing the tunnel when this is
enabled:
```
10.0.0.0/8
172.16.0.0/12
192.168.0.0/16
169.254.0.0/16
fe80::/10
fc00::/7
```

The setting screen also repeats the anonymity warning: enabling this on
public or untrusted networks can make the device visible to others on that
network, and it's incompatible with "Block connections without VPN"
(Lockdown mode).

## App icon disguise

Under app settings — lets you change the app's launcher icon and title
without affecting notification icons. In-app warning: *"The app will close
automatically and needs to be manually opened again after selecting a new
icon and title... If the icon and title is still not changed after the app
has closed, please try restarting the device."*

Preset disguises shown: **Mullvad VPN** (default), **Whack-a-mole**, **Ninja
Mole**, **Weather**, **Notes**, **Browser** — each swaps both the icon and
the displayed app name on the home screen.

## Notifications

Single setting: **Show location in notification** (toggle). A **Notification
settings** button links out to Android's own system notification settings
for the app.

## Report a problem

In-app description: *"To help you more effectively, your app's log file
will be attached to this message. Your data will remain secure and private,
as it is anonymised before being sent over an encrypted channel."*

Fields: optional email, a message body (placeholder text requests English or
Swedish and the country you're connecting from), and a checkbox — *"Include
my account token for faster help with payment or account related issues"*
(unchecked by default). A **View app logs** button lets you inspect what
would be sent before hitting **Send**.

## System VPN profile management

Reached via Android's own system VPN settings (not the Mullvad app directly)
— tapping the Mullvad VPN entry there shows: installed **Version**
(matches the in-app version), **Always-on VPN** and **Block connections
without VPN** toggles (the same underlying Android settings referenced in
the Auto-connect & Lockdown walkthrough above), and a **Forget VPN** option
that removes the VPN profile from the system.

## Additional screenshots

Supporting detail views not embedded inline above — info popups, port-entry
dialogs, and the custom API-access method form.

![In-tunnel IPv6 info popup](assets/img/android-11-vpn-settings-ipv6-info.png)
*"When this feature is enabled, IPv6 can be used alongside IPv4 in the VPN tunnel."*

![WireGuard port list](assets/img/android-13-wireguard-port-list.png)
![WireGuard custom port dialog](assets/img/android-14-wireguard-port-dialog.png)
*Valid ranges: 53, 123, 4000-33433, 33565-51820, 52001-60000.*

![Shadowsocks custom port dialog](assets/img/android-15-shadowsocks-port-dialog.png)
*Full range 0-65535 accepted, but only 51900-51949 works on every server.*

![UDP-over-TCP port list](assets/img/android-16-udp-over-tcp-port-list.png)
*Fixed choices: Automatic, 80, 443, 5001.*

![Quantum-resistant tunnel info popup](assets/img/android-17-quantum-resistant-info.png)
*Explains the ~500 kiB per-tunnel-setup cost.*

![Device IP version info popup](assets/img/android-18-device-ip-version-info.png)

![MTU dialog](assets/img/android-19-mtu-dialog.png)
*Valid range 1280-1420; the settings row itself only ever shows "Value: Default", never a number.*

![Server IP override import options](assets/img/android-21-server-ip-override-import.png)
*File or pasted-text import.*

![API access info popup](assets/img/android-26-api-access-info.png)
*Clarifies this covers API reachability, not general VPN traffic obfuscation.*

![Direct method detail](assets/img/android-27-api-direct-method.png)
![Mullvad Bridges method detail](assets/img/android-28-api-mullvad-bridges.png)
![Encrypted DNS proxy method detail](assets/img/android-29-api-encrypted-dns-proxy.png)
*Each method screen: Enable toggle, Test method (API reachable pass/fail), Use method.*

![Encrypted DNS proxy info popup](assets/img/android-30-api-encrypted-dns-info.png)
*Explains the DoH-based lookup via Quad9 or Cloudflare.*

![Add custom API method — blank form](assets/img/android-31-api-add-method-blank.png)
![Add custom API method — validation errors](assets/img/android-32-api-add-method-validation.png)
*Shadowsocks is the only method type offered in the custom-add form; Name, Server, and Port are required.*

## DAITA

Defense Against AI-guided Traffic Analysis (DAITA) obfuscates network packet sizes and timing patterns to defend against side-channel traffic analysis.

* **Trade-off:** Increases bandwidth usage and CPU consumption.
* **Requirement:** Supported WireGuard servers.

## Multihop

Routes traffic through an entry server and an exit server in distinct jurisdictions.

* **Primary Use:** Hides the egress location from the ingress network provider.
* **Trade-off:** Adds latency equal to the round-trip time between entry and exit nodes.

### Auto-connect & Lockdown mode (guided setup)

Ensures all device traffic stays inside the encrypted tunnel across network transitions.

1. Enable **Auto-connect** in Mullvad settings.
2. Open Android **System Settings** > **Network & internet** > **VPN**.
3. Select the gear icon next to Mullvad and toggle **Always-on VPN** and **Block connections without VPN**.

### Anti-censorship (transport selection)

Bypasses network filtering and Deep Packet Inspection (DPI) when standard WireGuard (UDP 51820) is throttled or dropped.

* **Shadowsocks:** Wraps WireGuard traffic inside an obfuscated proxy layer.
* **UDP-over-TCP:** Converts UDP packets into standard TCP traffic over port 443 or 80.

### DNS settings

Customizes domain name resolution and active content filtering.

* **Content Blockers:** Toggles server-side blocking for ads, trackers, malware, adult content, and gambling.
* **Custom DNS:** Allows specifying upstream DoH (DNS over HTTPS) or DoT (DNS over TLS) resolvers.

### Server IP override

Hardcodes fallback IP addresses for API communication and server handshakes when DNS resolution is poisoned or unreachable.
