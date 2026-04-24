# Templates: Technical RFC (Request for Comments)

> **Category:** Technical RFC
> **Code Prefix:** T-RFC
> **Framework Alignment:** IETF RFC process, Rust RFC, Python PEP, Google Design Docs
> **Audience:** Staff+ Engineers, Solution Architects, Principal Architects

---

## T-RFC-01 — Technical RFC Template

### Purpose
A lightweight alternative to formal SAD/HLD for cross-team proposals. Used when a change affects multiple teams, introduces a new pattern, or needs explicit discussion before design lock-in. An RFC is a *proposal* — it invites critique before commitment.

### When to Use RFC vs. ADR vs. SAD
| Artifact | Scope | Timing | Audience |
|---|---|---|---|
| **ADR** | One decision | At the moment of decision | Team |
| **RFC** | One design proposal | Before a decision is locked in | Multiple teams / reviewers |
| **SAD** | Whole solution | After key decisions made | All stakeholders |

### Template

```markdown
# RFC-[NNN]: [Concise Title]

**Author:** [Name(s)] | **Sponsor:** [EM / Architect]
**Status:** [Draft | Under Review | Accepted | Rejected | Withdrawn | Superseded by RFC-NNN]
**Created:** YYYY-MM-DD | **Target Decision Date:** YYYY-MM-DD
**Reviewers:** [Required reviewers — named, not "engineering"]

## 1. Summary
[One paragraph — what you are proposing. Readable by any engineer in the org.]

## 2. Motivation
- **What problem does this solve?**
- **Why now? Why not later?**
- **What happens if we do nothing?**

## 3. Background & Current State
[What does a reader need to know about the existing system to understand the proposal?
Link to existing ADRs, code, diagrams. Do not re-explain things that are already documented — link.]

## 4. Proposal
### 4.1 Design Overview
[C4 L2 diagram or sequence diagram]

### 4.2 Detailed Design
[Concrete specifications — API contracts, data models, wire formats, failure modes]

### 4.3 Migration Path
[How does the existing system transition to the new one?
Is there a compatibility window? A flag? A big-bang cutover?]

## 5. Alternatives Considered
### Alternative A: [Name]
[1–2 paragraph description, followed by pros/cons]

### Alternative B: [Name]
[Same structure]

### Why Not [Do Nothing]
[Explicitly address the "keep the status quo" option]

## 6. Trade-offs & Consequences
### What this makes easier
- [Capability or workflow that becomes possible or simpler]

### What this makes harder
- [Honest accounting of the downside — every design has one]

### What this commits us to
- [Maintenance burden, operational skill required, vendor dependency]

## 7. Risks & Open Questions
| Risk / Question | Severity | Owner | Resolution Plan |
|---|---|---|---|

## 8. Prior Art
- [Link to similar designs at other companies, in open source, or in internal systems]

## 9. Rollout & Success Criteria
- **Phase 1:** [What ships first, to whom, by when]
- **Phase 2:** ...
- **Success looks like:** [Measurable outcomes — latency, adoption, error rate]
- **Kill criteria:** [Under what observations would we roll back this proposal]

## 10. Unresolved Questions
[Questions the author explicitly does NOT answer — to be decided during review.
Acknowledging unknowns is a strength.]

---

## Review Log
| Date | Reviewer | Comment | Resolution |
|---|---|---|---|

## Decision
**Decision Date:** YYYY-MM-DD
**Outcome:** [Accepted / Accepted with changes / Rejected / Deferred]
**Rationale:** [2–3 sentences]
**Follow-up ADRs:** [List ADRs that will be created from this accepted RFC]
```

### Gold Standard Guidance
- **Alternatives Considered is mandatory** and must include genuine options — no strawmen designed to make the proposal look inevitable
- **"What this makes harder" is a quality signal** — an RFC with no honest downside isn't a real design
- **Kill criteria forces humility** — the team commits up front to observations that would unwind the decision
- **Unresolved Questions** is where critique starts — author lists the things they could not decide alone

### Paired Prompt
→ P-DOC-06 — Technical RFC Drafter (see P-DOC-Architecture-Documentation.md)
→ P-REV-03 — Trade-off Analyzer

### Validation Checklist
- [ ] Title is a concrete noun phrase
- [ ] Motivation answers "why now?" not just "why?"
- [ ] At least 2 genuine alternatives are compared
- [ ] Honest downside is documented
- [ ] Kill criteria are stated
- [ ] Reviewers are named individuals or roles, not "the team"

---

## T-RFC-02 — RFC Review Checklist (for reviewers)

### Purpose
Standardizes the signal a reviewer gives on an RFC so authors get actionable feedback, not vibes.

### Reviewer's Structured Response

```markdown
# RFC-[NNN] Review by [Name]

## Overall Position
- [ ] **Support** — proceed as proposed
- [ ] **Support with conditions** — proceed once the conditions below are addressed
- [ ] **Block** — do not proceed until a fundamental concern is resolved
- [ ] **Defer** — I do not have enough context/time to give a position

## Strengths
- [What is strong about this proposal? Calling this out prevents defensive rewrites.]

## Concerns (Blocking)
- **[Concern 1]** — [Description, what evidence would change your mind]

## Concerns (Non-blocking)
- [Smaller issues, suggestions, nits]

## Questions
- [Things the author should clarify in the next revision]

## Alternatives Missing
- [Options you believe should be considered but weren't]
```

### Gold Standard Guidance
- Separate blocking from non-blocking concerns — otherwise everything looks blocking
- State what evidence would change your mind — prevents stalemates
- Review within the target decision window or explicitly defer — silent reviewers kill RFCs
