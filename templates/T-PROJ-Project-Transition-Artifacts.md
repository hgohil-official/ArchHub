# Templates: Project & Transition Artifacts

> **Category:** Project & Transition Artifacts
> **Code Prefix:** T-PROJ
> **Framework Alignment:** TOGAF ADM Phases A–H, PMI PMBOK, PRINCE2
> **Audience:** Enterprise Architects, Program Architects, PMOs

---

## T-PROJ-01 — Statement of Architecture Work

### Purpose
Defines scope, deliverables, and acceptance criteria for an architecture engagement. The contract between the architect and the sponsor. TOGAF ADM Phase A core deliverable.

### Template

```markdown
# Statement of Architecture Work

**Project:** | **Architecture Sponsor:** | **Lead Architect:**
**Date:** | **Version:** | **Status:**

## 1. Architecture Project Scope
[What business initiative or change request is this architecture engagement supporting?]

## 2. Objectives
- [Objective 1 — e.g., "Define target state architecture for Order Management modernization"]
- [Objective 2 — e.g., "Identify and sequence migration path from monolith to microservices"]

## 3. Deliverables Schedule

| Deliverable | Description | Due Date | Acceptance Criteria |
|---|---|---|---|
| Architecture Vision | C4 L1 + narrative, stakeholder concerns addressed | Week 2 | Approved by sponsor |
| HLD Document | C4 L2, technology recommendations | Week 4 | ARB review passed |
| ADR Set | Minimum 5 ADRs for key decisions | Week 4 | All decisions documented |
| Architecture Roadmap | Phased migration plan | Week 6 | Sponsor sign-off |

## 4. Resource Plan
| Role | Name | Allocation | Start Date |
|---|---|---|---|
| Lead Architect | | 100% | |
| Supporting Architect | | 50% | |
| Business Analyst | | 25% | |

## 5. Risks & Assumptions
| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Stakeholder availability limited | Medium | High | Weekly scheduled sessions |

## 6. Acceptance Criteria
[How will the architecture engagement be declared complete and successful?]

## Approval Signatures
Architecture Sponsor: ___________________ Date: ___________
Lead Architect: ___________________ Date: ___________
```

---

## T-PROJ-02 — Request for Architecture Work (RfAW)

### Purpose
Formal trigger for an architecture engagement. Submitted by business sponsors or project managers to initiate architecture review and design. TOGAF ADM Phase A input.

### Template

```markdown
# Request for Architecture Work

**RfAW Reference:** RfAW-[NNN]
**Submitted By:** | **Business Sponsor:** | **Date:**
**Priority:** [High / Medium / Low]

## 1. Business Problem / Opportunity
[What business challenge or opportunity is this addressing?
What happens if we do nothing?]

## 2. Scope of Change
- **Systems to be created:** [List]
- **Systems to be modified:** [List]
- **Systems to be decommissioned:** [List]
- **Organizational changes:** [If applicable]

## 3. Constraints
- **Budget:** [Range or constraint]
- **Timeline:** [Target go-live or constraint]
- **Technology:** [Any mandated technology choices or restrictions]
- **Regulatory:** [Compliance requirements]

## 4. Assumptions
- [Assumption 1 — e.g., "Cloud-first approach is approved"]
- [Assumption 2]

## 5. Expected Outcomes
[What does success look like 12 months after go-live?]

## 6. Stakeholders
| Stakeholder | Role | Interest |
|---|---|---|
| [Name] | [Role] | [What they care about] |

## Architecture Team Response (to be completed by EA team)
**Assigned Architect:** | **Estimated Effort:** | **Proposed Start:**
**Notes:**
```

---

## T-PROJ-03 — Architecture Contract Template

### Purpose
Formal agreement between the architecture team and the delivery/project team on expected deliverables, quality standards, and governance obligations.

### Template

```markdown
# Architecture Contract

**Project:** | **Date:** | **Version:**
**Architecture Party:** [Lead Architect + Team]
**Delivery Party:** [Project Manager + Delivery Team]

## 1. Agreed Deliverables

| Deliverable | Owner | Due Date | Review Process |
|---|---|---|---|
| Solution Architecture Document | Lead Architect | [Date] | ARB review |
| ADR Set (min 5) | Lead Architect | [Date] | Peer review |
| Architecture Diagrams (C4 L1+L2) | Lead Architect | [Date] | Stakeholder review |

## 2. Quality Standards
- All architectural decisions documented as ADRs in the project repository
- Architecture diagrams maintained in [tooling] and updated with each release
- NFRs measurable and validated by QA before go-live
- Security architecture reviewed by Security team before ARB submission

## 3. Compliance Obligations
- Solution must comply with the Enterprise Technology Standards Catalog
- Deviations require ARB-approved waivers before implementation
- GDPR/compliance review required before any PII data processing begins

## 4. Change Management Process
[How architectural changes mid-project are raised, reviewed, and approved]

## 5. Acceptance Criteria
[Definition of done for architectural deliverables]

## Mutual Sign-Off
Architecture Lead: ___________________ Date: ___________
Project Manager: ___________________ Date: ___________
```

---

## T-PROJ-04 — Implementation & Migration Plan

### Purpose
Detailed operational plan for executing the transition from current state to target state architecture.

### Template

```markdown
# Implementation & Migration Plan

**Program:** | **Architect:** | **Date:**
**Target Go-Live:** | **Migration Window:**

## 1. Migration Goals
- [Goal 1 — e.g., "Zero data loss during migration"]
- [Goal 2 — e.g., "Maximum 4-hour maintenance window"]

## 2. Workstream Breakdown
| Workstream | Owner | Scope | Start | End |
|---|---|---|---|---|
| Infrastructure | Platform Team | Cloud provisioning, networking | Date | Date |
| Application | Order Team | Containerize and deploy services | Date | Date |
| Data | Data Team | Schema migration, data validation | Date | Date |

## 3. Transition Architecture Waves

### Wave 1: Foundation (Weeks 1–4)
[What is built/migrated, pre-conditions, go/no-go gate]

### Wave 2: Core Migration (Weeks 5–10)
[What is built/migrated, pre-conditions, go/no-go gate]

### Wave 3: Cutover (Week 11–12)
[Final cutover steps, parallel run period, legacy sunset]

## 4. Dependency Sequencing
[Mermaid or table showing which workstreams/tasks must complete before others begin]

## 5. Rollback Strategy
| Scenario | Rollback Approach | Decision Authority | RTO for Rollback |
|---|---|---|---|
| Data corruption detected | Restore from pre-migration snapshot | CTO | 2 hours |
| Service instability | Revert to previous container image | Engineering Lead | 30 minutes |

## 6. Success KPIs
| KPI | Baseline | Target | Measurement Method | Review Date |
|---|---|---|---|---|
| System availability | 99.5% | 99.9% | Uptime monitor | 30 days post-cutover |
| Deployment frequency | Monthly | Weekly | CI/CD metrics | 60 days post-cutover |

## 7. Operational Handover
[Documentation, runbook locations, on-call rotation, hypercare period definition]
```
