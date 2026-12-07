# Pre-Migration Checklist

- [ ] **HLD & LLD Signed Off:** Networking Diagram, `Firewall`, and `NSG` rule matrices approved.
- [ ] **Application Discovery (1.1–1.5) Complete:** Business owners, criticality, downtime tolerance, stack, DBs, and traffic pattern documented.
- [ ] **Infrastructure Discovery (2.1–2.4) Complete:** `VMware`/Hypervisor inventory, non-overlapping `Address Space`, domains/certificates in `Key Vault`.
- [ ] **Landing Zone Ready:** `Azure Policy`, `Entra ID` RBAC, `VNet`, `Subnets`, `Azure Bastion`, `Storage Account`, and `VPN Gateway` deployed via Terraform.
- [ ] **BCDR & Monitoring Primed:** `VM/Storage/DB Backup` policies enabled and `Azure Monitor` / `Log Analytics Workspaces` connected.
