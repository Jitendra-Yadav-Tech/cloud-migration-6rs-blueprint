# Discovery Questionnaire (Application & Infrastructure)

## 1. Application Discovery

- **1.1 Business Owners & Business Criticality:** Identify Tier-1/Tier-2 classification, business owner sign-off, and SLA expectations.
- **1.2 Downtime Tolerance:** Classify workload as Minimal Downtime (`Thoda Downtime`) or `Zero Downtime` (active-active via `Azure Front Door` / `Traffic Manager`).
- **1.3 Developer Stack:** Document runtime languages, frameworks, containers, and CI/CD toolchain.
- **1.4 Databases:** Inventory `SQL Servers`, `PostgreSQL`, `CosmosDB`, or VM-hosted DBs (`Database Subnet`), size, IOPS, and replication needs.
- **1.5 Traffic Pattern:** Peak concurrency, regional distribution (`India` & `USA`), and ingress protocols (`HTTPS` / `WAF`).

## 2. Infrastructure Discovery

- **2.1 VMware / Hypervisor:** Inventory ESXi / Hyper-V clusters, vCPU, RAM, OS versions, and storage tiers.
- **2.2 Address Space:** Document on-premises CIDRs to prevent overlap with Hub-and-Spoke `VNet` / `Subnet` ranges (`Frontend`, `Backend`, `Database`, `Bastion`).
- **2.3 Firewall, Domains & Certificates:** Export `Firewall` rules, `NSG` ports, DNS domains, and TLS certificates stored in `Key Vault`.
- **2.4 Backup, DR & Monitoring:** Document existing `VM Backup`, `Storage Backup`, `DB Backup`, `RTO`/`RPO` targets, and `Azure Monitor` / `Log Analytics` telemetry requirements.
