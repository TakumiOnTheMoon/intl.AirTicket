# Evidence: Ultra Mobile / T-Mobile Wi-Fi Calling ePDG rules

| Field | Value |
| --- | --- |
| Service | Ultra Mobile (T-Mobile MVNO) Wi-Fi Calling / VoWiFi ePDG discovery |
| Country/region | United States (PLMN MCC 310, MNC 260) |
| Category | Telecom / MVNO (risk-sensitive: Wi-Fi Calling requires a US exit IP when roaming abroad) |
| Official source | 3GPP PLMN-scoped ePDG discovery namespace `pub.3gppnetwork.org`; observed first-party DNS answers through Surge on 2026-12-31 |
| Evidence type/date | Observed DNS resolution (A + CNAME + empty AAAA) on 2026-12-31: `epdg.epc.mnc260.mcc310.pub.3gppnetwork.org` → CNAME `epdg.epc.geo.mnc260.mcc310.pub.3gppnetwork.org` → A `208.54.39.195`; `ss.epdg.epc.mnc260...` → `208.54.148.227`; `ss.epdg.epc.geo.mnc260...` → `208.54.39.163` |
| Candidate host and match | `DOMAIN-SUFFIX,epdg.epc.geo.mnc260.mcc310.pub.3gppnetwork.org` (adds the geo CNAME target and its `ss.` subdomains, which the existing `epdg.epc.mnc260...` suffix does not match) |
| Ownership/scope | PLMN-specific 3GPP ePDG namespace for MCC 310 / MNC 260, operated by T-Mobile US for its own and MVNO Wi-Fi Calling; suffix match is restricted to this PLMN and is not shared third-party infrastructure |
| Decision | Added; removed two redundant `ss.epdg.epc.*` subdomain rules already covered by the parent suffixes |

Router/transport policy (for example binding these rules to a US-only proxy group) stays in the
consumer's Surge profile, not in this policy-free ruleset.
