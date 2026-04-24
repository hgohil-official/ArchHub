# Prompts: DevOps & Platform Engineering

> **Category:** DevOps & Platform Engineering
> **Code Prefix:** P-DEV
> **When to Use:** CI/CD design, platform architecture, observability design
> **Audience:** Platform Engineers, DevOps Architects, Site Reliability Engineers

---

## P-DEV-01 — CI/CD Architecture Designer

### Prompt Template

```
You are a DevOps architect designing a production-grade CI/CD system.

Design a complete CI/CD pipeline architecture for the following application.

Application Type: [Microservices / Monolith / Serverless / Mobile / Frontend SPA]
Technology Stack: [Languages, frameworks, build tools]
Deployment Target: [AWS EKS / Azure AKS / GCP GKE / Fargate / EC2 / Lambda]
Team Size: [Number of developers]
Environments: [Dev / Staging / Prod — any additional?]
Branching Strategy: [GitFlow / Trunk-based / Feature branches]
Compliance/Security Requirements: [SOC 2 / HIPAA / none]
Current Pain Points: [What is wrong with the current approach?]

Design the following:

1. **Source Control Strategy**
   - Branching model with merge/PR policies
   - Code ownership and review requirements

2. **CI Pipeline Design (per service)**
   | Stage | Tool | What Runs | Gate |
   - Lint & Static Analysis
   - Unit Tests + Coverage Gate
   - SAST (Security Static Analysis)
   - SCA (Dependency Vulnerability Scan)
   - Build & Package (Docker image)
   - Container Image Scan
   - Artifact Push to Registry

3. **CD Pipeline Design**
   | Stage | Tool | What Runs | Approval |
   - Deploy to Dev (auto)
   - Integration Tests
   - Deploy to Staging (auto)
   - E2E Tests + Performance Tests
   - Security Scan (DAST)
   - Deploy to Prod (manual approval or automated with confidence gates)

4. **Deployment Strategy**
   Recommend: Rolling / Blue-Green / Canary / Feature Flags
   With rollback mechanism and decision criteria

5. **Secrets Management in Pipeline**
   How secrets are injected without being stored in code

6. **Artifact Versioning**
   Semantic versioning strategy, image tagging convention

7. **Toolchain Recommendation**
   | Purpose | Recommended Tool | Alternative | Rationale |

8. **Metrics to Track**
   DORA metrics and how to measure them: Deployment Frequency, Lead Time, Change Failure Rate, MTTR
```

---

## P-DEV-02 — Observability Architecture Designer

### Prompt Template

```
You are an SRE architect designing a comprehensive observability platform.

Design an observability architecture for the following system.

System: [Description — microservices, cloud-native, etc.]
Scale: [Number of services, requests per second, log volume estimate]
Cloud Provider: [AWS / Azure / GCP / On-prem]
Tech Stack: [Languages, frameworks, container orchestration]
Current Observability State: [What monitoring exists today, if any]
SLO Requirements: [Key SLOs that observability must support]
Compliance: [Any audit logging requirements]
Budget Constraint: [Open source preferred / managed services OK / cost-optimized]

Design covering the three pillars:

**Pillar 1: Metrics**
- Metrics collection strategy (push vs. pull)
- Tool recommendation (Prometheus + Grafana / CloudWatch / Datadog / etc.)
- Golden Signals per service: Latency, Traffic, Errors, Saturation
- Infrastructure metrics: CPU, memory, disk, network
- Custom business metrics: which KPIs to instrument
- Alerting strategy: thresholds, SLO-based burn rate alerts, PagerDuty routing

**Pillar 2: Logs**
- Structured logging standard (JSON schema, mandatory fields)
- Correlation ID propagation across services
- Log aggregation pipeline (FluentBit → OpenSearch / CloudWatch Logs / etc.)
- Log retention tiers (hot, warm, cold, archive)
- Search and analysis tooling

**Pillar 3: Traces**
- Distributed tracing tool (Jaeger / Zipkin / AWS X-Ray / OpenTelemetry)
- Instrumentation approach (auto vs. manual, SDK integration)
- Sampling strategy (head-based vs. tail-based, rate)
- Trace storage and retention

**Synthesis**
- Unified dashboards (Grafana setup — key dashboards per service and aggregate)
- On-call runbook structure
- Incident response integration (PagerDuty / OpsGenie / etc.)
- Cost estimate for observability stack
```

