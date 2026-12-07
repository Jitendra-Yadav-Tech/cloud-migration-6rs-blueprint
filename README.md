<div align="center">

# 🧭 Cloud Migration 6Rs & Modernization Blueprint

[![6Rs Framework](https://img.shields.io/badge/Strategy-Lift_%26_Shift_%7C_6Rs-00D2FF?style=for-the-badge&logo=icloud&logoColor=white)](#)
[![Multi-Cloud](https://img.shields.io/badge/Multi--Cloud-Azure_%7C_AWS_%7C_GCP-7C3AED?style=for-the-badge&logo=microsoftazure&logoColor=white)](#)
[![Modernization](https://img.shields.io/badge/Modernization-AKS_%7C_Serverless_%7C_GenAI_RAG-10B981?style=for-the-badge&logo=kubernetes&logoColor=white)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-F59E0B?style=for-the-badge)](LICENSE)

**Enterprise cloud migration decision matrix, Application & Infrastructure Discovery checklists, wave planning templates, pre/during/post-migration gates, zero-downtime cutover runbooks, and GenAI RAG ingestion blueprints.**

</div>

---

## 🗺️ Discovery to Cutover Workflow

```mermaid
flowchart LR
    Disc["1. App & 2. Infra Discovery"] --> Matrix["6Rs & Multi-Cloud Matrix"]
    Matrix --> Wave["Wave Planning (W0 to W3)"]
    Wave --> Pre["Pre-Migration Checklist"]
    Pre --> Cutover["During-Migration & Cutover Runbook"]
    Cutover --> Post["Post-Migration, BCDR & FinOps Sign-Off"]
```

---

## 📁 Repository Structure

```text
cloud-migration-6rs-blueprint/
├── assessment/
│   ├── 6rs-decision-matrix.md           # 6Rs, Virtualization->AKS/Serverless/WebApp/OpenShift, Multi-Cloud
│   └── discovery-questionnaire.md       # App Discovery (1.1-1.5) & Infra Discovery (2.1-2.4)
├── wave-planning/
│   ├── migration-wave-planner.md
│   └── wave-plan-template.csv
├── checklists/
│   ├── pre-migration-checklist.md
│   ├── during-migration-checklist.md
│   └── post-migration-checklist.md
├── runbooks/
│   ├── cutover-runbook.md               # Front Door / AppGw WAF cutover & rollback
│   └── genai-rag-ingestion-blueprint.md # Documents -> Chunking -> Embeddings -> Store in DB
├── scripts/
│   ├── validate_migration_readiness.py  # Wave CSV, 6Rs & RTO/RPO validator
│   └── check_endpoint_cutover.ps1       # Endpoint health probe during cutover
├── .gitignore
├── LICENSE
└── README.md
```

---

## ⚡ Quick-Start Commands

```bash
# 1. Validate migration wave CSV (6Rs strategies and RTO/RPO rules)
python3 scripts/validate_migration_readiness.py --wave-file wave-planning/wave-plan-template.csv
```

```powershell
# 2. Verify Azure Front Door / Regional App Gateway endpoints during cutover
./scripts/check_endpoint_cutover.ps1 -Endpoints "https://example-frontdoor.azurefd.net"
```
