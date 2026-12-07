# 6Rs Cloud Migration Decision Matrix & Modernization Paths

## 1. 6Rs + Lift & Shift Decision Matrix

| Strategy | Trigger / Discovery Signal | Target Azure / Cloud Pattern | Downtime Profile |
| :--- | :--- | :--- | :--- |
| **Rehost (Lift & Shift)** | Urgent datacenter exit; VMware/Hypervisor workload | Azure `VM` / `VMSS` behind `Application Gateway (WAF)` & `ILB` | Minimal (`Thoda Downtime`) |
| **Replatform** | Minimal app changes; modernize OS/DB/app runtime | `App Services` (Web App), `SQL Servers`, `PostgreSQL`, `AKS`/`ACS` | Minimal to Low |
| **Refactor** | Monolithic bottlenecks; scaling or zero-downtime SLA | `Microservices` on `AKS`, `OpenShift`, `Serverless`, `CosmosDB` | Zero Downtime (Blue/Green via `Front Door`) |
| **Repurchase** | Replace legacy custom software with SaaS | Commercial SaaS integrated via `Entra ID` SSO | Planned Cutover |
| **Retain** | Regulatory lock-in or active mainframe dependency | Remains on-premises with `VPN Gateway` hybrid connectivity | N/A |
| **Retire** | Unused or redundant apps identified in discovery | Decommissioned after `Backup` archival | N/A |

## 2. Virtualization Modernization Paths

- **Virtualization to Containers:** `AKS` (Azure Kubernetes Service) / `ACS`
- **Virtualization to Serverless:** Event-driven serverless functions
- **Virtualization to Web App:** Azure `App Services`
- **Virtualization to OpenShift:** Red Hat OpenShift managed clusters
- **Monolithic to Microservices:** Decompose monoliths behind `Azure Front Door` and `Internal Load Balancer` for `Zero Downtime` releases.

## 3. Multi-Cloud Bidirectional Migration Matrix (Why Azure / AWS / GCP?)

| Source → Target | Primary Architectural Mapping |
| :--- | :--- |
| **Azure ↔ AWS** | `VNet` ↔ VPC · `AppGw WAF` ↔ ALB + WAF · `AKS` ↔ EKS · `Key Vault` ↔ KMS/Secrets Manager |
| **Azure ↔ GCP** | `VNet` ↔ VPC · `Front Door` ↔ Cloud CDN/LB · `AKS` ↔ GKE · `CosmosDB`/`PostgreSQL` ↔ Cloud Spanner/SQL |
| **AWS ↔ GCP** | IAM/RBAC, Load Balancing, Container Orchestration (`EKS` ↔ `GKE`), and Object/Blob Storage replication |
