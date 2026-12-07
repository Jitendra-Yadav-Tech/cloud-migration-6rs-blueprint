# Production Cutover Runbook (Zero / Minimal Downtime)

## 1. Cutover Execution Sequence

| Step | Action | Verification | Owner |
| :--- | :--- | :--- | :--- |
| **T-60m** | Run `python3 scripts/validate_migration_readiness.py` on wave manifest | Exit code `0`; zero CIDR overlaps | Migration Lead |
| **T-30m** | Verify `Key Vault` secrets, TLS certs, and `Azure Bastion` jump access | Bastion SSH/RDP session verified | Security Lead |
| **T-15m** | Complete final `Database` replication sync and pause source writes | Zero replication lag | DBA / Data Lead |
| **T-05m** | Shift `Azure Front Door` origin weights to `India` & `USA` `AppGw WAF` | `./scripts/check_endpoint_cutover.ps1` returns HTTP 200 | Network Lead |
| **T+15m** | Monitor `Application Insights`, `Log Analytics`, and `WAF` logs | Error rate < 0.1%; latency nominal | SRE / Ops Team |

## 2. Rollback Criteria & Procedure

- **Trigger:** Persistent 5xx errors > 2% for 5 minutes or `RTO` threshold breach.
- **Action:** Revert `Azure Front Door` origin group weight back to legacy origin (or restore from pre-cutover `DB Backup` / `VM Backup`).
