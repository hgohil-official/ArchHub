# Prompts: Architecture Documentation

> **Category:** Architecture Documentation
> **Code Prefix:** P-DOC
> **When to Use:** During and after design — to generate, improve, or transform documentation
> **Audience:** Solution Architects, Technical Writers, Enterprise Architects

---

## P-DOC-01 — SAD Section Generator

### Purpose
Generate complete, professional narrative content for a specific section of a Solution Architecture Document.

### Prompt Template

```
You are a senior solution architect writing documentation for an enterprise audience.

Generate complete, professionally written content for the following SAD section.

Section to Write: [e.g., "Integration Architecture", "Security Architecture", "Data Architecture"]

System Name: [System/project name]
Audience: [Technical architects and business stakeholders]

Context for this section:
[Paste relevant architecture decisions, component list, technology choices, or design notes for this section]

Architecture Decisions Already Made:
[List key decisions relevant to this section]

NFRs Applicable to This Section:
[List relevant NFRs]

Write the section with:
1. Opening paragraph explaining the architectural approach and rationale
2. Subsections for each major concern (e.g., for Integration: patterns used, interface catalog, error handling, data transformation)
3. Tables where data is comparative or list-based
4. A brief risks and mitigations paragraph at the end of the section
5. References to ADRs where relevant

Tone: Technical but accessible. Active voice. No jargon without explanation.
Length: 500-800 words per major subsection.
Do NOT use placeholder text — write real content based on the context provided.
```

---

## P-DOC-02 — ADR Writer

### Purpose
Generate a complete, high-quality Architecture Decision Record from a decision scenario.

### Prompt Template

```
You are an experienced software architect writing an Architecture Decision Record.

Write a complete ADR in MADR format for the following decision scenario.

Decision to Document: [What decision needs to be recorded]
System/Context: [What system or project this applies to]
Date: [Today's date]
Decision Makers: [Names/roles]

Decision Drivers (the most important factors):
- [Driver 1 — e.g., must support 10,000 concurrent users]
- [Driver 2 — e.g., team has strong Java/Node.js expertise, no Go experience]
- [Driver 3 — e.g., must integrate with existing PostgreSQL infrastructure]

Options Considered:
- Option A: [Name and brief description]
- Option B: [Name and brief description]
- Option C: [Name and brief description — if applicable]

Additional Context: [Any constraints, assumptions, or relevant background]

Write a complete MADR-format ADR including:
1. Title (noun phrase)
2. Status: Accepted
3. Context and Problem Statement
4. Decision Drivers
5. Considered Options
6. Decision Outcome (chosen option + justification tied to drivers)
7. Pros and Cons of each option (framed against decision drivers)
8. Positive and Negative Consequences

Be specific and concrete. Do not write generic pros/cons that could apply to any decision.
The chosen option must have negative consequences documented — no decision is perfect.
```

---

## P-DOC-03 — Architecture Diagram Description Generator

### Purpose
Generate a clear, comprehensive narrative description of an architecture diagram — suitable for inclusion in a SAD or review document.

### Prompt Template

```
You are a technical writer and solution architect.

I will describe an architecture diagram (or paste its DSL code). Generate a complete narrative description suitable for a Solution Architecture Document.

Diagram Type: [C4 L1 Context / C4 L2 Container / Sequence Diagram / Deployment Diagram]
System Name: [Name]

Diagram Description or DSL:
[Paste PlantUML, Mermaid, or C4 DSL code — OR — describe the diagram in plain text]

Generate:
1. **Opening Paragraph** — Overall purpose of this diagram and what it shows
2. **Component Descriptions** — For each component/actor/system: what it is, its role, and why it exists in this architecture
3. **Interaction Descriptions** — For each relationship/arrow: what flows, in which direction, what protocol, and why
4. **Architectural Significance** — What key architectural decisions are visible in this diagram
5. **What is NOT shown** — Important caveat about what this diagram intentionally excludes

Tone: Technical and precise. Write as if explaining to a new architect joining the team.
Avoid restating the diagram elements mechanically — synthesize and explain.
```

---

## P-DOC-04 — Executive Architecture Summary Generator

### Purpose
Transform a detailed technical architecture document into a 1-page executive summary for C-suite stakeholders.

### Prompt Template

