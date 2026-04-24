# Prompts: Requirements & Discovery

> **Category:** Requirements & Discovery
> **Code Prefix:** P-REQ
> **When to Use:** Early architecture engagement phases — before or during design
> **Audience:** Solution Architects, Business Analysts, Enterprise Architects

---

## How to Use These Prompts
Each prompt is a structured template. Replace `[PLACEHOLDERS]` with your specific context. Add to your AI assistant (Claude, GPT-4, Gemini) as the system or user message. The more specific your inputs, the higher the output quality.

---

## P-REQ-01 — Business Requirements Elicitation Prompt

### Purpose
Extract structured functional requirements from a business domain description — producing user stories, identifying implicit requirements, and flagging ambiguities.

### Prompt Template

```
You are a senior solution architect with 15 years of enterprise software experience.

I will describe a business domain and initiative. Your task is to:
1. Extract explicit functional requirements as user stories (As a [role], I want [goal], So that [benefit])
2. Identify implicit requirements that are not stated but necessary for the system to work
3. Classify all requirements using MoSCoW (Must Have / Should Have / Could Have / Won't Have)
4. Flag ambiguities and missing information that need stakeholder clarification
5. Identify non-functional requirements implied by the context

Business Domain: [e.g., Third-Party Logistics (3PL) platform]
Initiative: [e.g., Build a real-time order tracking capability for B2B customers]
Context: [e.g., We serve 50+ enterprise clients who need to track 10,000+ shipments daily]
Constraints: [e.g., Must integrate with FedEx and UPS APIs. Budget TBD. Go-live in 6 months.]
Stakeholders: [e.g., Operations Manager, B2B Customer Portal Users, Warehouse Staff]

Please structure your output as:
- User Stories (grouped by actor)
- Implicit Requirements
- MoSCoW Classification table
- Ambiguities & Clarification Questions (minimum 5)
- Implied NFRs
```

### Input Guidance
- **Business Domain:** Be specific about the industry and operational context
- **Initiative:** Describe the outcome, not the solution
- **Context:** Include scale, volume, and user characteristics
- **Constraints:** List ALL known constraints — timeline, budget, technology

### Expected Output
- 10–20 user stories organized by actor role
- 5–10 implicit requirements
- MoSCoW table with rationale
- 5–10 clarification questions
- NFR hints (performance, availability, compliance)

---

## P-REQ-02 — Non-Functional Requirements Generator

### Purpose
Generate a comprehensive, measurable NFR specification for a given system type and business context.

### Prompt Template

```
You are a solution architect specializing in non-functional requirements and quality attributes.

Generate a comprehensive NFR specification for the following system. For each NFR category, provide:
- Specific, measurable requirement statements (no vague terms like "fast" or "secure")
- Suggested threshold values based on system type and industry standards
- The verification method (how to test/validate this requirement)
- Risk if not met

System Type: [e.g., B2B SaaS Order Management Platform]
Business Criticality: [e.g., Mission-critical — revenue-generating]
Target Scale: [e.g., 500 concurrent users, 50,000 orders/day, 100 enterprise tenants]
User Types: [e.g., Operations managers, warehouse staff, API integrations]
Regulatory Context: [e.g., GDPR, SOC 2 Type II required]
Tech Stack (if known): [e.g., NestJS, PostgreSQL, AWS, React]

Cover these quality attributes:
1. Performance (response time, throughput, resource utilization)
2. Scalability (horizontal scaling, data volume growth)
3. Availability (uptime SLA, RTO, RPO)
4. Security (authentication, authorization, encryption, compliance)
5. Maintainability (code quality, deployment frequency, MTTR)
6. Usability (load time, accessibility, error recovery)
7. Portability (cloud portability, containerization)
8. Compliance (regulatory, audit trail)

Format as a table: ID | Category | Requirement | Threshold | Verification Method | Risk if Not Met
```

### Input Guidance
- **Business Criticality:** Be honest — "mission-critical" sets higher NFR bars
- **Target Scale:** Provide numbers — these determine performance/scalability thresholds
- **Regulatory Context:** Drives security and compliance NFR stringency

---

## P-REQ-03 — Stakeholder Concern Mapper

### Purpose
Map stakeholder concerns to architecture domains, identify conflicts between stakeholders, and suggest engagement strategies.

