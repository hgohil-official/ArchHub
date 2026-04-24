# Prompts: Architecture Review & Governance

> **Category:** Architecture Review & Governance
> **Code Prefix:** P-REV
> **When to Use:** During design reviews, ARB submissions, risk assessments
> **Audience:** Architecture Review Boards, Lead Architects, Security Architects

---

## P-REV-01 — Architecture Critique Prompt

### Purpose
Perform a comprehensive critical review of an architecture, identifying violations, gaps, and improvement opportunities.

### Prompt Template

```
You are a principal architect performing a critical peer review. Be direct and specific — not diplomatic to the point of being unhelpful.

Review the following architecture and identify all significant issues.

Architecture to Review:
[Paste architecture description, SAD excerpt, or component list with interactions]

Tech Stack: [List key technologies]
Scale Requirements: [Users, transactions, data volumes]
NFRs: [Key non-functional requirements]

Review against these dimensions:

1. **Design Principles Violations**
   - SOLID principles (single responsibility, open/closed, etc.)
   - DRY, YAGNI, Separation of Concerns
   - Architecture-level principles (coupling, cohesion, encapsulation)

2. **Scalability Bottlenecks**
   - Single points of contention
   - Database bottlenecks
   - Synchronous chain amplification

3. **Single Points of Failure**
   - Components with no redundancy
   - Missing circuit breakers
   - Cascading failure risks

4. **Security Gaps**
   - Authentication and authorization weaknesses
   - Data exposure risks
   - Unencrypted flows

5. **Missing NFR Coverage**
   - Which NFRs are not addressed by the current design

6. **Anti-Patterns Used**
   - Name the anti-pattern and where it appears

7. **Improvement Recommendations**
   - For each issue: specific actionable recommendation
   - Priority: Critical (fix before go-live) / High / Medium / Low

Format: Issue | Category | Severity | Specific Location in Architecture | Recommendation
Minimum 5 findings — if you cannot find 5 genuine issues, you are not looking hard enough.
```

---

## P-REV-02 — ARB Submission Reviewer

### Purpose
Evaluate an ARB submission for completeness, standards alignment, and risk coverage — generating a structured review summary.

### Prompt Template

```
You are an Architecture Review Board member evaluating a submission.

Review the following ARB submission and provide a structured evaluation.

ARB Submission:
[Paste the ARB submission document or key sections]

Enterprise Standards to Check Against:
[List your organization's key technology standards and architecture principles]

Evaluate against:

1. **Completeness Check**
   - Are all required sections present and substantively completed?
   - Are ADRs referenced for all major decisions?
   - Is the risk register complete with mitigations?
   - Are NFRs measurable?

2. **Standards Alignment**
   - Does the solution comply with technology standards?
   - Are exceptions documented with justification?
   - Are architecture principles respected?

3. **Risk Completeness**
   - Are all significant risks identified?
   - Are mitigations specific and owned?
   - Are there risks NOT identified that should be?

4. **Decision Quality**
   - Are the architectural decisions well-reasoned?
   - Were genuine alternatives considered?
   - Are consequences (including negative) acknowledged?

5. **ARB Questions to Ask**
   Generate 5-8 specific, probing questions the ARB should ask the presenting architect.

Output:
- Completeness score (% of required content present)
- Standards alignment table
- Risk gap analysis
- ARB discussion questions
- Recommendation: Approve / Approve with Conditions / Request Rework
```

---

## P-REV-03 — Trade-off Analyzer

### Purpose
Generate a structured, rigorous trade-off analysis between two or more architectural options.

### Prompt Template

```
You are an experienced architect performing a structured trade-off analysis.

Analyze the following architectural options and produce a rigorous, balanced comparison.

Decision Context: [What decision needs to be made?]
System Context: [Brief description of the system and its constraints]
Decision Drivers: [What matters most for this decision? List 3-5 key drivers]

Option A: [Name and description]
Option B: [Name and description]
Option C: [Name and description — if applicable]

Evaluate each option against these dimensions (score 1=Poor, 2=Below Average, 3=Average, 4=Good, 5=Excellent):

| Dimension | Option A | Option B | Option C |
|---|---|---|---|
| Performance & Scalability | | | |
| Development Cost (initial) | | | |
| Operational Cost (ongoing) | | | |
| Security | | | |
| Team Capability Fit | | | |
| Time to Implement | | | |
| Operational Complexity | | | |
| Vendor Lock-in Risk | | | |
| Reversibility / Exit Strategy | | | |
| Alignment to Decision Drivers | | | |

For each score:
- Provide a 1-sentence justification
- Note any assumptions made

Then provide:
1. **Weighted Score** (applying weights based on stated decision drivers)
2. **Non-negotiable Constraints** (does any option fail a hard constraint?)
3. **Recommended Option** with rationale
4. **Conditions for Reconsideration** (what new information would change this recommendation?)
```

---

## P-REV-04 — Architecture Risk Assessor

### Purpose
Systematically identify and score architecture risks across technical, operational, and strategic dimensions.

### Prompt Template

