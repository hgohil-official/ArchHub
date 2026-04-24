# Templates: Agile & SAFe Architecture

> **Category:** Agile & SAFe Architecture
> **Code Prefix:** T-AGI
> **Framework Alignment:** SAFe 6.0, Disciplined Agile, Continuous Architecture
> **Audience:** Solution Train Engineers, System Architects, Agile Release Train Architects

---

## T-AGI-01 — Architectural Runway Plan

### Purpose
Documents the current architectural enablers, upcoming PI planning scope, and the runway extension plan to ensure the architecture stays ahead of feature development.

### What is Architectural Runway?
The architectural runway is the existing code, components, and technical infrastructure necessary to implement near-term features without excessive redesign or delay. It must stay 1–2 PIs ahead of the feature teams.

### Template Structure

```markdown
# Architectural Runway Plan — PI [N] to PI [N+2]

**ART:** [Agile Release Train Name]
**System Architect:** | **Date:** | **PI Planning Horizon:**

## 1. Current Runway Inventory
| Enabler | Description | Current State | Runway Horizon |
|---|---|---|---|
| Event Bus Infrastructure | Kafka cluster for async integration | 80% complete | PI N |
| API Gateway | Central gateway for all microservices | Complete | PI N+1 |
| Multi-tenant Data Isolation | RLS policies in PostgreSQL | In progress | PI N+1 |

## 2. Planned Enablers (PI N)
| Enabler | Type | Description | Team | Story Points | Business Value |
|---|---|---|---|---|---|
| E-001 | Infrastructure | Set up Kafka Schema Registry | Platform Team | 13 | Enables event-driven integration |
| E-002 | Architecture | Define DDD context map for new Logistics domain | Architecture | 8 | Unblocks Logistics team PI N+1 |

## 3. Dependency Map
[Show which feature team stories are blocked by which enablers]
| Feature Team Story | Depends On Enabler | Status | Risk |
|---|---|---|---|
| Real-time shipment tracking | E-001 (Kafka Schema Registry) | At Risk | Enabler behind schedule |

## 4. Runway Extension Horizon
| Domain | Current Runway | Target Runway | Gap |
|---|---|---|---|
| Integration | PI N | PI N+2 | 1 PI behind |
| Data Platform | PI N+1 | PI N+2 | On track |

## 5. Technical Debt Register
| Tech Debt Item | Impact | Estimated Effort | Priority | PI Target |
|---|---|---|---|---|
| Legacy auth middleware | Blocks OAuth2 adoption | 21 points | High | PI N+1 |
```

### Gold Standard Guidance
- Runway must be reviewed at every PI planning event
- Enablers must be written as Epics or Stories and tracked in the ART backlog
- Tech debt items must have a PI target — indefinite debt is invisible debt

### Paired Prompt → P-EA-05 — Digital Transformation Roadmap Generator

---

## T-AGI-02 — Architecture Spike / Proof of Concept (PoC) Plan

### Purpose
Structured timebox to explore an architectural unknown before committing to a design direction.

### Template

```markdown
# Architecture Spike / PoC Plan

**Spike Title:** [Descriptive title]
**Type:** Architecture Spike / PoC / Technical Investigation
**Timebox:** [e.g., 2 weeks (Sprint N)]
**Owner:** | **Team:** | **Date:**

## 1. Problem Hypothesis
[What architectural question or risk are we trying to resolve?]
"We believe [technology/approach X] can [achieve outcome Y], but we are uncertain about [Z]."

## 2. Success Criteria
| Criterion | Measurement | Pass Threshold |
|---|---|---|
| Performance | p95 response time under 1,000 concurrent users | < 200ms |
| Integration | Can connect to existing PostgreSQL schema | Zero data migration required |
| Developer Experience | Time for new developer to run locally | < 30 minutes |

## 3. Scope & Constraints
- **In scope:** [What will be built/tested]
- **Out of scope:** [What will NOT be built — prevents scope creep]
- **Technology boundary:** [What is fixed vs. what can change]
- **Timebox:** [Hard stop — PoC must not turn into production code]

## 4. Evaluation Approach
[How the criteria will be measured — test harness, benchmark tool, demo scenarios]

## 5. Expected Learnings
[What specific questions this spike will answer]

## 6. Go/No-Go Decision Gate
| Outcome | Decision |
|---|---|
| All success criteria met | Proceed with implementation using this approach |
| 2 of 3 criteria met | Document trade-offs and escalate to ARB |
| Less than 2 criteria met | Pivot to alternative approach — schedule follow-up spike |

**Decision Date:** | **Decision Authority:**
```

### Gold Standard Guidance
- PoC code should never go to production — it is exploratory only
- Timebox is sacred — do not extend without explicit decision-maker approval
- Learnings must be documented in an ADR regardless of outcome

---

## T-AGI-03 — Enabling Epic / Architectural Enabler Template

### Purpose
Structures architectural investment requests for the ART backlog — with business value justification, acceptance criteria, and dependency mapping.

### Template

```markdown
# Enabling Epic: [Title]

**Epic Type:** Architectural Enabler
**Epic Owner:** [System Architect]
**State:** [Funnel | Analyzing | Backlog | Implementing | Done]
**PI Target:** PI [N]

## 1. Business Value Justification
[Why is this technical investment needed? What business outcome does it enable?]
"Without this enabler, [Feature X] in PI N+1 cannot be delivered because [reason]."

## 2. Problem Statement
[Current-state problem: what technical limitation or risk does this enabler address?]

## 3. Proposed Solution
[High-level description of what will be built/changed]

## 4. Acceptance Criteria
- [ ] [Criterion 1 — measurable and testable]
- [ ] [Criterion 2]
- [ ] [Criterion 3]

## 5. NFR Considerations
[NFRs this enabler must satisfy or that it enables other features to satisfy]

## 6. Impacted Systems & Teams
| System | Impact | Team | Action Required |
|---|---|---|---|
| Order Service | API gateway integration | Order Team | Update auth headers |

## 7. Dependencies
| Dependency | Type | Owner | Due By |
|---|---|---|---|
| Cloud account provisioning | Prerequisite | Platform Team | Sprint N-1 |

## 8. Effort Estimate
- **Story Points:** [Estimate]
- **PI Span:** [1 PI / 2 PIs]
- **Confidence Level:** [High / Medium / Low]

## 9. Definition of Done
- [ ] Implementation complete and deployed to production
- [ ] Documentation updated (ADR + architecture diagram)
- [ ] Feature teams confirmed unblocked
- [ ] ARB notified of completion
```
