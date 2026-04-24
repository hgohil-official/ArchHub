# Templates: Data Architecture

> **Category:** Data Architecture
> **Code Prefix:** T-DA
> **Framework Alignment:** DAMA DMBOK, Data Mesh, TOGAF Data Architecture
> **Audience:** Data Architects, Solution Architects, Data Engineers

---

## T-DA-01 — Data Architecture Document

### Purpose
Comprehensive data architecture for a system or enterprise covering data domains, stores, governance, and compliance.

### Sections to Cover

| Section | Content |
|---|---|
| 1. Data Domain Model | Business domains, domain events, bounded context data ownership |
| 2. Master Data Management (MDM) | MDM strategy, golden record approach, data matching rules |
| 3. Data Stores Catalog | Store Name | Type | Technology | Domain Owner | Purpose | Classification |
| 4. Data Flow & Lineage | Source → transformation → sink for all key data flows |
| 5. Data Governance Model | Ownership (domain owners, stewards, custodians), decision rights |
| 6. Data Quality Rules | Per critical entity: completeness, uniqueness, validity, timeliness thresholds |
| 7. Archiving & Retention Policy | Entity | Retention Period | Archive Storage | Deletion Method |
| 8. Regulatory Compliance | GDPR/HIPAA/PCI applicability, data residency requirements |

### Data Store Types Reference
| Type | Technology Examples | Best For |
|---|---|---|
| Relational (OLTP) | PostgreSQL, MySQL | Transactional, normalized data |
| Document | MongoDB, DynamoDB | Flexible schema, hierarchical data |
| Columnar (OLAP) | Redshift, BigQuery | Analytics, large-scale aggregations |
| Cache | Redis, Memcached | Low-latency lookups, sessions |
| Search | OpenSearch, Elasticsearch | Full-text search, faceted filtering |
| Time-Series | InfluxDB, TimescaleDB | Metrics, IoT, telemetry data |
| Object Storage | S3, Azure Blob | Files, backups, data lake raw zone |

### Paired Prompt → P-DES-05 — Data Model Designer

---

## T-DA-02 — Conceptual / Logical / Physical Data Model Template

### Purpose
Three-level data modeling artifact that progresses from business-level entities to implementation-ready schema.

### Three Levels Explained
| Level | Audience | Detail | Tools |
|---|---|---|---|
| **Conceptual** | Business stakeholders | Entities and relationships only | Lucidchart, Miro, draw.io |
| **Logical** | Architects + DBAs | Attributes, data types, normalization | dbdiagram.io, ERDPlus |
| **Physical** | DBAs + Developers | DDL, indexes, partitions, constraints | pgAdmin, DataGrip |

### Template Structure Per Level

```
## Conceptual Data Model
- Entity list with business definitions
- Relationship diagram (crow's foot notation)
- Entity glossary (business name, description, examples)

## Logical Data Model
- Entities with attributes and data types
- Primary key and foreign key definitions
- Relationships with cardinality (1:1, 1:N, M:N)
- Normalization level (3NF standard; document deviations)
- Domain-specific data rules (e.g., "Order must have at least 1 line item")

## Physical Data Model
- Full DDL (CREATE TABLE statements)
- Index strategy (clustered, non-clustered, composite, partial)
- Partitioning strategy (by date, tenant, range)
- Constraint definitions (NOT NULL, UNIQUE, CHECK, FK)
- Storage considerations (tablespace, fill factor, toast)
```

### Gold Standard Guidance
- Never skip the logical level — jumping from conceptual to physical creates unmaintainable schemas
- Every FK must have a named constraint for debuggability
- Index strategy documented with query patterns that drive each index

### Paired Prompt → P-DES-05 — Data Model Designer

---

## T-DA-03 — Data Governance Charter Template

### Purpose
Defines the operating model for data governance — ownership, standards, quality, and regulatory obligations.

### Sections to Cover

| Section | Content |
|---|---|
| 1. Governance Purpose & Scope | Why governance exists, domains in scope, out of scope |
| 2. Data Ownership Model | Domain Owners, Data Stewards, Data Custodians — roles and accountabilities |
| 3. Data Classification Policy | Classification tiers (Public/Business/Sensitive/PII/Restricted) + handling rules |
| 4. Data Quality Standards | Dimensions (completeness, accuracy, timeliness, uniqueness), per-entity thresholds |
| 5. Metadata Management | Metadata catalog tool, mandatory metadata fields, lineage tracking |
| 6. Data Access & Privacy | Access approval process, purpose limitation, consent management |
| 7. Regulatory Obligations | GDPR article compliance, HIPAA PHI handling, PCI-DSS card data rules |
| 8. Governance Committee | Committee composition, meeting cadence, decision authority, escalation path |
| 9. Metrics & KPIs | Data quality score, policy compliance rate, issue resolution time |

### Roles & Responsibilities
| Role | Responsibility |
|---|---|
| Domain Owner (Business) | Accountable for data within their domain; approves quality standards |
| Data Steward (Business) | Defines and enforces data quality rules and definitions |
| Data Custodian (Technical) | Implements controls, manages access, ensures technical compliance |
| Data Privacy Officer | Ensures regulatory compliance, handles DSARs, breach notifications |