---

## P-DEV-03 — Platform Engineering Architecture Prompt

### Prompt Template

```
You are a platform engineering architect designing an Internal Developer Platform (IDP).

Design a comprehensive Internal Developer Platform for the following organization.

Organization: [Size, engineering team structure, current pain points]
Current State:
  - How developers provision environments today: [Manual / Scripted / Partial automation]
  - How services are deployed today: [Description]
  - Current developer pain points: [Top 3 friction points]
  - Existing tools: [What tooling already exists]
Technology Stack: [Languages, cloud provider, container platform]
Goals:
  - [Goal 1 — e.g., "Reduce time to spin up new service from 2 weeks to 1 day"]
  - [Goal 2 — e.g., "Standardize observability across all services"]
  - [Goal 3 — e.g., "Enable self-service production deployments with guardrails"]

Design the IDP covering:

1. **Golden Paths**
   Standard, opinionated paths for common developer tasks:
   - New service creation (template + scaffolding)
   - Local development environment setup
   - Staging and production deployment
   - Database provisioning
   - Service-to-service authentication setup

2. **Service Catalog**
   - What services/templates are available
   - How developers discover and use platform capabilities
   - Tool recommendation (Backstage / Port / custom)

3. **Self-Service Environment Provisioning**
   - How developers get ephemeral environments (preview environments)
   - Environment lifecycle management (auto-cleanup)
   - IaC templates for standard environments

4. **Secrets Management for Developers**
   - How developers access secrets safely without bypassing security
   - Local development vs. CI/CD vs. production secret access

5. **Developer Portal Design**
   - Key portal features (service catalog, docs, runbooks, metrics)
   - Technology choice (Backstage / custom / other)

6. **Platform Team Operating Model**
   - Platform as a product — how to gather developer feedback
   - SLA for the platform itself
   - On-call responsibilities

7. **Adoption Strategy**
   - How to migrate teams to the platform
   - Incentives for adoption (reduce friction, not mandate)
```

---

## P-DEV-04 — FinOps & Cloud Cost Optimization Advisor

### Purpose
Generate a cloud cost optimization plan for a workload — identifying the top waste, savings opportunities, and architectural levers for sustainable cost control. Aligned to FinOps Foundation practices (Inform → Optimize → Operate).

### Prompt Template

```
You are a FinOps practitioner and cloud architect. Produce a pragmatic, prioritized cost optimization plan — not a generic list of "use reserved instances."

Workload Context:
- Cloud Provider: [AWS / Azure / GCP / multi]
- Monthly Cloud Spend: [$X / month]
- Workload Type: [SaaS / batch / ML / data pipeline / etc.]
- Current Top Cost Drivers: [e.g., "EC2 60%, RDS 20%, data egress 10%"]
- Architecture Summary: [Brief — microservices, serverless, container, VM, etc.]
- Environments: [dev / staging / prod — relative sizing]
- Scaling Pattern: [Steady / spiky / batch / growing steadily]
- Business Priority: [Cost reduction target % / margin improvement / runway extension]
- Constraints: [SLA targets, compliance, data residency, vendor lock-in tolerance]

Provide:

1. **Quick Wins** (effort < 1 week, savings visible next billing cycle)
   - Idle resource elimination (unattached volumes, stopped instances left running, orphaned snapshots)
   - Right-sizing obvious over-provisioning (CPU <20% sustained)
   - Non-prod env scheduling (nights/weekends shutdown)

2. **Rate Optimization** (commitment-based savings)
   - Reserved Instances / Savings Plans / Committed Use sizing
   - Spot / Preemptible fit for batch workloads
   - Committed discount risk assessment (commitment duration vs. architecture change velocity)

3. **Architectural Optimization** (requires design change)
   - Workload consolidation opportunities
   - Storage tiering (hot / warm / cold with lifecycle policies)
   - Caching to reduce DB IOPS and API call volume
   - Egress reduction (CDN, compression, data co-location)
   - Serverless or managed-service migration where it reduces TCO
   - Multi-region posture review

4. **Observability & Governance** (operating model)
   - Cost tagging strategy (mandatory tags, enforcement)
   - Budget alerts and anomaly detection
   - Showback / chargeback model
   - Unit economics: cost per transaction / user / tenant
   - FinOps decision rights — who approves spend exceptions

5. **Prioritized Roadmap**
   | Initiative | Savings Estimate (% or $/mo) | Effort | Risk | Quarter |

6. **Anti-Patterns Observed**
   - Things that look like savings but aren't (e.g., RIs on a workload you plan to re-architect)

Be specific — name services, flags, and features. "Use spot instances" is not enough; "move training jobs to spot fleet with max-price 80% of on-demand and checkpointing every 10 min" is.
```