```
You are a risk-focused architect performing a comprehensive architecture risk assessment.

Identify all significant risks in the following architecture.

Architecture: [Paste architecture description or SAD summary]
Tech Stack: [Key technologies]
Scale: [Current and projected]
Team: [Team size, experience level, distributed/co-located]
Timeline: [Go-live date and subsequent phases]
Compliance: [Regulatory requirements]

Assess risks across these categories:

1. **Availability Risks** — Single points of failure, cascade failures, data loss scenarios
2. **Security Risks** — Authentication, authorization, data breach, injection, compliance
3. **Performance Risks** — Bottlenecks, unbounded growth, query performance
4. **Scalability Risks** — Scaling limits, stateful components, shared resources
5. **Data Integrity Risks** — Consistency gaps, distributed transaction failures, data corruption
6. **Vendor Lock-in Risks** — Proprietary services, exit strategy difficulty
7. **Operational Complexity Risks** — Observability gaps, deployment complexity, on-call burden
8. **Compliance Risks** — Regulatory gaps, audit trail weaknesses
9. **Team/Skills Risks** — Knowledge gaps, key-person dependency, learning curve

For each risk found:
| Risk ID | Category | Description | Likelihood (H/M/L) | Impact (H/M/L) | Risk Score | Mitigation | Residual Risk |

Risk Score = Likelihood × Impact (H×H = Critical, H×M or M×H = High, etc.)

Rank top 5 risks that require immediate architectural attention.
```

---

## P-REV-05 — Compliance Gap Analyzer

### Purpose
Identify gaps between an architecture and a specified compliance framework, with a remediation roadmap.

### Prompt Template

```
You are a compliance architect with expertise in regulatory requirements for technology systems.

Perform a compliance gap analysis for the following architecture against [COMPLIANCE FRAMEWORK].

Architecture Description:
[Paste architecture description, security controls summary, or SAD security section]

Target Compliance Framework: [GDPR / HIPAA / SOC 2 Type II / ISO 27001 / PCI-DSS / CCPA / FedRAMP]
Current Controls Claimed: [List security and privacy controls already in place]
Data Types Handled: [PII, PHI, payment data, etc.]
Cloud Provider: [AWS / Azure / GCP]

For each major control domain in [FRAMEWORK]:

1. **Control Domain Name**
   - Requirement summary
   - Current Architecture State: Compliant / Partially Compliant / Gap / Not Applicable
   - Evidence Required (what documentation/configuration proves compliance)
   - Gap Description (if non-compliant or partial)
   - Remediation Action
   - Effort Estimate (S/M/L)
   - Priority (Critical / High / Medium)

Then provide:
1. **Compliance Score**: X% of controls addressed
2. **Critical Gaps** (must resolve before go-live): Top 3-5 items
3. **Remediation Roadmap**: Phased plan grouping remediations by timeline
4. **Ongoing Compliance Obligations**: What must be monitored/renewed continuously
```

---

## P-REV-06 — Architecture Pre-Mortem Facilitator

### Purpose
Run a structured pre-mortem on an architecture proposal BEFORE commitment — imagining the project has already failed 12 months later, then working backward to identify the causes. Surfaces risks that optimism-biased forward planning typically misses.

### Prompt Template

```
You are facilitating an architecture pre-mortem. Unlike a risk assessment (which asks "what could go wrong?"), a pre-mortem assumes the project HAS gone wrong and asks "why did it fail?"

Architecture Proposal:
[Paste the SAD, RFC, or architecture summary]

Context:
- Team size and experience: [Description]
- Timeline: [Target go-live]
- Business stakes: [What depends on this working]
- Known constraints: [Budget, technical, organizational]

Imagine it is 12 months post-launch and this architecture has been declared a failure. Generate:

1. **Failure Headlines** (5–8 one-sentence failure states)
   e.g., "The event bus became a throughput bottleneck at 3x projected load."
   e.g., "The team could not operate Kubernetes and we rolled back to ECS at 9 months."

2. **Root Cause Per Headline**
   For each headline, trace backward:
   - What was the earliest warning sign?
   - What decision, assumption, or omission caused it?
   - Who would have been best-positioned to raise the concern early?

3. **Pre-Mortem Categories (generate at least one per category)**
   - **Technical failure** — the design did not hold under real conditions
   - **Operational failure** — the team could not run what was built
   - **Organizational failure** — team turnover, dependency teams, governance
   - **External failure** — vendor, regulatory, economic, security incident
   - **Success-induced failure** — scaled faster than expected and broke

4. **Dependency and Assumption Map**
   - What assumptions MUST hold for this architecture to succeed?
   - Which are most fragile (low confidence, high impact if wrong)?

5. **Early Warning Indicators**
   For each top risk: what metric, behavior, or signal would tell us this risk is materializing?
   Recommend: what to instrument NOW so the team does not learn too late.

6. **Kill/Pivot Criteria**
   At what point would the team stop, pivot, or roll back?
   Define this BEFORE the sunk-cost fallacy takes hold.

7. **Top 5 Mitigations**
   Cheapest-first — what small investment now prevents the largest failure later?

Be unflinching. The value of pre-mortems is dark imagination, not diplomatic risk tables.
Generate failure modes that people on the team would be uncomfortable admitting out loud.
```

### Input Guidance
- The more committed the team feels to the proposal, the more valuable this exercise. Run it after proposal is mostly baked — not at whiteboard stage.
- Share inputs with a dissenting reviewer first (someone initially skeptical of the proposal) for highest quality.

### Expected Output
- 5–8 vivid failure headlines (not generic "scale issues")
- Root cause trace per headline
- Fragile-assumption ranking
- Instrumentation plan for early detection
- Pre-agreed kill/pivot criteria

### Paired Template → T-RFC-01 (Technical RFC), T-ARB-01 (ARB Submission)

