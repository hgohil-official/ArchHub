# Templates: Architecture Decision Records (ADRs)

> **Category:** Architecture Decision Records
> **Code Prefix:** T-ADR
> **Framework Alignment:** Nygard ADR, MADR, AWS ADR Process, Microsoft Azure ADR
> **Audience:** Solution Architects, Tech Leads, Platform Engineers

---

## Overview
ADRs capture the context, decision, and consequences of every architecturally significant choice. The architecture of a system IS the accumulation of its decisions — without ADRs, institutional knowledge is lost and decisions get relitigated endlessly.

---

## T-ADR-01 — Standard ADR (Nygard Format)

### Purpose
The classic minimal ADR format. Best for teams new to ADRs who need a low-friction starting point.

### Template

```markdown
# ADR-[NNN]: [Title — Short Noun Phrase]

**Date:** YYYY-MM-DD
**Status:** [Proposed | Accepted | Deprecated | Superseded by ADR-NNN]

## Context
[Describe the situation, forces at play, and why a decision was needed.
Include technical, business, and organizational factors. 3-5 sentences.]

## Decision
[State the decision in active voice.
E.g., "We will use PostgreSQL as the primary datastore."]

## Consequences

### Positive
- [Benefit 1]
- [Benefit 2]

### Negative
- [Trade-off 1]
- [Trade-off 2]

### Neutral
- [Observation that is neither good nor bad]
```

### Gold Standard Guidance
- Title must be a noun phrase (e.g., "Use PostgreSQL" not "Should we use PostgreSQL?")
- Context: 3–5 sentences — enough for a newcomer to understand why this mattered
- Consequences must include both positive AND negative entries
- Once Accepted, ADRs are immutable; create a new ADR to supersede

### Paired Prompt
→ P-DOC-02 — ADR Writer

### Validation Checklist
- [ ] Title is a clear noun phrase
- [ ] Status is current and accurate
- [ ] Context explains the forces driving the decision
- [ ] Decision stated in active voice
- [ ] Both positive and negative consequences listed

---

## T-ADR-02 — MADR (Markdown Architectural Decision Record)

### Purpose
Extended ADR format for governance-heavy organizations requiring traceability across decision makers and options. Most widely adopted extended ADR format.

### Template

```markdown
# ADR-[NNN]: [Title]

**Date:** YYYY-MM-DD
**Status:** [Proposed | Accepted | Rejected | Deprecated | Superseded by ADR-NNN]
**Decision Makers:** [Names / Roles]
**Consulted:** [Stakeholders consulted but not decision makers]
**Informed:** [Stakeholders to notify after decision]

## Context and Problem Statement
[2–4 sentences: architectural challenge or question that needs resolution]

## Decision Drivers
- [Driver 1 — measurable where possible, e.g., "Must support 10,000 concurrent users"]
- [Driver 2 — e.g., "Team has strong Java expertise"]
- [Driver 3 — e.g., "Must comply with GDPR data residency rules"]

## Considered Options
- Option A: [Name]
- Option B: [Name]
- Option C: [Name]

## Decision Outcome
**Chosen Option:** [Option X], because [justification — reference decision drivers].

### Positive Consequences
- [Benefit aligned to decision drivers]

### Negative Consequences
- [Known trade-off or risk introduced]

## Pros and Cons of the Options

### Option A: [Name]
[1-2 sentence description]
- Good, because [reason aligned to decision drivers]
- Bad, because [reason]

### Option B: [Name]
[1-2 sentence description]
- Good, because [reason]
- Bad, because [reason]

## Links
- [Related ADR, RFC, ticket, or design doc]
- [Supersedes ADR-NNN if applicable]
```

### Gold Standard Guidance
- Minimum 2 genuine options — not a rubber stamp for a pre-made decision
- Pros/Cons framed relative to decision drivers, not generic
- "Informed" stakeholders notified within 48 hours of acceptance

### Paired Prompt
→ P-DOC-02 — ADR Writer
→ P-REV-03 — Trade-off Analyzer

---

## T-ADR-03 — ADR Log / Decision Register

### Purpose
Centralized index of all ADRs for a system, domain, or enterprise. Entry point to the full decision history.

### Template

```markdown
# Architecture Decision Log — [System / Domain Name]

**Maintained by:** [Lead Architect]
**Last Updated:** YYYY-MM-DD
**Repository:** [Link to ADR folder]

## Active Decisions

| ADR ID | Title | Date | Status | Decision Domain | Owner | Supersedes |
|---|---|---|---|---|---|---|
| ADR-001 | Use PostgreSQL as Primary Datastore | 2025-01-10 | Accepted | Data | Jane Doe | — |
| ADR-002 | Adopt Event-Driven Integration via Kafka | 2025-02-14 | Accepted | Integration | John Smith | — |

## Superseded Decisions

| ADR ID | Title | Date | Status | Superseded By |
|---|---|---|---|---|
| ADR-000 | Use MySQL as Primary Datastore | 2024-11-01 | Superseded | ADR-001 |

## Pending Decisions

| Issue | Due Date | Assigned To | Priority |
|---|---|---|---|
| Select caching strategy (Redis vs Memcached) | 2026-05-01 | John Smith | High |
```

### Gold Standard Guidance
- Log must be version-controlled alongside codebase (e.g., /docs/adr/)
- Superseded ADRs remain visible — never delete, only archive
- Pending decisions have owners and due dates to prevent decision debt

---

## T-ADR-04 — Technology Selection ADR

### Purpose
Specialized ADR for technology selection decisions — platforms, frameworks, databases, message brokers, cloud services, or vendor products.

### Template

```markdown
# ADR-[NNN]: Select [Technology Category] — [Chosen Technology]

**Date:** YYYY-MM-DD | **Status:** Accepted
**Decision Makers:** [Names/Roles]
**Review Date:** [12 months from acceptance — periodic technology review]

## Problem Statement
[What technology need does this decision address?]

## Evaluation Criteria

| Criterion | Weight | Description |
|---|---|---|
| Performance | High | Throughput, latency at target scale |
| Total Cost of Ownership | High | License, infrastructure, operational cost |
| Integration Compatibility | High | Ease of integration with existing stack |
| Maturity & Community | Medium | Release history, active maintenance |
| Team Expertise | Medium | Current team familiarity and learning curve |
| Vendor Lock-in Risk | Medium | Portability, open standards, exit strategy |
| Security & Compliance | High | CVE history, compliance certifications |
| Operational Complexity | Medium | Monitoring, patching, upgrade burden |

## Options Compared

| Criterion | [Option A] | [Option B] | [Option C] |
|---|---|---|---|
| Performance | Score/Notes | Score/Notes | Score/Notes |
| Total Cost | Score/Notes | Score/Notes | Score/Notes |
| **Weighted Score** | **[X/40]** | **[X/40]** | **[X/40]** |

## Decision
**Chosen:** [Option X]
[2-3 sentence justification referencing highest-weight criteria]

## Risks of Chosen Option

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| [Risk 1] | Medium | High | [Mitigation] |

## Decommission / Migration Path
[If replacing existing technology: migration strategy, timeline, data migration approach, sunset date]

## Links
- [PoC Results / Benchmark Report]
- [Vendor Documentation]
```

### Gold Standard Guidance
- Weighted scoring must use consistent scale (1–5) applied by multiple reviewers
- PoC or benchmark results linked where available
- Review date prevents indefinite technology lock-in
- Migration path is mandatory when replacing existing technology

### Paired Prompt
→ P-AI-03 — Build vs Buy vs Borrow Evaluator
→ P-REV-03 — Trade-off Analyzer
