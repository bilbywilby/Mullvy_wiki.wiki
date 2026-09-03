#!/bin/bash
# Mullvad Connection Audit Tool

echo "[*] Checking External Exit IP..."
curl -s https://am.i.mullvad.net/json | python3 -m json.tool

echo -e "\n[*] Testing DNS Leaks (Mullvad DNS)..."
dig +short myip.mullvad.net @10.64.0.1

echo -e "\n[*] Checking MTU/MSS Clamping (1332)..."
ping -c 4 -M do -s 1332 10.64.0.1
