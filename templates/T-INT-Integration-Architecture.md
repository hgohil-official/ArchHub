# Templates: Integration Architecture

> **Category:** Integration Architecture
> **Code Prefix:** T-INT
> **Framework Alignment:** Enterprise Integration Patterns (EIP), AsyncAPI 3.x, OpenAPI 3.x
> **Audience:** Integration Architects, Solution Architects, API Platform Engineers

---

## T-INT-01 — Integration Architecture Document

### Purpose
Comprehensive documentation of the integration landscape for a system or program — patterns, interfaces, error handling, and SLAs.

### Sections to Cover

| Section | Content |
|---|---|
| 1. Integration Landscape Overview | Ecosystem description, system count, complexity, pain points |
| 2. Integration Principles | Prefer async, avoid point-to-point, idempotency, API versioning |
| 3. Integration Patterns Used | Pattern | Use Cases | Technology |
| 4. System Inventory | System | Owner | Role | Integration Type | Protocol | Auth |
| 5. Interface Catalog | Interface ID | Source | Target | Purpose | Protocol | Payload | Auth | SLA |
| 6. Error Handling Strategy | Error Type | Handling | Retry Policy | Alert Threshold |
| 7. Data Transformation Rules | Field mappings, format conversions, enrichments at each integration point |
| 8. Integration SLAs | Interface | Availability | Max Latency | Data Freshness |

### Integration Patterns Reference
| Pattern | Best For | Technology Examples |
|---|---|---|
| REST API (sync) | Real-time lookups, CRUD | AWS API Gateway, Kong, Nginx |
| gRPC | High-performance inter-service | gRPC, Envoy |
| Message Queue | Task offloading, decoupling | AWS SQS, RabbitMQ |
| Event Streaming | Domain events, async workflows | Apache Kafka, AWS Kinesis |
| Batch ETL | Nightly reporting, data warehouse | AWS Glue, Apache Spark |
| Webhooks | Third-party notifications | Custom HTTP endpoints |

### Paired Prompt → P-DES-06 — Integration Pattern Selector

---

## T-INT-02 — API Design Specification Template

### Purpose
Complete specification for a REST API including resources, contracts, authentication, error handling, and governance.

### Sections to Cover

| Section | Content |
|---|---|
| 1. API Overview | Purpose, consumers, base URL, protocol, versioning strategy |
| 2. Authentication & Authorization | OAuth 2.0 flow type, scopes, token expiry |
| 3. Rate Limiting | Requests per minute per client, burst limits, 429 response format |
| 4. Resource Model | Resources, relationships, ID format |
| 5. Endpoint Definitions | Per endpoint: method, path, request schema, response schema, errors |
| 6. Standard Error Response | Consistent error format with code, message, errors array, traceId |
| 7. Pagination | Cursor-based or offset-based, max page size |
| 8. Deprecation Policy | Notice period (min 12 months), Deprecation header, sunset header |
| 9. Changelog | Version | Date | Changes |

### Standard Error Response Format
```json
{
  "code": "VALIDATION_ERROR",
  "message": "Human-readable description",
  "errors": [{ "field": "customerId", "issue": "Required field missing" }],
  "traceId": "UUID for log correlation"
}
```

### Gold Standard Guidance
- All endpoints must have request/response examples, not just schemas
- Breaking changes always require a new major version
- Pagination must be consistent across all collection endpoints

### Paired Prompt → P-DES-04 — API Contract Designer

---

## T-INT-03 — Event-Driven Architecture (EDA) Design Template

### Purpose
Comprehensive design of event-driven integration including event catalog, schemas, broker topology, delivery guarantees, and dead-letter strategy.

### Sections to Cover

| Section | Content |
|---|---|
| 1. Domain Events Catalog | Event Name | Producer | Consumers | Trigger | Frequency |
| 2. Event Schema Definitions | Avro/JSON Schema per event type with field documentation |
| 3. Event Broker Topology | Technology, cluster config, topic naming convention, retention |
| 4. Delivery Guarantees | At-least-once vs exactly-once per event criticality |
| 5. Dead-Letter Queue Strategy | Topic | DLQ Topic | Retry Policy | Alert Threshold |
| 6. Consumer Group Management | Consumer Group | Topics | Max Lag Threshold | Alert Action |
| 7. Event Sourcing Considerations | If applicable: event store, snapshot strategy, replay approach |

### Topic Naming Convention
`{domain}.{entity}.{verb}` → e.g., `orders.order.created`, `logistics.shipment.dispatched`

### Gold Standard Guidance
- Every event must have a versioned, registered schema (Avro preferred)
- Payment/financial events require exactly-once delivery with outbox pattern
- Consumer groups must have max-lag alerting configured

### Paired Prompt → P-DES-06 — Integration Pattern Selector

---

## T-INT-04 — Data Flow Diagram (DFD) Template

### Purpose
Documents all data flows through a system including classifications, volumes, protocols, and compliance notes.

### Sections to Cover

| Section | Content |
|---|---|
| 1. System Context (L0 DFD) | System as single process with all external entities |
| 2. Detailed Flows (L1 DFD) | Flow ID | Source | Destination | Data | Classification | Volume | Protocol |
| 3. Data Classification | PII / Sensitive / Business / Public — handling requirements per class |
| 4. Data Retention Per Flow | Flow ID | Data Store | Retention Period | Deletion Method |
| 5. Compliance Notes | GDPR right-to-erasure applicability, data residency, audit trail requirements |

### Data Classification Reference
| Classification | Description | Required Controls |
|---|---|---|
| PII | Personally Identifiable Information | Encrypted at rest + transit, audit logged, consent tracked |
| Sensitive | Financial, health, confidential | Encrypted at rest + transit, access controlled |
| Business | Internal operational data | Access controlled |
| Public | Publicly accessible | Standard controls |
