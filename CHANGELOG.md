# Changelog

All notable changes to this project will be documented in this file.

The format is based on Keep a Changelog, and this project follows Semantic Versioning.

## [Unreleased]
### Added
- Added `norisbank.de` (norisbank GmbH, Deutsche Bank Gruppe) to `finance-telecom-germany.list`, with evidence in `rules/sources/norisbank.md`; regenerated the Mihomo provider.
- Expanded `developer-tools.list` with Windows/macOS package managers, IDE extension services, coding assistants, and cloud development tools.
- Added a dependency-free ruleset validator and GitHub Actions check for syntax, metadata, duplicates, tests, and generated client rules.
- Added unit tests for validation and Mihomo/Clash Meta rule-provider generation.
### Changed
- Updated `finance-telecom-united-states.list` Wi-Fi Calling ePDG coverage to match the PLMN 310-260 geo CNAME target (`epdg.epc.geo.mnc260.mcc310.pub.3gppnetwork.org`) and removed two redundant `ss.` subdomain rules already covered by parent suffixes; regenerated the Mihomo provider.
- Organized Surge, Shadowrocket, and Mihomo profiles in parallel `clients/` subdirectories; consolidated all rule data under `rules/`.
- Added sanitized Shadowrocket and Mihomo/Clash Meta profile templates based on the Surge example, with documented client-specific routing and DNS limitations.
- Moved canonical rules and their evidence guide into the client-independent `rules/` directory and adopted lowercase kebab-case filenames.
- Updated the Surge example and client documentation to use the canonical rule paths.
- Updated the sanitized Surge template with current DNS/DoH, Apple service, CDN GeoIP, and `no-resolve` settings; documented the multi-client source layout.
- Added a Surge configuration writing standard and removed the BT/P2P and personal-custom rulesets with their references and generated client rules.
- Merged domain-only Apple, US, and Germany updates from GitHub; excluded an unsubstantiated broad third-party analytics domain.
- Re-scoped `AppleIntelligence.list` to Siri, Apple Intelligence, APNs, and relay domains; the upstream revision no longer includes Apple News and Podcasts.
- Documented canonical rules as the source for generated client-specific rules.
- Standardized ruleset author/date metadata and EOF markers; removed 16 same-file subdomain rules already covered by parent suffixes and removed policy advice from the P2P ruleset comment.
- Documented the full ruleset inventory, repository layout, and AI-agent maintenance guidance.
- Added official Surge documentation references and safeguards against live-profile edits or policy-bearing rules.
- Ignored macOS Finder metadata files.
- Sanitized `Ticket.conf` into a reusable template with local-only node and subscription placeholders.
- Added encrypted DNS defaults, a flexible policy group, and references for the finance-flexible and Apple Intelligence rulesets.
- Removed personal-network matching and an overly broad high-port download rule to reduce accidental routing.
- Consolidated multi-region financial services in `Fin_Flex.list` and expanded the template's manual flexible policy group to include CA, UK, and DE exits.
- Removed broad third-party analytics/API domains and redundant country-list entries from finance rulesets.
- Replaced broad BT/P2P keyword matching with explicit tracker and DHT domains, and narrowed Apple matching to owned or exact relay hostnames.
### Fixed
- Removed a duplicate `t-mobile.com` rule from the US telecom ruleset after syncing the latest upstream update.
### Removed
- Removed obsolete top-level `Surge/` and `exports/` directories and their compatibility files; consumers must update to canonical rules or the new provider URLs.

## [0.1.0] - 2026-02-02
### Added
- Initial public release of Surge ruleset collection for international travel, finance, and risk-sensitive platforms.
- Pure ruleset philosophy: rules define match only, no policy binding.
- Baseline rulesets: `Fin_Flex_Finance`, `Fin_Tel_CA`.
- Documentation: minimal working configuration and maintenance guidelines.
