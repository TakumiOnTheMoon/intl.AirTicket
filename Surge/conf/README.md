# Legacy Surge profile path

The canonical sanitized Surge profile now lives at
[`clients/surge/Ticket.conf`](../../clients/surge/Ticket.conf).

`Ticket.conf` in this directory is a generated compatibility copy for existing
raw URLs. Do not edit it directly. Run `python3 scripts/generate_profiles.py`
after changing the canonical profile.
