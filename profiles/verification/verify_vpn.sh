#!/usr/bin/env bash
set -euo pipefail

echo "=================================================="
echo "          Mullvad Connection Check                "
echo "=================================================="

echo -e "\n[*] External IP & Egress Status (Mullvad API):"
if command -v curl >/dev/null 2>&1; then
  curl -sS --max-time 5 https://am.i.mullvad.net/json | python3 -m json.tool || echo "API query failed."
else
  echo "Error: curl is required."
fi

echo -e "\n[*] DNS Leak Check (Querying 10.64.0.1):"
if command -v dig >/dev/null 2>&1; then
  dig +short +time=3 myip.mullvad.net @10.64.0.1 || echo "Internal DNS query failed."
elif command -v nslookup >/dev/null 2>&1; then
  nslookup myip.mullvad.net 10.64.0.1 || echo "Internal DNS query failed."
else
  echo "Neither dig nor nslookup installed."
fi

echo -e "\n[*] Path MTU / MSS Clamping Test (Payload: 1300 bytes):"
HOST="10.64.0.1"
if [[ "${OSTYPE:-}" == "darwin"* ]]; then
  ping -c 2 -D -s 1300 "$HOST" || echo "Ping failed or MTU exceeded."
else
  ping -c 2 -M do -s 1300 "$HOST" || echo "Ping failed or MTU exceeded."
fi

echo "=================================================="
