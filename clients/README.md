# Client layout

The repository keeps one canonical, policy-free domain source and generates
client-specific outputs from it:

| Purpose | Location | Status |
| --- | --- | --- |
| Canonical rule lists | [`rules/`](../rules/) | Client-independent source; domain matchers only |
| Surge example profile | [`Surge/conf/Ticket.conf`](../Surge/conf/Ticket.conf) | Sanitized template; replace the example subscription locally |
| Shadowrocket rule lists | [`exports/Shadowrocket/`](../exports/Shadowrocket/) | Generated from canonical lists |
| Mihomo / Clash Meta providers | [`exports/Clash/`](../exports/Clash/) | Generated YAML providers |

`Surge/rules/` is now a generated compatibility path because existing profiles
may use its public raw URLs. Old filenames in `exports/` are also generated
aliases. New integrations should use `rules/` and the lowercase kebab-case
filenames; do not edit generated files by hand.

## Adding another client

1. Keep domains and category membership in `rules/`; do not copy-edit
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
