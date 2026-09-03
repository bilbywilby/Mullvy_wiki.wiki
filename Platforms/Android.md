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
