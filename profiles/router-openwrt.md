# Profile 3: Network-Wide Router Deployment (OpenWrt)

**Threat Model:** Unsecured IoT devices, network-wide DNS leaks, transparent proxying requirements.

## Technical Matrix

| Feature | Value | Purpose |
|---|---|---|
| Topology | WireGuard Interface (`wg0`) | Encrypts all LAN traffic at the gateway level |
| DNS | Unbound + Stubby | Enforces DNS-over-TLS (DoT) via internal DNS |
| Firewall | `nftables` / `fw4` | Implements strict kill-switch blocking unencrypted WAN egress |
| Keepalive | 25 seconds | Maintains NAT state through stateful ISP firewalls |

## Deployment Steps

1. Install backend requirements: `opkg update && opkg install wireguard-tools kmod-wireguard luci-app-wireguard`.
2. Configure the WireGuard interface (`wg0`) with your assigned private key and endpoint IP.
3. Route the `lan` zone to the `wg` zone within the interface firewall settings.
4. Apply a kill-switch rule in `nftables` to drop forward traffic from `lan` to `wan` if `wg0` is down.
