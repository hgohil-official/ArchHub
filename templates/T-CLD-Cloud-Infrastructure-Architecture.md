# Templates: Cloud & Infrastructure Architecture

> **Category:** Cloud & Infrastructure Architecture
> **Code Prefix:** T-CLD
> **Framework Alignment:** AWS Well-Architected, Azure Landing Zone, GCP Architecture Framework
> **Audience:** Cloud Architects, Platform Engineers, Solution Architects

---

## T-CLD-01 — Cloud Architecture Design Document

### Purpose
End-to-end design for cloud-hosted workloads covering account structure, networking, compute, storage, IAM, observability, and cost.

### Sections to Cover

| Section | Content |
|---|---|
| 1. Cloud Provider Selection | Justification matrix: expertise, cost, compliance, services |
| 2. Account / Landing Zone Structure | Account hierarchy, OU design, SCP/Policy boundaries |
| 3. Network Topology | VPC CIDR, public/private/data subnets, NAT, peering, DNS |
| 4. Compute Design | EKS/Fargate/Lambda sizing, auto-scaling strategy per workload |
| 5. Data Storage Architecture | RDS, cache, object storage, search — config + backup per tier |
| 6. IAM & Access Design | IRSA, SSO roles, OIDC for CI/CD, break-glass role |
| 7. Observability Stack | Metrics, logs, traces, dashboards, alerting |
| 8. Cost Optimization | Reserved capacity, savings plans, idle shutdown, tagging |
| 9. Shared Responsibility Model | Cloud-managed vs. customer-managed per service |

### Network Topology Example
```
VPC: 10.0.0.0/16
├── Public Subnets (10.0.1.0/24, 10.0.2.0/24) — Multi-AZ — ALB, NAT
├── Private App Subnets (10.0.10.0/24, 10.0.11.0/24) — EKS nodes
└── Private Data Subnets (10.0.20.0/24, 10.0.21.0/24) — RDS, ElastiCache
```

### Paired Prompt → P-DES-07 — Cloud Architecture Designer

### Validation Checklist
- [ ] Multi-AZ for all Tier 1 workloads
- [ ] IAM uses least privilege — no wildcard policies in prod
- [ ] Cost estimate provided and approved
- [ ] Observability covers metrics, logs, and traces

---

## T-CLD-02 — Cloud Migration Assessment & Plan

### Purpose
Structured migration approach using the 6R framework to assess and sequence application portfolio migration.

### 6R Strategy Reference

| Strategy | Description | Effort |
|---|---|---|
| Rehost (Lift & Shift) | Move as-is to cloud IaaS | Low |
| Replatform (Lift & Tinker) | Minor optimizations (e.g., managed DB) | Medium |
| Refactor/Re-architect | Redesign cloud-native | High |
| Repurchase | Replace with SaaS | Medium |
| Retire | Decommission | Low |
| Retain | Keep on-prem for now | None |

### Sections to Cover
- Application inventory with 6R mapping and complexity per app
- Migration wave sequencing (low → medium → high risk)
- Per-wave go/no-go gate criteria
- Data migration approach and validation plan
- Rollback strategy per wave (decision authority, replication window)
- Success KPIs: availability, cost comparison, deployment frequency

### Paired Prompt → P-AI-01 — Legacy System Modernization Advisor

---

## T-CLD-03 — Infrastructure as Code (IaC) Architecture Template

### Purpose
Defines IaC toolchain, repository structure, module standards, state management, and CI/CD pipeline for infrastructure.

### Repository Structure
```
infrastructure/
├── modules/          # Reusable infrastructure modules (networking, compute, database)
├── environments/     # Per-environment configs (dev, staging, prod)
├── shared/           # Global resources and remote state config
└── scripts/          # Helper scripts
```

### Sections to Cover
- IaC tool selection rationale (Terraform / Pulumi / AWS CDK)
- Module design principles (single responsibility, typed variables, sensitive outputs)
- State management: remote backend per environment, locking strategy
- Secret management: Secrets Manager or Vault — never in code or state
- Environment promotion flow: dev → staging → prod
- CI/CD pipeline stages: plan → security scan → cost estimate → apply
- Gate controls: auto in dev, manual approval in staging/prod

### CI/CD Pipeline Stages
| Stage | Tool | Gate |
|---|---|---|
| Terraform Plan | terraform plan | Auto |
| Security Scan | tfsec + Checkov | Block on HIGH findings |
| Cost Estimate | Infracost | Alert if >20% cost increase |
| Apply Dev | terraform apply | Auto on merge |
| Apply Staging | terraform apply | Manual approval |
| Apply Prod | terraform apply | Manual approval + change ticket |

### Paired Prompt → P-DEV-01 — CI/CD Architecture Designer

---

## T-CLD-04 — Well-Architected Review Template

### Purpose
Structured review of a cloud workload against the five pillars of the AWS/Azure/GCP Well-Architected Framework.

### Review Structure Per Pillar

For each pillar: Question → Current State → Risk Level (High/Medium/Low) → Recommendation → Owner → Due Date

### Five Pillars

| Pillar | Key Focus Areas |
|---|---|
| Operational Excellence | Runbooks, deployment automation, incident management, post-mortems |
| Security | IAM least privilege, encryption (rest + transit), secrets mgmt, CVE scanning |
| Reliability | RTO/RPO defined + tested, circuit breakers, multi-AZ, chaos engineering |
| Performance Efficiency | Right-sizing, caching, DB query optimization, serverless where appropriate |
| Cost Optimization | Reserved capacity, idle resource elimination, cost tagging, budgets |

### Overall Risk Summary Table
| Pillar | Risk Level | Top Finding |
|---|---|---|
| Operational Excellence | Medium | Runbooks incomplete for Tier 2 services |
| Security | High | Wildcard IAM policies in use |
| Reliability | High | RTO/RPO not defined |
| Performance Efficiency | Medium | No caching on read-heavy APIs |
| Cost Optimization | Medium | No idle resource cleanup |

### Paired Prompt → P-REV-04 — Architecture Risk Assessor
