# During-Migration Checklist

- [ ] **Data & Database Replication:** Verify initial sync and incremental delta for `SQL Servers`, `PostgreSQL`, or `CosmosDB`.
- [ ] **Secure Admin Operations:** Engineers connect exclusively through `Azure Bastion` (never direct public RDP/SSH).
- [ ] **WAF & Firewall Telemetry:** Monitor `Application Gateway (WAF)` in Detection mode during smoke tests, then switch to Prevention.
- [ ] **Smoke Testing:** Validate `Frontend` -> `Internal Load Balancer` -> `Backend` -> `Database` connectivity in target region (`India` / `USA`).
- [ ] **Cutover Freeze:** Freeze source writes prior to final delta sync (`Thoda Downtime`) or switch weighted routing (`Zero Downtime` via `Front Door`).
