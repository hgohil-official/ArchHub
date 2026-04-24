# Prompts: AI-Assisted Architecture Analysis

> **Category:** AI-Assisted Architecture Analysis
> **Code Prefix:** P-AI
> **When to Use:** Deep analysis tasks, modernization planning, decision support
> **Audience:** Solution Architects, Enterprise Architects, Principal Engineers

---

## P-AI-01 — Legacy System Modernization Advisor

### Prompt Template

```
You are a senior enterprise architect specializing in legacy system modernization.

Analyze the following legacy system and recommend a modernization strategy.

Legacy System Description:
- System Name: [Name]
- Age: [Years in production]
- Technology Stack: [Languages, frameworks, databases, OS]
- Architecture Style: [Monolith / SOA / CORBA / Custom / etc.]
- Lines of Code (estimate): [LOC]
- Team Knowledge: [Who understands it, documentation state]
- Integration Landscape: [What it integrates with and how]
- Business Criticality: [Mission-critical / Important / Nice-to-have]
- Known Pain Points: [Describe the problems driving modernization]

Modernization Goals:
- [Goal 1 — e.g., "Enable independent deployment of business capabilities"]
- [Goal 2 — e.g., "Reduce infrastructure costs by 30%"]
- [Goal 3 — e.g., "Improve developer productivity — current release cycle is 3 months"]

Constraints:
- Budget: [Range]
- Timeline: [Target or constraint]
- Team: [Size, skills, risk tolerance]
- Business Continuity: [Zero downtime required / maintenance windows acceptable]

Recommend:
1. **Modernization Strategy** (Strangler Fig / Branch by Abstraction / Parallel Run / Rewrite / Big Bang)
   - Justify the recommendation
   - Explain why alternatives were not recommended

2. **Phased Execution Plan**
   Phase 1 | Phase 2 | Phase 3 (each with: goal, deliverables, duration, team, risk)

3. **Team Structure Recommendation**
   - How to organize the team for the migration
   - Skills to hire or train for

4. **Risk Assessment**
   Top 5 risks with mitigations and go/no-go gates

5. **Success Metrics**
   How to measure modernization progress and success

6. **Anti-Patterns to Avoid**
   What commonly goes wrong with this type of migration
```

---

## P-AI-02 — Tech Debt Analyzer

### Prompt Template

```
You are a principal architect performing a technical debt audit.

Analyze the following system description for architectural technical debt.

System Description:
[Describe the architecture, tech stack, age, team size, and known issues]

Development Practices (if known):
- Test coverage: [Percentage or description]
- CI/CD: [Manual / Partial automation / Full CI/CD]
- Code review: [Yes / No / Inconsistent]
- Documentation: [Outdated / Current / Non-existent]
- Dependency management: [Up to date / Behind / Untracked]

Classify and prioritize technical debt across:

1. **Architecture Debt** — Design decisions that now limit the system
2. **Code Debt** — Implementation shortcuts with long-term cost
3. **Infrastructure Debt** — Outdated or manually managed infrastructure
4. **Documentation Debt** — Missing or outdated documentation
5. **Testing Debt** — Insufficient test coverage or outdated tests
6. **Security Debt** — Unaddressed security vulnerabilities or outdated practices
7. **Dependency Debt** — Outdated or vulnerable dependencies

For each debt item found:
| Debt ID | Type | Description | Interest Rate (cost if not addressed) | Effort to Resolve | Priority | Recommended Action |

Interest Rate = business cost of leaving the debt: Low (inconvenience) / Medium (blocks new features) / High (security/stability risk) / Critical (existential risk)

Then provide:
1. **Total Debt Estimate** (qualitative: Low / Medium / High / Critical portfolio)
2. **Top 5 Priority Debt Items** with justification
3. **Debt Reduction Roadmap** (quarter-by-quarter plan)
4. **Prevention Recommendations** (how to stop accumulating new debt)
```

---

## P-AI-03 — Build vs. Buy vs. Borrow Evaluator

### Prompt Template

```
You are a solution architect evaluating a build vs. buy vs. borrow decision.

Evaluate the following capability requirement and recommend the sourcing strategy.

Capability Needed: [Describe what capability is required — e.g., "Identity and Access Management with SSO, MFA, and RBAC"]
System Context: [What system or platform needs this capability]
Organizational Context: [Industry, company size, technical maturity]
Constraints:
  - Budget: [Range or constraint]
  - Timeline: [How urgently is this needed]
  - Team Expertise: [Relevant skills available]
  - Compliance: [Any regulatory requirements for this capability]
  - Integration: [Must integrate with: list existing systems]
Strategic Importance: [Is this a core differentiator or a commodity capability?]

Evaluate three options:

**Option 1: Build (Custom Development)**
**Option 2: Buy (Commercial Off-the-Shelf or SaaS)**
  - Identify 2-3 specific vendor options: [e.g., Okta, Auth0, AWS Cognito]
**Option 3: Borrow (Open Source)**
  - Identify 2-3 specific OSS options: [e.g., Keycloak, Ory]

For each option, score (1-5) and provide reasoning:
| Criterion | Build | Buy (Best Option) | Borrow (Best Option) |
| Initial Cost | | | |
| Ongoing Cost | | | |
| Time to Implement | | | |
| Control & Flexibility | | | |
| Integration Complexity | | | |
| Long-term Maintenance | | | |
| Vendor/Community Risk | | | |
| Compliance Fit | | | |
| Strategic Fit | | | |

Provide:
1. **Recommendation** with weighted rationale
2. **Specific Product/Technology Recommendation** (not just the category)
3. **Integration Approach** for recommended option
4. **Exit Strategy** (how to change your mind later if needed)
5. **Total Cost of Ownership Estimate** (3-year horizon, rough order of magnitude)
```

