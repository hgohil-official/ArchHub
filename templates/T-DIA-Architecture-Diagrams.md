# Templates: Architecture Diagrams & Visual Templates

> **Category:** Architecture Diagrams & Visual Templates
> **Code Prefix:** T-DIA
> **Framework Alignment:** C4 Model, UML 2.x, ArchiMate 3.x
> **Audience:** All Architects, Technical Writers, Engineering Teams

---

## Overview

Architecture diagrams are the primary communication tool for stakeholders at different levels of abstraction. The goal is "just enough" diagrams — not exhaustive modeling. Prefer the C4 model as the default diagramming approach.

---

## T-DIA-01 — C4 Model Template Set (L1–L4)

### Purpose
A hierarchical set of architecture diagrams that progressively increase in detail, from a high-level system context down to code-level details.

### Four Levels

| Level | Name | Audience | Abstraction |
|---|---|---|---|
| L1 | System Context Diagram | Everyone incl. business | System + external actors |
| L2 | Container Diagram | Architects + tech leads | Applications, databases, services |
| L3 | Component Diagram | Architects + developers | Internal components of a container |
| L4 | Code Diagram | Developers | Classes, interfaces (optional) |

### L1 — System Context Diagram Template (PlantUML)
```plantuml
@startuml
!include https://raw.githubusercontent.com/plantuml-stdlib/C4-PlantUML/master/C4_Context.puml

Person(customer, "Customer", "Places and tracks orders")
System(orderSystem, "3PL Platform", "Manages orders, shipments, and warehouse operations")
System_Ext(paymentGateway, "Payment Gateway", "Stripe — processes payments")
System_Ext(carrierAPI, "Carrier API", "FedEx/UPS — shipment tracking")

Rel(customer, orderSystem, "Places orders, tracks shipments", "HTTPS")
Rel(orderSystem, paymentGateway, "Processes payments", "HTTPS/REST")
Rel(orderSystem, carrierAPI, "Requests shipment labels, tracking", "HTTPS/REST")
@enduml
```

### L2 — Container Diagram Template (PlantUML)
```plantuml
@startuml
!include https://raw.githubusercontent.com/plantuml-stdlib/C4-PlantUML/master/C4_Container.puml

Person(customer, "Customer")
System_Boundary(orderSystem, "3PL Platform") {
  Container(webApp, "Web Application", "React 18", "SPA served via CDN")
  Container(apiGateway, "API Gateway", "AWS API GW", "Auth, rate limiting, routing")
  Container(orderService, "Order Service", "NestJS/Node.js", "Order lifecycle management")
  ContainerDb(orderDb, "Order Database", "PostgreSQL 16", "Stores orders and line items")
  Container(eventBus, "Event Bus", "Apache Kafka", "Async domain event streaming")
}
System_Ext(paymentGateway, "Payment Gateway")

Rel(customer, webApp, "Uses", "HTTPS")
Rel(webApp, apiGateway, "API calls", "HTTPS/JSON")
Rel(apiGateway, orderService, "Routes requests", "HTTPS")
Rel(orderService, orderDb, "Reads/writes", "JDBC")
Rel(orderService, eventBus, "Publishes order.created", "Kafka")
Rel(orderService, paymentGateway, "Processes payment", "HTTPS/REST")
@enduml
```

### Gold Standard Guidance
- L1 and L2 are mandatory for every solution — L3 and L4 are optional
- Each diagram must have a title, author, and date
- Use consistent notation — do not mix UML and C4 symbols
- Diagrams must be maintained alongside code — outdated diagrams are worse than no diagrams

### Paired Prompt → P-VIZ-01 — C4 Model Generator (PlantUML/Mermaid)

---

## T-DIA-02 — Current State vs. Future State Architecture Diagram

### Purpose
Side-by-side comparison of as-is and to-be architecture, enabling stakeholders to understand migration scope and impact.

### Template Structure

