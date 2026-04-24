# Templates: Pattern & Reference Architecture Documents

> **Category:** Pattern & Reference Architecture Documents
> **Code Prefix:** T-PAT
> **Framework Alignment:** TOGAF ABB/SBB, Gang of Four, Cloud Design Patterns, EIP
> **Audience:** Enterprise Architects, Principal Engineers, Architecture Practice Leads

---

## T-PAT-01 — Architecture Pattern Definition Template

### Purpose
Defines a reusable architecture pattern in a consistent, searchable format — enabling architects to select and apply proven solutions to recurring problems.

### Template

```markdown
# Architecture Pattern: [Pattern Name]

**Classification:** [Structural | Behavioral | Integration | Cloud | Data | Security]
**Status:** [Approved | Experimental | Deprecated]
**Version:** | **Author:** | **Last Updated:**

## 1. Intent
[One paragraph: what problem does this pattern solve and what is its core mechanism?]
Example: "The Circuit Breaker pattern prevents cascading failures in distributed systems by temporarily stopping requests to a failing downstream service and allowing it to recover."

## 2. Applicability
Use this pattern when:
- [Condition 1 — e.g., "Your service calls an unreliable external dependency"]
- [Condition 2]

Do NOT use this pattern when:
- [Anti-condition 1 — e.g., "The operation must be synchronous with no fallback"]

## 3. Context and Forces
- **Context:** [System environment in which this pattern applies]
- **Forces:** [Competing concerns the pattern resolves — e.g., availability vs. coupling]

## 4. Solution Description
[How the pattern works — narrative description of the solution mechanism]

## 5. Structure Diagram
[C4 Component, UML, or architecture diagram showing the pattern]

## 6. Participants & Responsibilities
| Participant | Role | Responsibility |
|---|---|---|
| Circuit Breaker | Proxy | Monitors failure rate, opens/closes circuit |
| Downstream Service | Target | The service being protected |
| Caller | Consumer | The service calling through the circuit breaker |

## 7. Consequences

### Benefits
- [Benefit 1 — e.g., "Prevents cascading failures in distributed systems"]
- [Benefit 2]

### Trade-offs
- [Trade-off 1 — e.g., "Introduces temporary unavailability even if downstream recovers quickly"]
- [Trade-off 2]

## 8. Implementation Guidance
[Technology-specific implementation notes]

| Technology | Library/Tool | Configuration Notes |
|---|---|---|
| Java/Spring | Resilience4j | @CircuitBreaker annotation, threshold config |
| Node.js/NestJS | opossum | fallback function required |
| .NET | Polly | CircuitBreakerPolicy |

## 9. Known Uses
- [Real-world example 1 — e.g., "Netflix Hystrix (deprecated → Resilience4j)"]
- [Real-world example 2]

## 10. Related Patterns
- [Related Pattern 1 — with brief description of relationship]
- [Related Pattern 2]
```

### Gold Standard Guidance
- Every pattern must have at least one real-world known use
- Trade-offs must be as prominently documented as benefits
- Implementation guidance must cover the team's standard tech stack

---

## T-PAT-02 — Reference Architecture Document

### Purpose
Defines a proven, reusable architecture for a specific domain or technology area that teams can adopt and customize for their context.

### Template

```markdown
# Reference Architecture: [Domain/Technology Name]

**Domain:** [e.g., "Event-Driven 3PL Platform", "SaaS Multi-Tenant Application"]
**Version:** | **Author:** | **Status:**

## 1. Scope
[What type of system or solution this reference architecture applies to]

## 2. Canonical Architecture Overview
[C4 L1 + L2 diagrams showing the standard architecture]

## 3. Component Roles & Responsibilities
| Component | Role | Technology Recommendation | Alternatives |
|---|---|---|---|
| API Gateway | Auth offload, routing, rate limiting | AWS API Gateway v2 | Kong, Azure APIM |
| Event Broker | Async domain events | Apache Kafka | AWS Kinesis, Azure Event Hubs |
| Identity Provider | OAuth 2.0/OIDC | AWS Cognito | Keycloak, Okta, Auth0 |

## 4. Technology Choices
[Standard technology selections with justification — teams may deviate with ARB approval]

## 5. Integration Points
[How this architecture connects to the broader enterprise ecosystem]

## 6. Security Controls
[Security controls built into this reference architecture]

## 7. NFR Guidance
[Typical NFR targets this reference architecture is designed to achieve]

## 8. Anti-Patterns to Avoid
| Anti-Pattern | Why Problematic | What to Do Instead |
|---|---|---|
| Shared database between services | Creates coupling, blocks independent deployment | Database-per-service with async sync |
| Synchronous chain of 5+ services | Amplifies latency, increases failure blast radius | Introduce async steps or aggregate service |

## 9. Customization Guidance
[What CAN and CANNOT be changed from this reference architecture without ARB approval]

## 10. Examples & Case Studies
[Links to actual implementations using this reference architecture]
```

---

## T-PAT-03 — Architecture Building Block (ABB) Definition

### Purpose
Defines a reusable architecture building block — a specification of functionality that defines the architecture rather than a specific implementation. ABBs are instantiated as Solution Building Blocks (SBBs).

### Template

```markdown
# Architecture Building Block: [ABB Name]

**ABB ID:** ABB-[NNN]
**Classification:** [Business | Application | Data | Infrastructure | Security]
**TOGAF Phase:** [Which ADM phase this ABB is relevant to]
**Version:** | **Owner:**

## 1. ABB Definition
[What this building block represents — abstract, implementation-agnostic definition]

## 2. Capabilities Provided
- [Capability 1 — e.g., "Authenticate users via industry-standard protocols"]
- [Capability 2]

## 3. Interfaces Exposed
| Interface | Description | Protocol | Consumer |
|---|---|---|---|
| [Interface 1] | [Description] | [Protocol] | [Who uses it] |

## 4. Dependencies
| Depends On | ABB/SBB | Relationship Type |
|---|---|---|
| [ABB/SBB Name] | ABB-NNN | Requires |

## 5. Constraints
- [Constraint 1 — e.g., "Must comply with enterprise security standards"]
- [Constraint 2]

## 6. Mapping to Solution Building Blocks (SBBs)
| SBB Name | Technology | Context/System | Notes |
|---|---|---|---|
| Identity Provider (AWS) | AWS Cognito | Cloud-native deployments | Preferred SBB |
| Identity Provider (On-Prem) | Keycloak | On-premises or hybrid | Alternative SBB |
```
