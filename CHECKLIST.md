# Mullvy Wiki Profile Deployment Checklist

- [ ] Clone the repo: `git clone https://github.com/bilbywilby/Mullvy_wiki.git`
- [ ] Run the deployment script: `./deploy_profiles.sh`
- [ ] Verify profile files appear on GitHub:
  `https://github.com/bilbywilby/Mullvy_wiki/tree/main/profiles`
- [ ] Execute the audit script on a client device:
  ```bash
  cd profiles/verification
  ./verify\_vpn.sh

Update any Mermaid flow-chart (flow.mmd) to reference the new profile pages. EOF
cat > profiles/verification/verify_vpn.sh <<'EOF'
#!/usr/bin/env bash
set -euo pipefail

echo "[*] External exit IP (via Mullvad API):"
curl -sS --max-time 5 https://am.i.mullvad.net/json | python3 -m json.tool

echo
echo "[*] DNS leak test (Mullvad DNS @10.64.0.1):"
dig +short +time=2 myip.mullvad.net @10.64.0.1 || echo "DNS query failed or timed out."

echo
echo "[] MTU/MSS clamping test (payload size 1332 bytes):"
if [[ "${OSTYPE:-}" == darwin ]]; then
ping -c 4 -D -s 1332 10.64.0.1
else
ping -c 4 -M do -s 1332 10.64.0.1
fi
