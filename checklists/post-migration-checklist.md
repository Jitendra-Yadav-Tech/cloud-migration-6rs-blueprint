# Post-Migration Checklist

- [ ] **Global Edge Health:** Confirm `Azure Front Door` & `Traffic Manager` health probes return HTTP 200 across `India` & `USA`.
- [ ] **Observability Verification:** Confirm `Azure Monitor`, `Log Analytics Workspaces`, `Application Insights`, and `Sentinel` ingest live logs.
- [ ] **BCDR Validation:** Trigger initial post-cutover `VM Backup` / `DB Backup` snapshot and validate `RTO`/`RPO` compliance.
- [ ] **Cost Optimization Review:** Right-size VM SKUs, remove temporary migration staging disks, and verify FinOps governance tags.
- [ ] **Operational Readiness Handover:** Deliver updated `HLD`, `LLD`, and `Runbook` to Automation/Operations Engineering Team.