---

## P-AI-04 — Architecture Interview Prep Prompt

### Prompt Template

```
You are a principal architect and engineering manager helping a candidate prepare for a senior architecture interview.

Generate comprehensive interview preparation materials for the following role.

Target Role: [Senior Solution Architect / Principal Architect / Chief Architect / Staff Engineer]
Company Type: [Startup / Scale-up / Enterprise / FAANG / Consulting]
Domain Focus: [Cloud-native / Enterprise / Fintech / E-commerce / Logistics / Healthcare]
Candidate Background: [Brief summary of candidate's experience]

Generate:

1. **Role-Specific Interview Questions** (10-15 questions)
   - System design questions (2-3 large-scale system design scenarios)
   - Architecture principles questions (4-5)
   - Trade-off and decision questions (3-4)
   - Leadership and influence questions (2-3)

2. **Model Answers** (for top 5 questions)
   - Framework for structuring the answer
   - Key points to hit
   - Common mistakes to avoid
   - What great vs. average looks like

3. **System Design Framework**
   - Step-by-step approach to tackle any system design question
   - How to clarify requirements, estimate scale, design components, discuss trade-offs

4. **Architecture Frameworks to Reference**
   - TOGAF, C4, DDD, Well-Architected — when and how to reference each

5. **Red Flags to Avoid**
   - Answers/behaviors that immediately disqualify candidates at senior levels
```

---

## P-AI-05 — System Design Problem Solver

### Prompt Template

```
You are a principal architect solving a complex system design problem with interview-grade rigor.

Solve the following system design challenge step by step.

Problem Statement: [e.g., "Design a real-time order tracking system for a 3PL platform serving 200 enterprise clients with 100,000 shipments per day"]

Step 1: Requirements Clarification
- What functional requirements must the system support?
- What are the scale requirements (users, data volume, geographic distribution)?
- What NFRs apply (latency, availability, consistency)?
- What is explicitly out of scope?

Step 2: Capacity Estimation
- Estimate read/write QPS
- Estimate storage requirements (daily and 5-year)
- Estimate bandwidth requirements
- Identify the most demanding components

Step 3: High-Level Architecture
- Propose architecture style and justification
- Identify major components with responsibilities
- Draw C4 L2 Container Diagram (in PlantUML)

Step 4: Component Deep-Dive
- Design the most critical or complex component in detail
- Data model for core entities (ERD in Mermaid)
- API design for key endpoints (OpenAPI summary)

Step 5: Scalability & Reliability Design
- How does each component scale?
- What happens when each component fails?
- Single points of failure and mitigations

Step 6: Key Trade-offs
- Consistency vs. availability decisions
- SQL vs. NoSQL choices
- Sync vs. async communication choices

Step 7: What Would You Do Differently at 10x Scale?
```

---

## P-AI-06 — Architecture Pattern Recommender

### Prompt Template

```
You are a patterns expert and solution architect.

Recommend the most appropriate architecture patterns for the following system and pain points.

System Description: [What the system does]
Current Architecture: [How it is currently built]
Pain Points / Problems:
- [Problem 1 — e.g., "Services are too tightly coupled — one deployment breaks others"]
- [Problem 2 — e.g., "Database is a bottleneck at peak load"]
- [Problem 3]

Quality Goals:
- [Goal 1 — e.g., "Independent deployability per service"]
- [Goal 2 — e.g., "Horizontal scalability without DB bottleneck"]

For each recommended pattern:

1. **Pattern Name** (with classification: Structural / Integration / Data / Reliability / etc.)
2. **How it solves the specific pain point** (be specific to the described problem)
3. **Implementation approach** for this tech stack
4. **Trade-offs introduced** (what gets harder when you apply this pattern)
5. **Example implementation** (code snippet, config, or architecture description)
6. **Effort to adopt** (Low / Medium / High)
7. **Prerequisites** (what else needs to be in place first)

Recommend 3-5 patterns total, ordered by implementation priority.
For each pattern, link to a related anti-pattern to avoid when implementing it.
```