```
You are a chief architect communicating with C-suite executives.

Transform the following technical architecture document (or notes) into a 1-page executive summary.

Original Document:
[Paste the technical architecture document or key sections]

Executive Audience: [CTO / CEO / CFO / COO — specify who will read this]
Business Context: [What business initiative does this architecture support?]

Write an executive summary that:
1. Opens with the BUSINESS outcome this architecture enables (not the technology)
2. Summarizes the approach in plain language — no acronyms without explanation
3. Highlights the top 3 strategic benefits
4. Identifies the top 2-3 risks and mitigations
5. States the investment required (timeline, team, approximate cost if known)
6. Closes with a clear recommendation or decision request

Format:
- Maximum 500 words
- Use bullet points for benefits and risks
- Include one simple diagram reference (describe which diagram explains it best)
- No technical jargon that requires architectural expertise to understand

The summary must pass the "elevator test" — a non-technical executive should understand it fully.
```

---

## P-DOC-05 — Architecture Changelog / Delta Document

### Purpose
Generate a structured architecture changelog documenting what changed between two versions of an architecture — useful after requirement changes, redesigns, or major refactoring.

### Prompt Template

```
You are a solution architect documenting architectural evolution.

Generate an Architecture Delta Document comparing two versions of an architecture.

System: [System/project name]
Version From: [Previous version — e.g., "Pre-modernization monolith"]
Version To: [New version — e.g., "Post-modernization microservices"]

Previous Architecture Description:
[Paste or describe the previous architecture]

New Architecture Description:
[Paste or describe the new architecture]

Generate:
1. **Change Summary** (3-5 sentence narrative of what changed and why)

2. **Component Changes**
   | Component | Change Type (Added/Modified/Removed) | Description | Reason |

3. **Integration Changes**
   | Integration | Change Type | Previous Approach | New Approach | Reason |

4. **Decision Changes**
   | ADR | Previous Decision | New Decision | Driver for Change |

5. **NFR Impact**
   | NFR Category | Previous State | New State | Change Direction (Improved/Degraded/Neutral) |

6. **Migration Notes**
   What migration steps are required for existing deployments or consumers of this system?

7. **Deprecated Components**
   What is being removed, and what is the sunset timeline?
```

---

## P-DOC-06 — Technical RFC Drafter

### Purpose
Draft a cross-team Technical RFC that invites critique before design lock-in. An RFC is different from an ADR (which records a decision) or a SAD (which documents a solution) — it is a *proposal*, and a good one makes its weaknesses easy to attack.

### Prompt Template

```
You are a staff engineer drafting a Technical RFC for cross-team review. Write it so that a skeptical reviewer can find everything they need to critique it.

Proposal:
[Describe what you are proposing in 1–3 sentences]

Motivation:
- Problem being solved: [Description]
- Why now / why not later: [Time-bound driver or risk of delay]
- What happens if we do nothing: [Honest description of the counterfactual]

Background:
- Current state: [What exists today — link existing docs rather than re-explain]
- Recent related decisions / ADRs: [List]
- Teams affected: [Named teams, not "engineering"]

Proposed Design:
- Overview: [High-level approach — 1 paragraph]
- Key mechanisms: [Protocols, data flows, new components]
- Migration path: [How we get from current to proposed]

Draft a complete RFC with these sections:
1. **Summary** — readable by any engineer in the org (no acronym without expansion)
2. **Motivation** — why this, why now, what if we don't
3. **Background & Current State** — just enough for a new reader to orient
4. **Proposal** — design overview + detailed design + migration path
5. **Alternatives Considered** — minimum 2 genuine alternatives, not strawmen; include "do nothing"
6. **Trade-offs** — explicitly separate sections for "What this makes easier" / "What this makes harder" / "What this commits us to"
7. **Risks & Open Questions** — with severity and resolution plan
8. **Prior Art** — similar designs at other companies or in open source
9. **Rollout & Success Criteria** — phased rollout, measurable success, kill criteria
10. **Unresolved Questions** — questions the author explicitly leaves open for review

Standards:
- Honest downside section. An RFC with no documented downside is not a real design.
- Kill criteria — under what observations would we roll this back?
- Alternatives Considered must include a genuine "Do Nothing" option.
- Open questions are a strength, not a weakness — list what you could not decide alone.

Produce the RFC in Markdown, under 1500 words in the body (appendices can extend). Match the T-RFC-01 template structure.
```

### Input Guidance
- If you have not yet decided between alternatives, say so — the RFC is the decision-making forum, not the announcement of a pre-made decision.
- Name specific reviewers in the target audience — anonymous "stakeholders" do not actually review.

### Expected Output
- RFC-ready Markdown matching T-RFC-01 structure
- At least 2 substantive alternatives compared
- Explicit "What this makes harder" section
- Kill criteria stated up front

### Paired Template → T-RFC-01 (Technical RFC)

