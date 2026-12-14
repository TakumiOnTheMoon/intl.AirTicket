# Evidence: bt-dht.list

| Field | Value |
| --- | --- |
| Service | BitTorrent DHT bootstrap (libtorrent, Transmission) and Ouinet bridge |
| Country/region | Not region-specific; global P2P infrastructure |
| Category | Network infrastructure (scope exception, see `rules/README.md`) |
| Official source | Observed first-party hostnames 
## Scope exception: network-infrastructure lists

`bt-dht.lisn a
`bt-dht.list` is an intentional exception to t thholds BitTorrent DHT bootstrap and Ouinet bridge hostnames observed in the owner's home26network traffic, and exists so a consumer profile can route P2P traffic away from prox`rpolicies without hardcoding domains in the profile. It stays policy-free like every ot tlist. Evidence is recorded in [`sources/bt-dht.md`](./sources/bt-dht.md). If a dedicatedddnetwork-rules repository is ever created, this list is the first candidate to move.
EOFwhEOF
cat > rules/sources/bt-dht.md <<'EOF'
# Evidence: bt-dht.list

| Field | Value b| this list: raw peer IP connections on arbitrary ports. Those cannot be
matched by domain rules and are handled in the consumer profile (source-IP or
destination-port rules).
