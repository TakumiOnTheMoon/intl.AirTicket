# Client profiles and rule formats

The repository keeps one canonical, policy-free domain source and generates
client-specific outputs from it:

| Purpose | Location | Status |
| --- | --- | --- |
| Canonical rule lists | [`rules/`](../rules/) | Client-independent source; domain matchers only |
| Surge profile | [`surge/Ticket.conf`](./surge/Ticket.conf) | Canonical sanitized template |
| Shadowrocket profile | [`shadowrocket/Ticket.conf`](./shadowrocket/Ticket.conf) | Adapted profile; import a proxy subscription separately |
| Mihomo / Clash Meta profile | [`mihomo/Ticket.yaml`](./mihomo/Ticket.yaml) | YAML profile; replace its subscription placeholder |
| Shadowrocket rules | [`shadowrocket/rules/`](./shadowrocket/rules/) | Generated from canonical lists |
| Mihomo / Clash Meta rules | [`mihomo/rules/`](./mihomo/rules/) | Generated YAML providers |

`Surge/rules/` is now a generated compatibility path because existing profiles
may use its public raw URLs. The top-level `exports/` directory contains
generated compatibility copies for previously published URLs. New integrations
should use the client-specific generated files under this directory; keep
canonical matchers in `rules/` and do not edit generated files by hand.

Client profiles live alongside one another under this directory. The old
`Surge/conf/Ticket.conf` path is kept as a generated compatibility copy. Run
`python3 scripts/generate_profiles.py` after changing the canonical Surge
profile, and `python3 scripts/generate_profiles.py --check` in validation.

The Clash profile uses Mihomo rule providers for its client-specific external
lists. The Shadowrocket profile uses Shadowrocket-format upstream lists. Both
profiles preserve the rule order and policy group intent where supported, but
they are not byte-for-byte equivalents: Mihomo uses `MATCH` instead of Surge's
`FINAL,...,dns-failed`, its reject providers map to `REJECT`, and the Surge
rule-set-scoped DNS override has no direct counterpart in these examples.
Surge `smart` groups become manual region-filtered selectors in other clients.
All profiles omit real nodes, credentials, and subscription URLs; add or
import a client-compatible subscription locally before use.

The profiles retain upstream `blackmatrix7/ios_rule_script` feeds from the
existing Surge template. That repository has been archived, so those external
lists may no longer receive updates; no replacement source has been selected.

## Adding another client

1. Keep domains and category membership in `rules/`; do not copy-edit
   generated files.
2. Add a lowercase client directory and a sanitized client profile.
3. Add or update a renderer under `scripts/` only after confirming the target
   client's current rule-provider format; keep generated rules under
   `clients/<client>/rules/` and preserve existing `exports/` URLs as generated
   compatibility copies.
4. Add focused tests and CI checks, and document app/version-specific import
   limitations.
5. Keep proxy nodes, subscriptions, DNS credentials, and device settings out
   of public examples unless they are clearly fake placeholders.

Shadowrocket and Mihomo profile import behavior has not been tested in their
apps here; static format checks must not be presented as app-level verification.
