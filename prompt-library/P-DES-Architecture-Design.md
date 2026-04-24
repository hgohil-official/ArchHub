# Prompts: Architecture Design

> **Category:** Architecture Design
> **Code Prefix:** P-DES
> **When to Use:** During solution design phase — after requirements are defined
> **Audience:** Solution Architects, Cloud Architects, API Architects

---

## P-DES-01 — Solution Architecture Generator

### Prompt Template

```
You are a principal solution architect with deep expertise in enterprise systems and cloud-native architecture.

Design a comprehensive solution architecture for the following initiative. Think step by step.

Business Problem: [Clear description of the problem being solved]
Business Objectives: [What success looks like in business terms]
Key Constraints:
  - Technology: [Any mandated or prohibited technologies]
  - Budget: [Rough range or constraint]
  - Timeline: [Target go-live]
  - Team: [Team size and skill set]
  - Regulatory: [Compliance requirements]
Non-Functional Requirements:
  - Availability: [e.g., 99.9%]
  - Performance: [e.g., <200ms p95]
  - Scale: [e.g., 10,000 concurrent users]

Provide a complete solution architecture covering:
1. Architecture Style Recommendation (with justification and alternatives considered)
2. Application Architecture (components, responsibilities, interactions)
3. Data Architecture (data stores, data model overview, data flow)
4. Integration Architecture (APIs, events, external integrations)
5. Technology Stack (with selection rationale per component)
6. Security Architecture (auth, data protection, compliance)
7. Deployment Architecture (cloud, containers, CI/CD overview)
8. Key Architectural Decisions (3-5 ADR summaries)
9. Risks and Mitigations
10. Architecture Diagram (describe in PlantUML/C4 notation)

Be specific — provide technology names, patterns, and rationale. Do not give vague generic recommendations.
```

---

## P-DES-02 — Architecture Style Recommender

### Prompt Template

```
You are an experienced solutions architect helping select the most appropriate architecture style.

Evaluate and recommend an architecture style for the following system. Consider all major styles:
- Monolith (traditional layered)
- Modular Monolith
- Microservices
- Event-Driven Architecture
- Serverless
- Service-Oriented Architecture (SOA)
- CQRS + Event Sourcing

System Characteristics:
- Team Size: [e.g., 5 developers]
- Team Distribution: [Co-located / distributed]
- Expected Scale: [Users, transactions per second, data volume]
- Consistency Requirements: [Strong / eventual / flexible]
- Deployment Constraints: [Cloud, on-prem, hybrid]
- Time to Market Pressure: [Low / Medium / High]
- Domain Complexity: [Simple CRUD / moderately complex / highly complex domain]
- Integration Complexity: [Number of external systems to integrate]
- Operational Maturity: [Team experience with distributed systems]
- Regulatory/Compliance: [Any constraints]

For each style evaluated:
1. Fit score (1-5) with one-line justification
2. Key trade-offs for this specific context
3. When this style would become the right choice

Then provide:
- **Recommended Style** with full rationale
- **Migration Path** if starting simple and scaling up
- **Top 3 Anti-Patterns to avoid** for the recommended style
```

---

## P-DES-03 — Microservices Decomposition Prompt

### Prompt Template

```
You are a domain-driven design expert and microservices architect.

Apply DDD principles to decompose the following domain into bounded contexts and microservices.

Domain Description: [Detailed description of the business domain — processes, entities, rules]
Business Capabilities: [List the key things the business does in this domain]
Team Structure: [How teams are organized — Conway's Law consideration]
Existing Systems: [Any legacy systems to consider]
Scale Requirements: [Which capabilities need to scale independently]

Provide:
1. **Bounded Context Identification**
   - Context name, description, core entities, business purpose
   - Context type (Core Domain / Supporting / Generic Subdomain)

2. **Ubiquitous Language Glossary** (top 10-15 terms per context)

3. **Service Catalog** (per bounded context)
   - Service name, responsibilities, primary entities, API type, data owned

4. **Context Map** (relationships between contexts)
   - Relationship type (Customer/Supplier, ACL, Shared Kernel, Open Host Service)
   - Integration method (REST, Events, Shared DB — with recommendation)

5. **Domain Events Catalog** (key events flowing between contexts)

6. **Anti-Corruption Layer Candidates** (where ACLs are recommended and why)

7. **Decomposition Risks** (what could go wrong with this decomposition)
```

---

## P-DES-04 — API Contract Designer

### Prompt Template

```
You are an API architect following REST best practices and OpenAPI 3.0 standards.

Design a complete API contract for the following service.

Service Name: [Service name]
Service Purpose: [What this service does]
Primary Consumers: [Who will call this API — other services, frontends, external parties]
Core Business Operations: [List the key operations this API must support]
Data Entities: [Key entities managed by this service]
Authentication: [OAuth 2.0 / API Key / mTLS / etc.]
Special Requirements: [Pagination, rate limiting, webhooks, versioning constraints]

Design the API including:
1. Base URL and versioning strategy
2. Resource model (resources, sub-resources, relationships)
3. Endpoint definitions for each operation:
   - Method + Path
   - Request body schema (JSON)
   - Response schema (JSON) with all status codes
   - Error responses (standardized format)
4. Pagination approach for collection endpoints
5. Standard error response format
6. Rate limiting headers
7. Authentication flow description
8. 3-5 realistic request/response examples
9. Breaking vs. non-breaking change policy
10. OpenAPI 3.0 YAML skeleton (key endpoints)

Prioritize resource-oriented design. Use nouns for resources, HTTP methods for operations.
```

---

## P-DES-05 — Data Model Designer