```markdown
# Current State vs Future State — [System/Program Name]

## Current State Architecture
[Embed C4 L2 or deployment diagram of current state]
**Key Pain Points:**
- [Pain point 1 — e.g., "Single monolith — no independent deployability"]
- [Pain point 2 — e.g., "Direct database sharing between applications"]

## Future State Architecture
[Embed C4 L2 or deployment diagram of target state]
**Key Improvements:**
- [Improvement 1 — e.g., "Decomposed into 5 independently deployable services"]
- [Improvement 2 — e.g., "Event-driven integration via Kafka"]

## Delta Highlights
| Component | Current State | Future State | Migration Approach |
|---|---|---|---|
| OrderFlow Monolith | Single Java WAR | 3 microservices | Strangler Fig pattern |
| Database | Shared Oracle DB | Per-service PostgreSQL | Schema separation + data migration |
| Integration | Point-to-point REST | Kafka event bus | New event publishers + consumers |
```

### Paired Prompt → P-AI-01 — Legacy System Modernization Advisor

---

## T-DIA-03 — Deployment Architecture Diagram

### Purpose
Shows physical/virtual infrastructure topology — where each component runs in production.

### Template Structure

```markdown
# Deployment Architecture — [System Name]

## Production Environment
[Embed diagram showing:]
- Cloud provider and region(s)
- VPC with public, private, and data subnets
- Load balancers (ALB/NLB)
- Container orchestration (EKS/AKS) with node groups
- Database cluster (Multi-AZ)
- Cache cluster
- CDN (CloudFront/Cloudflare)
- Security groups / NSGs

## Environment Configuration Differences
| Component | Dev | Staging | Production |
|---|---|---|---|
| EKS Node Size | t3.medium (1 node) | t3.large (2 nodes) | m5.xlarge (3-10 nodes) |
| RDS | db.t3.micro (single AZ) | db.t3.medium (single AZ) | db.r6g.xlarge (Multi-AZ) |
| Redis | Single node | Single node | 2-node cluster |
```

---

## T-DIA-04 — Sequence / Interaction Diagram Template

### Purpose
Documents step-by-step interaction flows for key use cases — showing actors, systems, messages, and timing.

### Template (Mermaid)
```mermaid
sequenceDiagram
    participant C as Customer Browser
    participant AG as API Gateway
    participant OS as Order Service
    participant PS as Payment Service
    participant DB as Orders DB
    participant EB as Event Bus (Kafka)

    C->>AG: POST /orders (with items + payment token)
    AG->>AG: Validate JWT token
    AG->>OS: Forward request
    OS->>DB: Check product availability
    DB-->>OS: Products available
    OS->>PS: POST /payments (charge token)
    PS-->>OS: Payment confirmed (paymentId)
    OS->>DB: INSERT order (status=CONFIRMED)
    OS->>EB: Publish order.created event
    EB-->>OS: Ack
    OS-->>AG: 201 Created (orderId)
    AG-->>C: 201 Created (orderId)

    note over EB: WMS and Notification services consume order.created asynchronously
```

### Sections to Document
- All actors and systems involved (with roles)
- Synchronous vs. asynchronous calls (solid vs. dashed lines)
- Request/response payloads as notes where important
- Error/exception paths as alt blocks
- Timing annotations for SLO-critical steps

### Paired Prompt → P-VIZ-02 — Sequence Diagram Generator

---

## T-DIA-05 — Value Chain Diagram

### Purpose
Maps primary and support activities of the business to the technology and capabilities enabling them — used in business architecture and strategic planning.

### Template Structure

```markdown
# Value Chain — [Organization Name]

## Primary Activities
| Activity | Description | Enabling Technology | Capability Maturity |
|---|---|---|---|
| Inbound Logistics | Receive, store, and manage inventory | WMS, Inventory API | 3 - Defined |
| Order Processing | Accept and validate customer orders | Order Management Platform | 4 - Managed |
| Outbound Logistics | Pick, pack, ship, and track orders | WMS, Carrier Integration | 3 - Defined |
| Customer Service | Resolve customer issues, returns | CRM, Helpdesk Platform | 2 - Developing |

## Support Activities
| Activity | Enabling Technology | Investment Priority |
|---|---|---|
| HR & People | HCM Platform | Medium |
| Technology & Infrastructure | Cloud Platform, IaC | High |
| Procurement | ERP, Vendor Portal | Low |
| Finance | ERP, BI Platform | Medium |
```
