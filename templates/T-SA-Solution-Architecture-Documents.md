# Templates: Solution Architecture Documents

> **Category:** Solution Architecture Documents
> **Code Prefix:** T-SA
> **Framework Alignment:** TOGAF ADM, IEEE 1471, ISO/IEC/IEEE 42010
> **Audience:** Solution Architects, Enterprise Architects, Technical Leads

---

## T-SA-01 — Solution Architecture Document (SAD)

### Purpose
The primary deliverable of a solution architect. Bridges business intent with technical implementation and is the authoritative reference for all architectural decisions on a given initiative.

### Sections to Cover

| Section | Content Description |
|---|---|
| 1. Executive Summary | 1-page overview for non-technical stakeholders |
| 2. Business Context | Objectives, problem statement, success metrics, strategic alignment |
| 3. Stakeholder Register | Stakeholders, roles, concerns, communication plan |
| 4. Guiding Principles & Constraints | Architecture principles, regulatory/budget/timeline constraints |
| 5. Scope & Assumptions | In/out of scope, assumptions, external dependencies |
| 6. Architecture Overview | C4 L1 Context diagram + narrative |
| 7. Application Architecture | Components, responsibilities, interaction patterns |
| 8. Data Architecture | Entities, data stores, data flow, MDM |
| 9. Integration Architecture | Patterns, interfaces, message flows, API contracts |
| 10. Technology Architecture | Stack, infrastructure topology, cloud services |
| 11. Security Architecture | IAM, network controls, data protection, compliance |
| 12. NFR Summary | Performance, availability SLA, scalability, DR targets |
| 13. Risk Register | ID, description, likelihood, impact, mitigation, owner |
| 14. Deployment Model | Environment topology, CI/CD overview |
| 15. Appendix | Glossary, acronyms, references, revision history |

### Gold Standard Guidance
- Executive summary must be understandable without technical background
- All decisions trace to a corresponding ADR
- NFRs are measurable (e.g. "99.9% availability", not "high availability")
- Risk register has mitigation owners and review dates

### Paired Prompt
→ P-DES-01 — Solution Architecture Generator
→ P-DOC-01 — SAD Section Generator

### Validation Checklist
- [ ] Executive summary understandable by non-technical stakeholder
- [ ] All architectural decisions linked to ADRs
- [ ] NFRs are measurable with acceptance criteria
- [ ] Security architecture covers auth, authz, and data protection
- [ ] Deployment model covers all environments
- [ ] Risk register has owners assigned

---

## T-SA-02 — High-Level Design (HLD) Document

### Purpose
Early-phase design artifact for stakeholder alignment before detailed design. Used for scope validation and design approval.

### Sections to Cover

| Section | Content |
|---|---|
| 1. Scope Definition | Systems, features, and boundaries covered |
| 2. Architectural Context | How solution fits within the broader landscape |
| 3. System Decomposition | Major components, roles, and boundaries |
| 4. Component Interaction Diagrams | C4 L2 Container or sequence diagrams |
| 5. Interface Contracts | APIs, events, or messages between major components |
| 6. Technology Selection Rationale | Shortlisted options and decision rationale per component |
| 7. Scalability & Performance Approach | How design handles load and growth |
| 8. Open Questions | Deferred decisions, outstanding unknowns, owners |

### Gold Standard Guidance
- Use C4 Level 2 Container Diagrams as the primary visual
- Keep technology choices at category level — avoid premature lock-in
- Explicitly list all assumptions that could change the design

### Paired Prompt
→ P-DES-01 — Solution Architecture Generator
→ P-VIZ-01 — C4 Model Generator

### Validation Checklist
- [ ] All major components identified
- [ ] Interfaces between components defined
- [ ] Technology selection justified
- [ ] Open questions listed with owners

---

## T-SA-03 — Low-Level Design (LLD) Document

### Purpose
Detailed technical specification for engineering teams. Specifies how components are built, not just what they do.

### Sections to Cover

| Section | Content |
|---|---|
| 1. Component Specifications | Responsibilities, interfaces, behavior per component |
| 2. Class/Module Design | UML class diagrams or module structure |
| 3. Database Schema Design | Full DDL, ERD, indexing, partitioning |
| 4. API Contracts | OpenAPI/Swagger-level endpoint definitions |
| 5. Sequence Diagrams | Step-by-step interaction for all key use cases |
| 6. Error Handling Strategy | Error types, retry logic, DLQ, alerting |
| 7. Configuration Parameters | Env vars, feature flags, secrets management |
| 8. Test Considerations | Unit, integration, contract test approach per component |

### Paired Prompt
→ P-DOC-01 — SAD Section Generator
→ P-VIZ-03 — ERD Generator

### Validation Checklist
- [ ] Schema covers all entities from HLD
- [ ] All API endpoints have request/response examples
- [ ] Error scenarios handled explicitly
- [ ] Test approach documented per component

---

## T-SA-04 — System Architecture Document

### Purpose
Covers the physical and infrastructure-level architecture. Used when infrastructure design is the primary deliverable.

### Sections to Cover

| Section | Content |
|---|---|
| 1. Physical Architecture | Hardware, VMs, containers and their relationships |
| 2. Logical Architecture | Layered view: presentation, application, data, infrastructure |
| 3. Deployment Topology | Network zones, load balancers, CDN, DNS, env segregation |
| 4. Hardware/Infrastructure Specs | VM sizes, storage tiers, IOPS, bandwidth |
| 5. OS and Middleware Dependencies | OS versions, runtimes, containerization platform |
| 6. Runtime Environments | Dev, test, staging, production config differences |
| 7. Disaster Recovery Design | RTO/RPO, backup strategy, failover arch, DR test plan |
| 8. System Integration Points | External connections, firewall rules, VPN/peering |

### Paired Prompt
→ P-VIZ-01 — C4 Model Generator
→ P-DEV-02 — Observability Architecture Designer

---

## T-SA-05 — Architecture Vision Document

### Purpose
Defines the aspirational architectural direction in response to a business driver. Serves as the "north star." Corresponds to TOGAF ADM Phase A output.

### Sections to Cover

| Section | Content |
|---|---|
| 1. Business Drivers & Goals | What business change requires architectural response |
| 2. Problem Statement | The architectural challenge to be solved |
| 3. Stakeholder Concerns | Key concerns per stakeholder group |
| 4. Proposed Architectural Direction | High-level solution concept and approach |
| 5. Key Constraints | Regulatory, financial, technical, organizational |
| 6. Assumptions | What must be true for this vision to hold |
| 7. Strategic Options Considered | Alternatives considered and why not chosen |
| 8. Solution Concept Diagram | C4 L1 System Context Diagram |
| 9. Value Proposition | Business benefits, risk reduction, capability uplift |

### Gold Standard Guidance
- Must be readable by business AND technical stakeholders
- Strategic options must be genuine alternatives, not strawmen
- Solution concept diagram comprehensible without explanation

### Paired Prompt
→ P-EA-05 — Digital Transformation Roadmap Generator
→ P-DES-02 — Architecture Style Recommender
