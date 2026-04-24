# Templates: Architecture Review & Governance

> **Category:** Architecture Review & Governance
> **Code Prefix:** T-ARB
> **Framework Alignment:** TOGAF Phase F, ISO/IEC 42010, AWS Well-Architected
> **Audience:** Architecture Review Boards, Enterprise Architects, Solution Architects

---

## T-ARB-01 — Architecture Review Board (ARB) Submission Template

### Purpose
Standard submission package for formal ARB review and approval.

### Sections to Cover

| Section | Content |
|---|---|
| 1. Executive Summary | 3-5 sentences describing initiative, approach, decision requested |
| 2. Scope | Systems impacted, capabilities impacted, go-live date, budget range |
| 3. Key Architectural Decisions | Decision | Options | Selected | ADR Reference |
| 4. Alignment with Enterprise Standards | Standard | Compliance (✅/⚠️/❌) | Notes |
| 5. NFR Summary | Category | Requirement | How Addressed |
| 6. Risk Assessment | Risk | Likelihood | Impact | Mitigation |
| 7. Options Considered | Narrative of top 2-3 alternatives and decision rationale |
| 8. Recommendation | Clear approval request with any conditions |
| ARB Decision Section | Decision (Approved/Conditional/Deferred/Rejected) + Chair signature |

### Gold Standard Guidance
- Submit to ARB members at least 5 business days before review
- Non-compliance entries must have remediation plan with target date
- ADR references must link to actual documents

### Paired Prompt → P-REV-02 — ARB Submission Reviewer

---

## T-ARB-02 — Architecture Review Record

### Purpose
Documents the outcome of an architecture review session — findings, concerns, and action items for traceability.

### Sections to Cover
- Project info, review date, type, participants
- Overall Assessment (Approved / Approved with Minor Findings / Requires Rework / Rejected)
- Summary Statement (2-3 sentences)
- Critical Findings table (must resolve before go-live): Finding ID | Domain | Description | Recommendation | Owner | Due Date
- Major Findings table (must resolve or formally accept risk)
- Minor Findings table (recommended improvements)
- Commendations (positive aspects worth recognizing)
- Multi-role sign-off section

---

## T-ARB-03 — Architecture Review Checklist

### Purpose
Structured checklist ensuring comprehensive coverage during reviews. Prevents important considerations from being overlooked.

### Checklist Categories
1. **Strategic Alignment** — principles respected, standards applied, roadmap alignment
2. **Technical Feasibility** — PoC completed, integration points validated
3. **Scalability & Performance** — measurable NFRs, load testing, auto-scaling, DB optimization
4. **Security & Compliance** — threat model, auth/authz, encryption at rest/transit, PII, secrets management
5. **Reliability & Resilience** — SPOFs mitigated, RTO/RPO defined, circuit breakers, DR runbook
6. **Observability** — structured logging, golden signals metrics, alerting, distributed tracing
7. **Cost Management** — cost estimate, optimization strategies, monitoring
8. **Documentation** — SAD/HLD complete, ADRs exist, deployment docs planned

### Output: Pass / Conditional Pass / Fail with finding summary

---

## T-ARB-04 — Architecture Compliance Assessment

### Purpose
Formal assessment of a solution's compliance against enterprise principles and standards. Used for periodic portfolio reviews or migration gate checks.

### Sections to Cover
- **Principles Compliance** table: Principle | Status (Compliant/Exception/Non-Compliant) | Evidence | Deviation Justification | Remediation Plan
- **Standards Compliance** table: Standard | Status | Notes
- **Compliance Score**: X of Y principles compliant (X%)
- Chief Architect sign-off with date

### Gold Standard Guidance
- Non-compliant items require remediation plan with named owner and date
- Exception items require ARB-approved waiver reference
- Assessed annually or on major release boundaries
