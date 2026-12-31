# Evidence: norisbank.de

| Field | Value |
| --- | --- |
| Service | norisbank GmbH (German direct bank; subsidiary of Deutsche Bank Gruppe) |
| Country/region | Germany (DE) |
| Category | Bank (retail/direct bank) |
| Official source | Official site `https://www.norisbank.de/`; Impressum at `https://www.norisbank.de/service/kontakt-und-wissen/impressum.html`; app page `https://www.norisbank.de/service/banking/norisbank-app.html` |
| Evidence type/date | Verified 2026-12-31: official site and login link (`https://meine.norisbank.de`); CSP on `www.norisbank.de` lists `https://*.norisbank.de` as first-party; Impressum states norisbank GmbH, Bonn, is a company of Deutsche Bank Gruppe; DNS zone uses Deutsche Bank nameservers `ns*.db-dns.de`/`db-dns.com`, MX `smtp*.db.com`, SOA `hostmaster.db.com`; local Surge traffic also observed to first-party `api.olb.norisbank.de` (mobile app API, A record `34.120.213.176`) |
| Candidate host and match | `DOMAIN-SUFFIX,norisbank.de` — covers `norisbank.de`, `www.norisbank.de`, `meine.norisbank.de`, `api.olb.norisbank.de` and other first-party subdomains |
| Ownership/scope | Apex domain owned and operated by norisbank GmbH / Deutsche Bank Gruppe; not shared third-party infrastructure. `olb.norisbank.de` itself does not resolve (NXDOMAIN); only `api.olb.norisbank.de` is active |
| Decision | Added to `finance-telecom-germany.list`; previously local requests matched `FINAL` and exited via a non-German proxy |