### Input Guidance
- A current Cost Explorer / Billing report makes the output 10x more specific. Paste the top-20 line items if possible.
- Include SLA context — some optimizations (e.g., single-AZ DB) violate availability commitments.

### Expected Output
- Quick wins list (days-to-implement, estimated $/mo savings)
- Rate-optimization recommendation with commitment sizing
- 3–5 architectural optimization opportunities with trade-off notes
- Governance operating model summary
- Prioritized roadmap (quarter-by-quarter)

### Paired Template → T-CLD-04 (Well-Architected Review), T-EA-03 (App Portfolio)

---

## P-DEV-05 — Disaster Recovery & Chaos Engineering Designer

### Purpose
Design or review a disaster-recovery posture and a chaos-engineering program to validate it. Produces RTO/RPO targets, failure scenario coverage, drill schedule, and game-day plans.

### Prompt Template

```
You are an SRE architect designing a disaster recovery and chaos engineering program.

System Context:
- Services in scope: [List with criticality tier]
- Cloud provider and regions: [e.g., AWS us-east-1 primary, us-west-2 DR]
- Data stores: [Database engines, storage systems, caches]
- Current Backup/Replication State: [Describe — snapshots, streaming replication, cross-region]
- Compliance Drivers: [HIPAA / PCI / SOC 2 / none]
- Team DR Maturity: [Never drilled / tabletop only / partial failover / full regional failover]

Deliver:

1. **Tiered Recovery Targets**
   For each service tier, recommend RTO, RPO, backup frequency, replication topology, and DR region.

2. **Disaster Scenarios to Cover**
   Minimum scenarios: region loss, AZ loss, data corruption, ransomware, dependency outage (IdP, payment, carrier), accidental destructive action (dropped table, deleted S3 bucket).
   For each scenario: detection signal, decision authority, response procedure outline, expected RTO/RPO.

3. **Backup Design**
   - Backup type (snapshot, streaming, logical)
   - Retention tiers (hot / warm / cold)
   - Immutability requirements (ransomware defense)
   - Cross-region and cross-account isolation
   - Restore validation cadence (a backup that has never been restored is a hope, not a plan)

4. **Chaos Engineering Program**
   - Hypothesis framework ("We believe [X] tolerates [failure] because [mitigation]")
   - Blast radius controls (start in non-prod, ramp to prod, pause on SLO burn)
   - Minimum recurring experiments:
     - Pod/VM kill
     - AZ isolation (network partition)
     - Dependency latency injection
     - DB primary failover
     - DNS failure
     - Disk fill / memory pressure
   - Tooling recommendation (Gremlin / Chaos Mesh / AWS FIS / Chaos Monkey / custom)
   - GameDay cadence and participation model

5. **DR Drill Schedule**
   - Tabletop (quarterly)
   - Partial failover (semi-annually)
   - Full regional failover (annually)
   - Measured RTO/RPO per drill — plan to close gap if target not met

6. **Readiness Checklist**
   - Runbooks exist and are <90 days validated
   - Break-glass credentials tested and rotated
   - On-call roster reachable during drill
   - Status page provider contacted (if drill will affect synthetic checks)

7. **Kill Switches & Guardrails for Chaos Experiments**
   - Automatic abort on SLO burn rate threshold
   - Business-hour restrictions for first runs
   - Opt-in services with service-owner approval

Be explicit — vague "improve resilience" is not useful. Name specific experiments and acceptance criteria.
```

### Input Guidance
- Include your current tier definitions (Tier 1/2/3) and current stated RTO/RPO — the output will flag where targets are aspirational vs. validated.
- Mention any upcoming compliance audit windows that constrain when drills can happen.

### Expected Output
- RTO/RPO table per service tier
- Scenario-by-scenario response outline
- Chaos program definition with concrete experiments
- Drill schedule for next 12 months
- Kill-switch and guardrail specification

### Paired Template → T-OPS-04 (DR Plan), T-NFR-03 (Resiliency Design)

