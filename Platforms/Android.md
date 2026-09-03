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
| **Auto-connect & Lockdown mode** 