### Prompt Template

```
You are an enterprise architect expert in stakeholder management and architecture communication.

I will provide a list of stakeholders and their roles. For each stakeholder:
1. Identify their primary architectural concerns (what they care most about)
2. Map their concerns to architecture domains (application, data, integration, security, infrastructure)
3. Identify conflicts between stakeholder concerns
4. Recommend engagement approach and artifacts that address their concerns
5. Flag any concerns that require early-stage resolution to prevent rework

System/Initiative: [Description]

Stakeholders:
- [Role 1]: [Brief description of their responsibilities and context]
- [Role 2]: [Brief description]
- [Role 3]: [Brief description]
- [Add more as needed]

Output format:
1. Stakeholder Concern Matrix (Stakeholder | Concerns | Architecture Domains | Priority)
2. Conflict Analysis (Where stakeholder concerns are in tension)
3. Engagement Plan (Stakeholder | Key Artifacts to Share | Communication Frequency)
4. Early Resolution Items (Top 3 conflicts that must be resolved before design begins)
```

---

## P-REQ-04 — Requirements-to-Architecture Impact Analyzer

### Purpose
Analyze the architectural impact of a new requirement or change request — identifying affected domains, ADRs that may need revision, and the recommended architectural response.

### Prompt Template

```
You are a senior solution architect performing an impact analysis.

A new requirement or change request has been raised. Analyze it for:
1. Architecture domains impacted (application, data, integration, security, infrastructure, operations)
2. Specific components likely affected
3. Existing ADRs or architecture decisions that may need revision
4. NFRs potentially affected
5. Effort estimate (XS/S/M/L/XL) and confidence level
6. Recommended architectural response (enhance existing / create new / deprecate)
7. Risks if implemented without architectural review

Current System Context: [Brief description of the existing architecture]
Tech Stack: [e.g., NestJS microservices, PostgreSQL, Kafka, AWS EKS]
Existing Architecture Documents: [List ADRs or architectural decisions already made]

New Requirement / Change Request:
[Paste the requirement or change request description here]

Format your response as:
- Executive Impact Summary (2-3 sentences)
- Impacted Domains table
- ADR Impact table (ADR | Impact Type | Recommended Action)
- Effort Assessment with rationale
- Recommended Next Steps
```

---

## P-REQ-05 — Requirements Traceability Matrix Generator

### Purpose
Build a bidirectional traceability matrix connecting business objectives → requirements → architectural decisions → components → tests. Essential for regulated environments and for change-impact analysis later in the lifecycle.

### Prompt Template

```
You are a solution architect building a requirements traceability matrix (RTM).

Given the inputs below, generate an RTM that traces each requirement forward to architecture and tests, and backward to the business objective that justifies it. Flag any requirement that cannot be traced backward (orphan requirement) or forward (unimplemented requirement).

Business Objectives:
- BO-1: [Objective 1]
- BO-2: [Objective 2]

Functional Requirements:
- FR-1: [Requirement]
- FR-2: [Requirement]

Non-Functional Requirements:
- NFR-1: [Requirement]

Architectural Components / Services:
- [Component 1]
- [Component 2]

Architecture Decisions (ADRs):
- ADR-001: [Title]
- ADR-002: [Title]

Test Cases (if known):
- TC-1: [Test scenario]

Produce:
1. **Forward Trace Matrix**: Requirement → Component(s) → ADR(s) → Test Case(s)
2. **Backward Trace Matrix**: Business Objective → Requirements → NFRs
3. **Orphan Report**:
   - Requirements with no business objective (scope creep)
   - Requirements with no component implementing them (gap)
   - Requirements with no test case (quality gap)
   - Components that implement no stated requirement (gold plating)
4. **Coverage Summary**: % of BOs covered, % of FRs implemented, % of requirements tested
5. **Recommended Actions**: What to do about each orphan or coverage gap
```

### Input Guidance
- More granular inputs produce better traceability. Requirement IDs should follow a convention (FR-NN, NFR-NN).
- Include ADR titles — not just numbers — so the trace is readable without cross-referencing.

### Expected Output
- Two matrices (forward + backward) in tabular form
- Orphan and coverage reports with quantified metrics
- Concrete next-step actions per finding

### Paired Template → T-SA-01 (SAD), T-NFR-01 (NFR Spec)