### Prompt Template

```
You are a data architect specializing in relational and domain-driven data modeling.

Design a data model for the following domain. Produce all three levels.

Domain: [Business domain description]
Key Business Rules: [List 5-10 business rules that constrain the data]
Scale: [Expected data volume, growth rate]
Access Patterns: [Top 5 most frequent query patterns]
Tech Stack: [PostgreSQL / MySQL / other RDBMS]
Compliance: [GDPR / HIPAA / other data requirements]

Produce:
1. **Conceptual Data Model**
   - Entity list with business definitions
   - Relationships with cardinality (one-to-many, many-to-many)
   - Entity glossary

2. **Logical Data Model**
   - Entities with all attributes and data types
   - Primary keys, foreign keys, unique constraints
   - Normalization level (document any deliberate denormalization)
   - Junction tables for M:N relationships

3. **Physical Data Model (PostgreSQL)**
   - DDL (CREATE TABLE statements)
   - Index strategy (with query pattern justification for each index)
   - Partitioning strategy (if applicable)
   - Constraint definitions

4. **Data Governance Notes**
   - PII fields identified
   - Sensitive data handling
   - Retention/archival recommendations

Flag any design decisions that have significant trade-offs and explain the rationale.
```

---

## P-DES-06 — Integration Pattern Selector

### Prompt Template

```
You are an integration architect with expertise in enterprise integration patterns.

Recommend the optimal integration pattern for the following integration scenario.

Systems to Integrate:
- System A: [Name, technology, role, team]
- System B: [Name, technology, role, team]
- (Add more systems if applicable)

Integration Requirements:
- Data/Messages to Exchange: [What information flows between systems]
- Direction: [Unidirectional A→B / Bidirectional / Fan-out to multiple]
- Latency Tolerance: [Real-time <100ms / Near-real-time <5s / Batch hourly/daily]
- Volume: [Messages per hour/day]
- Reliability: [Can messages be lost? At-least-once vs exactly-once]
- Coupling Preference: [Tight coupling acceptable / Loose coupling required]
- Team Autonomy: [Can teams deploy independently?]

Evaluate these patterns:
1. Synchronous REST API
2. gRPC
3. Message Queue (SQS/RabbitMQ)
4. Event Streaming (Kafka/Kinesis)
5. Batch ETL
6. GraphQL
7. Webhooks

For each relevant pattern: Fit score (1-5) | Pros | Cons | Implementation complexity

Then provide:
- **Recommended Pattern** with detailed implementation approach
- **Technology stack recommendation** for the recommended pattern
- **Error handling strategy** for the recommended pattern
- **Sample interface contract** (schema or topic definition)
```

---

## P-DES-07 — Cloud Architecture Designer

### Prompt Template

```
You are a cloud architect with deep expertise in AWS, Azure, and GCP.

Design a production-ready cloud architecture for the following workload.

Workload Description: [What the application does]
Cloud Provider Preference: [AWS / Azure / GCP / Cloud-agnostic]
Team Cloud Expertise: [Beginner / Intermediate / Expert]
Workload Characteristics:
  - Traffic pattern: [Steady / Spiky / Bursty]
  - Stateful/Stateless: [Stateful / Stateless]
  - Data sensitivity: [Public / Business / PII / Regulated]
NFRs:
  - Availability: [e.g., 99.9%]
  - Performance: [e.g., <200ms p95]
  - Scale: [e.g., 10K concurrent users]
  - Recovery: [RTO ≤ 4h, RPO ≤ 1h]
Budget Constraints: [Monthly budget range or optimization priority]
Compliance: [SOC 2 / GDPR / HIPAA / PCI / None]

Design including:
1. Account/landing zone structure
2. Network topology (VPC, subnets, NAT, peering, DNS)
3. Compute design (managed containers, serverless, or VMs — with rationale)
4. Data storage choices (relational, cache, object, search — per data type)
5. IAM design (roles, policies, OIDC for CI/CD)
6. Security controls (WAF, encryption, secrets management)
7. Observability stack (metrics, logs, traces, alerting)
8. CI/CD pipeline overview
9. Cost optimization strategies
10. Well-Architected risk assessment (one line per pillar)

Provide Terraform resource names or AWS/Azure service names — not generic descriptions.
```

---

## P-DES-08 — Security Architecture Reviewer

### Prompt Template

```
You are a security architect with expertise in threat modeling and cloud security.

Review the following architecture for security vulnerabilities and design gaps.

Architecture Description:
[Paste architecture description, C4 diagram text, or SAD security section]

Tech Stack: [List technologies]
Data Classification: [PII / Financial / Health / Public — what data types the system handles]
Compliance Requirements: [GDPR / SOC 2 / HIPAA / PCI / ISO 27001]
Deployment: [Cloud provider and key services]

Perform a structured security review:

1. **STRIDE Threat Analysis**
   For each STRIDE category, identify the top 2-3 threats specific to this architecture.

2. **Identity & Access Gaps**
   Review authentication, authorization, session management, privilege escalation risks.

3. **Data Protection Gaps**
   Review encryption at rest, in transit, key management, PII handling.

4. **Network Security Gaps**
   Review network segmentation, exposed endpoints, API security.

5. **Application Security Gaps**
   Review input validation, injection risks, OWASP Top 10 applicability.

6. **Compliance Gaps**
   Map gaps against [specified compliance framework].

7. **Priority Remediation Checklist**
   Rank top 10 issues by: Severity (Critical/High/Medium/Low) | Effort to fix | Recommended fix

Be specific — name exact components, not generic "improve authentication" advice.
```
