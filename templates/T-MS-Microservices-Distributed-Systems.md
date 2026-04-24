# Templates: Microservices & Distributed Systems

> **Category:** Microservices & Distributed Systems
> **Code Prefix:** T-MS
> **Framework Alignment:** Domain-Driven Design (DDD), Cloud Native CNCF, Twelve-Factor App
> **Audience:** Solution Architects, Platform Engineers, Senior Developers

---

## T-MS-01 — Microservices Architecture Design Document

### Purpose
End-to-end design for a microservices-based system covering domain decomposition, service catalog, communication patterns, and operational concerns.

### Sections to Cover

| Section | Content |
|---|---|
| 1. Domain Decomposition Rationale | DDD bounded contexts, ubiquitous language per context, team ownership |
| 2. Service Catalog | Service Name | Bounded Context | Owner Team | Responsibilities | SLO |
| 3. Inter-Service Communication | Sync (REST/gRPC) vs. async (events/queues) decision per integration |
| 4. API Gateway Design | Single vs. multiple gateways, routing rules, auth offload, rate limiting |
| 5. Service Mesh Considerations | Sidecar vs. eBPF, mTLS, traffic management, observability |
| 6. Data Isolation Strategy | Database-per-service enforcement, shared data anti-pattern avoidance |
| 7. Distributed Transaction Strategy | Saga pattern (choreography vs. orchestration), compensation flows |
| 8. Observability Design | Correlation IDs, distributed tracing, per-service dashboards |
| 9. Deployment Topology | Container orchestration, namespace isolation, canary/blue-green |

### Service Catalog Template
| Service Name | Bounded Context | Team | API Type | Events Published | Events Consumed | DB Technology | SLO |
|---|---|---|---|---|---|---|---|
| order-service | Order Management | Order Team | REST + gRPC | order.created, order.cancelled | payment.completed | PostgreSQL | 99.9% |

### Distributed Transaction Patterns
| Pattern | Type | When to Use |
|---|---|---|
| Saga (Choreography) | Event-driven | Loose coupling preferred, simple compensation |
| Saga (Orchestration) | Central coordinator | Complex flows needing clear visibility |
| 2PC (Two-Phase Commit) | Blocking sync | Strongly consistent, low-latency tolerance |
| Outbox Pattern | Atomicity | Reliable event publishing from DB transaction |

### Gold Standard Guidance
- Each service must own its data — no shared databases between services
- Services should be independently deployable — no coordinated releases
- Every service publishes a health endpoint and emits structured logs with correlation ID

### Paired Prompt
→ P-DES-03 — Microservices Decomposition Prompt
→ P-DES-07 — Cloud Architecture Designer

---

## T-MS-02 — Domain-Driven Design (DDD) Context Map

### Purpose
Visualizes the relationships between bounded contexts and defines the integration strategy between them.

### Context Relationship Types

| Relationship | Description | When to Use |
|---|---|---|
| **Shared Kernel** | Two contexts share a subset of the domain model | High coupling acceptable, small shared area |
| **Customer/Supplier** | Downstream (Customer) depends on Upstream (Supplier) | Clear producer-consumer relationship |
| **Conformist** | Downstream adopts Upstream model without influence | Integrating with external/legacy systems |
| **Anti-Corruption Layer (ACL)** | Translation layer protects downstream from upstream changes | Protecting core domain from external models |
| **Open Host Service** | Upstream publishes a formal API for downstream consumers | Platform providing services to multiple consumers |
| **Published Language** | Shared well-documented exchange language | Cross-system event schemas, canonical data model |

### Template Structure

```markdown
# DDD Context Map — [Domain/System Name]

## Bounded Contexts
| Context | Description | Team | Core/Supporting/Generic |
|---|---|---|---|
| Order Management | Manages order lifecycle | Order Team | Core |
| Logistics | Manages fulfillment and shipping | Logistics Team | Supporting |

## Context Relationships
| Context A | Relationship | Context B | Integration Method | Notes |
|---|---|---|---|---|
| Order Management | Customer/Supplier | Payment | REST API + ACL | Order is downstream |
| Order Management | Open Host Service | Notifications | Published Events | order.created consumed |

## Ubiquitous Language Glossary Per Context
### Order Management Context
- **Order**: A confirmed customer intent to purchase one or more products
- **Line Item**: A single product and quantity within an order
- **Fulfilment**: The process of picking, packing, and shipping an order

### Logistics Context
- **Shipment**: A physical package dispatched to a customer
- **Carrier**: The third-party logistics company handling delivery
```

---

## T-MS-03 — Service Design Document (Per Microservice)

### Purpose
Single-service specification covering API contract, data ownership, events, dependencies, and operational requirements.

### Template Structure

```markdown
# Service Design: [Service Name]

**Bounded Context:** | **Team:** | **Service Owner:** | **Version:**

## 1. Service Purpose
[2-3 sentences describing what this service does and why it exists]

## 2. Responsibilities (In Scope / Out of Scope)
| In Scope | Out of Scope |
|---|---|
| Create and manage orders | Payment processing |

## 3. API Contract
- API Type: REST / gRPC / GraphQL
- Base URL: /api/v1/orders
- Authentication: OAuth 2.0 Bearer
- Key Endpoints: [Link to OpenAPI spec or summary table]

## 4. Data Owned
| Entity | DB Table | Access Level |
|---|---|---|
| Order | orders.orders | Exclusive owner (no external direct access) |

## 5. Events Published
| Event | Topic | Schema | Trigger |
|---|---|---|---|
| order.created | orders.order.created | Avro v1 | Order placed successfully |

## 6. Events Consumed
| Event | Topic | Handler | SLA |
|---|---|---|---|
| payment.completed | payments.payment.completed | Update order status | Process within 5s |

## 7. External Dependencies
| Dependency | Type | Criticality | Circuit Breaker |
|---|---|---|---|
| Payment Service | gRPC sync | Critical | Yes |

## 8. SLO / SLA
- Availability: 99.9% (43.8 min/month budget)
- Latency: p95 < 200ms, p99 < 500ms
- Error Rate: < 0.1% 5xx errors

## 9. Scaling Policy
- Min instances: 2 | Max instances: 20
- Scale trigger: CPU >70% for 2 minutes OR queue depth >100

## 10. Failure Modes & Mitigations
| Failure | Impact | Mitigation |
|---|---|---|
| DB connection lost | Cannot create/read orders | Connection pool + retry + circuit breaker |
```
