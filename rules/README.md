# Canonical rules

This directory is the single source of truth for client-independent,
policy-free domain rules. Filenames use lowercase kebab-case and describe the
service or category, with country names spelled out where a list is regional.
Client formats and routing policies do not belong here.

Use the metadata and domain-matching conventions in [`AGENTS.md`](../AGENTS.md).
New financial-service evidence belongs in [`sources/`](./sources/).

## Client outputs

Client-specific files stay under `rules/`: Shadowrocket consumes canonical
`.list` files directly, and Mihomo YAML providers are generated in `mihomo/`.
Update consumers to these paths; the former top-level `Surge/` and `exports/`
paths have been removed.

Run `python3 scripts/generate_mihomo_rules.py` after changing rules to refresh
providers. CI verifies all generated files.
