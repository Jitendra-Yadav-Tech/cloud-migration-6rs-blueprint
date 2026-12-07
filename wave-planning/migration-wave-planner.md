# Migration Wave Planning Guide

| Wave | Scope | 6Rs Strategy | Validation Gate |
| :--- | :--- | :--- | :--- |
| **Wave 0 — Landing Zone Foundation** | `Azure Policy`, `Entra ID`, `Hub-and-Spoke` VNets (`India` & `USA`), `Firewall`, `VPN Gateway`, `Bastion`, `Key Vault` | Foundation | `HLD` / `LLD` sign-off + Terraform `nonprod`/`prod` validation |
| **Wave 1 — Pilot & Non-Critical Apps** | Low-risk internal web apps (`nonprod` validation) | Rehost / Replatform (`App Services`) | `Azure Monitor` baseline & `VM Backup` verified |
| **Wave 2 — Production 3-Tier Workloads** | Customer-facing `Frontend` + `Backend` + `Database` tiers behind `Front Door` & `AppGw WAF` | Rehost / Replatform (`VMSS`, `SQL`, `PostgreSQL`) | `RTO`/`RPO` DR drill + WAF Prevention mode check |
| **Wave 3 — Modernization & GenAI** | Monolith decomposition to `AKS` / `Serverless` / `OpenShift` + `GenAI RAG` ingestion | Refactor | `Zero Downtime` canary cutover |
