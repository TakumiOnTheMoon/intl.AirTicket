# Client layout

The repository keeps one canonical, policy-free domain source and generates
client-specific outputs from it:

| Purpose | Location | Status |
| --- | --- | --- |
| Canonical rule lists | [`Surge/rules/`](../Surge/rules/) | Stable public URLs; domain matchers only |
| Surge example profile | [`Surge/conf/Ticket.conf`](../Surge/conf/Ticket.conf) | Sanitized template; replace the example subscription locally |
| Shadowrocket rule lists | [`exports/Shadowrocket/`](../exports/Shadowrocket/) | Generated from canonical lists |
| Mihomo / Clash Meta providers | [`exports/Clash/`](../exports/Clash/) | Generated YAML providers |

`Surge/rules/` is retained as the canonical source path because existing
consumer profiles may use its public raw URLs. Do not move or rename those
files as part of a client adapter change without a compatibility and migration
plan.

## Adding another client

1. Keep domains and category membership in `Surge/rules/`; do not copy-edit
   generated files.
2. Add a renderer under `scripts/` only after confirming the target client's
   current rule-provider format.
3. Add focused renderer tests and generated outputs under `exports/<Client>/`.
4. Wire generation checks into CI and document app/version-specific import
   limitations.
5. Keep policies, proxy nodes, subscriptions, DNS credentials, and device
   settings out of canonical lists and generated exports.

Shadowrocket rule-list generation already exists. Its in-app import behavior has
not been tested in this repository; generated format compatibility should not
be presented as app-level verification.
