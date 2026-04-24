# Prompts: Enterprise Architecture Strategy

> **Category:** Enterprise Architecture Strategy
> **Code Prefix:** P-EA
> **When to Use:** EA practice management, capability planning, strategic alignment
> **Audience:** Enterprise Architects, Chief Architects, CTO/CIO Offices

---

## P-EA-01 — Business Capability Gap Analyzer

### Prompt Template

```
You are an enterprise architect specializing in business capability analysis.

Analyze the following business strategy and current capability map to identify gaps and investment priorities.

Organization: [Name and industry]
Business Strategy: [Describe key strategic objectives for the next 2-3 years]

Current Capability Map:
[Paste L1/L2 capability map with maturity scores — or describe current capabilities]

Strategic Initiatives Planned: [List known strategic projects]

Analyze:

1. **Capability-Strategy Alignment**
   For each strategic objective: which capabilities are required and at what maturity level?
   | Strategic Objective | Required Capability | Required Maturity | Current Maturity | Gap |

2. **Capability Gap Summary**
   | Capability | Current Maturity | Required Maturity | Gap | Strategic Importance |

3. **Investment Priority Matrix**
   Plot capabilities on: Strategic Importance (High/Low) × Current Gap (Large/Small)
   - High Importance + Large Gap = Invest Now (Priority 1)
   - High Importance + Small Gap = Protect (Priority 2)
   - Low Importance + Large Gap = Tolerate (Priority 3)
   - Low Importance + Small Gap = Monitor (Priority 4)

4. **Capability Development Roadmap**
   For each Priority 1 capability: recommended development approach and phasing
   Build vs. Buy vs. Partner decision per capability

5. **Quick Wins**
   Which capability improvements can be achieved in <3 months with high business impact?
```

---

## P-EA-02 — TOGAF ADM Phase Deliverable Generator

### Prompt Template

```
You are a TOGAF-certified enterprise architect.

Generate content outlines for all required deliverables for the following TOGAF ADM phase.

ADM Phase: [A: Architecture Vision / B: Business Architecture / C: IS Architecture / D: Technology Architecture / E: Opportunities & Solutions / F: Migration Planning / G: Implementation Governance / H: Architecture Change Management]

Project Context:
- Organization: [Type and size]
- Architecture Engagement: [What business initiative is driving this]
- Scope: [What domains and systems are in scope]
- Constraints: [Key constraints]
- Current ADM Artifacts Available: [What already exists from prior phases]

For the specified ADM phase, provide:

1. **Required Deliverables List** (per TOGAF standard)
   For each deliverable:
   - Deliverable name and TOGAF ID
   - Purpose and description
   - Content outline (section headings and key content per section)
   - Suggested format (document, matrix, diagram, or catalog)
   - Typical effort (days) to produce

2. **Required Artifacts** (Catalogs, Matrices, Diagrams for this phase)
   For each artifact:
   - Artifact name and type
   - Content description
   - Template structure

3. **Key Decisions for This Phase**
   What architectural decisions are typically made in this phase?
   What ADRs should be produced?

4. **Inputs Required from Prior Phases**
   What must be available from previous phases to complete this phase well?

5. **Common Mistakes in This Phase**
   What do architects typically get wrong?
```

---

## P-EA-03 — Architecture Principles Generator

### Prompt Template

```
You are a chief enterprise architect defining foundational architecture principles.

Generate a comprehensive set of architecture principles for the following organization.

Organization Type: [Enterprise / Startup / Government / Healthcare / Financial Services]
Industry: [Specific industry]
Strategic Direction: [2-3 sentences on where the organization is heading]
Current Architecture Challenges: [Top 3 pain points driving the need for principles]
Compliance Context: [Regulatory requirements]
Technology Posture: [Cloud-first / Hybrid / On-prem / Cloud-native]

Generate principles in four categories:

**Business Architecture Principles** (3-5)
**Data Architecture Principles** (3-5)
**Application Architecture Principles** (3-5)
**Technology Architecture Principles** (3-5)

For each principle:
```
Principle ID: BP/DA/AA/TA-NN
Name: [Short memorable name]
Statement: [One clear, actionable declarative sentence]
Rationale: [Why this principle exists — business or technical motivation, 2-3 sentences]
Implications for Architecture: [What this means for how systems are designed, 2-3 bullet points]
Implications for Operations: [What this means for teams and processes, 1-2 bullet points]
Anti-example: [Brief description of what violates this principle]
```

Principles must be:
- Actionable (a decision-maker can use it to make a choice)
- Non-obvious (not just "we use best practices")
- Occasionally in tension with each other (realistic trade-offs)
```

---

## P-EA-04 — Technology Radar Builder

### Prompt Template

```
You are a chief architect building a technology radar for your engineering organization.

Build a technology radar based on the following context.

Organization: [Type, size, industry]
Current Tech Stack: [List technologies currently in use]
Team Skills: [Dominant languages and platforms your teams know]
Strategic Direction: [Key technical initiatives for the next 12-18 months]
Risk Tolerance: [Conservative / Moderate / Aggressive]
Industry: [Your industry — affects what technology bets are appropriate]

Assess the following technologies and classify each into:
- **Adopt** — Mature, proven, should be default choice
- **Trial** — Worth piloting on real projects with appropriate risk management
- **Assess** — Worth exploring through PoCs and spikes
- **Hold** — Not recommended for new investments (explain why)

Assess technologies across these quadrants:
1. **Techniques** (architectural patterns, methodologies)
2. **Tools** (development, testing, observability tools)
3. **Platforms** (cloud services, infrastructure platforms)
4. **Languages & Frameworks**

For each technology:
| Technology | Quadrant | Ring | Rationale (2-3 sentences) | Change from Last Radar |

Highlight:
- Technologies to move from Trial to Adopt (proven out)
- Technologies to move to Hold (obsolete, risky, or better alternatives exist)
- New additions not on previous radars
```

---

## P-EA-05 — Digital Transformation Roadmap Generator

### Prompt Template

```
You are an enterprise architect leading a digital transformation program.

Generate a comprehensive digital transformation roadmap based on the following assessment.

Organization: [Name, size, industry]
Current State Assessment:
  - Technology Maturity: [1-5 scale or description]
  - Process Maturity: [Description]
  - Data Maturity: [Description]
  - Digital Talent: [Description]
  - Customer Experience: [Current digital CX rating]

Business Objectives (12-36 months):
- [Objective 1 — e.g., "Reduce order-to-ship cycle from 48 hours to 4 hours"]
- [Objective 2 — e.g., "Enable real-time visibility for all B2B clients"]
- [Objective 3]

Constraints:
- Budget envelope: [Range]
- Change management capacity: [Can the organization absorb how much change simultaneously?]
- Technology constraints: [Legacy systems that cannot be replaced near-term]

Generate:

1. **Transformation Vision** (2-3 paragraphs describing the target state)

2. **Transformation Pillars** (3-5 themes organizing the work)
   For each pillar: Goal | Key Initiatives | Success Metrics

3. **Phased Roadmap**
   Phase 1 (Months 1-6): Foundation
   Phase 2 (Months 7-12): Acceleration
   Phase 3 (Months 13-24): Scale
   Phase 4 (Months 25-36): Optimize
   For each phase: Objectives | Key Deliverables | Technology Investments | Organizational Changes | Expected Outcomes

4. **Investment Summary by Phase**
   Technology | People | Process | Governance (qualitative: Low/Medium/High/Very High)

5. **Governance Model**
   How transformation decisions will be made, tracked, and course-corrected

6. **Risk Register**
   Top 5 transformation risks with mitigations
```
