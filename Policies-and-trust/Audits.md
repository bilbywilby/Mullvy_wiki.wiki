# Audits

Mullvad periodically commissions independent third-party security audits of its
apps, infrastructure, and backend services. This page indexes every audit post
found under Mullvad's own "External audits" tag.

> Last verified: 2026-09 — checked directly against
> https://mullvad.net/en/blog/tag/audits (pages 1–2, 18 entries total).

## Audit index (newest first)

| Date | Title | Auditor | Scope |
|---|---|---|---|
| Jun 1, 2026 | [2026 security assessment of our Android app](https://mullvad.net/en/blog/2026-security-assessment-of-our-android-app) | Leviathan Security Group | Android app — MASA, 2nd time passed |
| Mar 6, 2026 | [A security audit of GotaTun is now available](https://mullvad.net/en/blog/a-security-audit-of-gotatun-is-now-available) | Assured Security Consultants | GotaTun (Rust WireGuard impl.) v0.2.0 |
| Jan 21, 2026 | [New security audit of account and payment services](https://mullvad.net/en/blog/new-security-audit-of-account-and-payment-services) | X41 D-Sec GmbH | Account/payment API, backend services (white-box) |
| Oct 23, 2025 | [Independent security audit of our web app](https://mullvad.net/en/blog/independent-security-audit-of-our-web-app-completed-by-assured) | Assured | Web app |
| Mar 27, 2025 | [Successful security assessment of our Android app](https://mullvad.net/en/blog/successful-security-assessment-of-our-android-app) | NCC Group | Android app v2024.9 — MASA |
| Dec 11, 2024 | [The report for the 2024 security audit of the app](https://mullvad.net/en/blog/the-report-for-the-2024-security-audit-of-the-app-is-now-available) | *see post* | App — "high security level" |
| Jun 27, 2024 | [Fourth Infrastructure audit completed by Cure53](https://mullvad.net/en/blog/fourth-infrastructure-audit-completed-by-cure53) | Cure53 | 1 OpenVPN + 1 WireGuard staging server |
| Aug 9, 2023 | [Infrastructure audit completed by Radically Open Security](https://mullvad.net/en/blog/infrastructure-audit-completed-by-radically-open-security) | Radically Open Security (RoS) | VPN infrastructure, 3rd infra audit |
| May 16, 2023 | [Security audit of our leta.mullvad.net search service](https://mullvad.net/en/blog/security-audit-of-our-letamullvadnet-search-service) | Assured AB | Leta search service |
| Feb 17, 2023 | [Security audit of account and payment services](https://mullvad.net/en/blog/security-audit-of-account-and-payment-services) | Assured AB | Account & payment services |
| Oct 21, 2022 | [Security audit report for our app available](https://mullvad.net/en/blog/security-audit-report-for-our-app-available) | *see post* | App — "well-architected" |
| Sep 14, 2022 | [Authoritative DNS server audit](https://mullvad.net/en/blog/authoritative-dns-server-audit-completed-by-assured-ab) | Assured AB | Self-hosted authoritative DNS |
| Jun 22, 2022 | [VPN server audit found no information leakage](https://mullvad.net/en/blog/vpn-server-audit-found-no-information-leakage-or-logging-of-customer-data) | Assured AB | VPN infrastructure |
| Jan 20, 2021 | [No PII or privacy leaks found in Cure53's Infrastructure audit](https://mullvad.net/en/blog/no-pii-or-privacy-leaks-found-cure53s-infrastructure-audit) | Cure53 | 1st infrastructure audit (completed Dec 2020) |
| Jun 25, 2020 | [Results available from audit of Mullvad app](https://mullvad.net/en/blog/results-available-audit-mullvad-app) | *see post* | App |
| Sep 24, 2018 | [Read results of security audit on Mullvad app](https://mullvad.net/en/blog/read-results-security-audit-mullvad-app) | *see post* | App v2018.2 |
| May 16, 2017 | [The audits of OpenVPN 2.4 have been completed](https://mullvad.net/en/blog/audits-openvpn-24-have-been-completed) | *(Mullvad co-sponsored, not sole commissioner)* | OpenVPN 2.4 itself, not Mullvad-specific |

Two additional posts carry the "External audits" tag but aren't audit reports
themselves — noted here for completeness rather than omitted silently:
- [Launching Mullvad VPN loader](https://mullvad.net/en/blog/launching-mullvad-vpn-loader) (May 19, 2025) — product launch, references audit history
- [Mullvad DoH and DoT – beta release](https://mullvad.net/en/blog/mullvad-doh-and-dot-beta-release) (Mar 3, 2021) — feature launch, not itself an audit

## Rows marked *see post*

Three entries don't name the auditor in the blog index snippet. Whoever expands
this page next should open the linked post and fill in the auditor name directly
rather than guessing.

## Methodology notes (from the audit posts themselves)

- Several audits are explicitly **white-box** — auditors get full source and
  infrastructure access, not black-box external testing.
- The 2026 GotaTun audit excluded DAITA and the GotaTun CLI from scope — worth
  noting when citing "no major vulnerabilities," since that's scoped, not total.
- The Jan 2026 account/payment audit had some findings **redacted from the
  public report** (availability-related, not confidentiality/integrity) — see
  the post for Mullvad's own explanation of why.

## Editor rule

Every row must link to an actual mullvad.net blog post. When adding a new audit,
re-fetch https://mullvad.net/en/blog/tag/audits to catch entries this page
might be missing, rather than trusting a cached copy of this table.

## See also
[[Policies-and-trust/No-logging-policy]] · [[Policies-and-trust/Primary-sources]]
