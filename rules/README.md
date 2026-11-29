# Canonical rules

This directory is the single source of truth for client-independent,
policy-free domain rules. Filenames use lowercase kebab-case and describe the
service or category, with country names spelled out where a list is regional.
Client formats and routing policies do not belong here.

Use the metadata and domain-matching conventions in [`AGENTS.md`](../AGENTS.md).
New financial-service evidence belongs in [`sources/`](./sources/).

## Public path migration

Existing profiles may still fetch rules from `Surge/rules/` or use the old
filenames in `exports/`. Those paths are generated compatibility aliases;
update consumers to the canonical `rules/` URLs and new filenames when
convenient. Do not edit compatibility files directly. The exporter keeps them
synchronized until a separately announced breaking-change decision.

Run `python3 scripts/export_rulesets.py` after changing rules to refresh client
outputs and compatibility aliases. CI verifies the generated files.
