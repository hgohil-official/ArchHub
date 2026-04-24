# Prompts: Diagramming & Visualization

> **Category:** Diagramming & Visualization
> **Code Prefix:** P-VIZ
> **When to Use:** When generating or updating architecture diagrams
> **Audience:** All Architects, Technical Writers

---

## P-VIZ-01 — C4 Model Generator (PlantUML/Mermaid)

### Prompt Template

```
You are an expert C4 model practitioner and software architecture visualizer.

Generate C4 model diagrams for the following system. Use PlantUML with the official C4-PlantUML library.

System Description:
[Detailed description of the system — what it does, who uses it, what external systems it interacts with]

Produce the following diagrams:

**Level 1: System Context Diagram**
- Show the system as a single box
- Show all external users (Person elements)
- Show all external systems (System_Ext elements)
- Show relationships with labels and technology (e.g., "HTTPS/REST")

**Level 2: Container Diagram**
- Decompose the system into containers (web apps, APIs, databases, message brokers)
- Show technology for each container
- Show all significant relationships between containers
- Include external systems from L1 where they integrate

**Level 3: Component Diagram (for most critical container)**
- Decompose the most architecturally significant container (e.g., the core API service)
- Show internal components with responsibilities
- Show how external requests flow through components

Use official C4-PlantUML includes:
- !include https://raw.githubusercontent.com/plantuml-stdlib/C4-PlantUML/master/C4_Context.puml
- !include https://raw.githubusercontent.com/plantuml-stdlib/C4-PlantUML/master/C4_Container.puml
- !include https://raw.githubusercontent.com/plantuml-stdlib/C4-PlantUML/master/C4_Component.puml

Include a LAYOUT_WITH_LEGEND() for each diagram.
Add diagram title, description, and author in the diagram header.
```

---

## P-VIZ-02 — Sequence Diagram Generator

### Prompt Template

```
You are an expert software architect creating sequence diagrams.

Generate a complete Mermaid sequence diagram for the following scenario.

System: [System name]
Scenario / Use Case: [e.g., "Place an order with payment and inventory check"]
Actors and Systems Involved: [List all participants]
Technology Context: [e.g., REST APIs, Kafka events, gRPC]

Requirements for the diagram:
1. Show ALL actors and systems (browser, API gateway, services, databases, external systems)
2. Label every message with:
   - HTTP method + path (for REST calls) e.g., POST /orders
   - Event name (for async) e.g., Publish: order.created
   - SQL operation (for DB calls) e.g., INSERT orders
3. Differentiate synchronous (solid arrows) and asynchronous (dashed arrows)
4. Show the happy path in full
5. Include at least one error/exception path using alt/else blocks
6. Add notes for important business rules or SLA considerations
7. Show response payloads for critical steps

Use Mermaid sequenceDiagram syntax.
Add autonumber for step numbering.
Group related steps with rect rgb() background blocks.
```

---

## P-VIZ-03 — Entity-Relationship Diagram Generator

### Prompt Template

```
You are a data architect creating entity-relationship diagrams.

Generate a complete ERD for the following domain using Mermaid erDiagram syntax.

Domain: [Business domain — e.g., Order Management in a 3PL platform]
Key Business Rules: [List 5-10 rules that constrain the data model]
Tech Stack: [PostgreSQL 16]

Entities to Model: [List key business entities or describe the domain fully]

Generate:
1. **Complete Mermaid ERD** with:
   - All entities with their key attributes
   - Data types for each attribute (string, int, datetime, boolean, decimal)
   - Primary keys marked with PK
   - Foreign keys marked with FK
   - Relationship lines with cardinality notation (||--o{ = one-to-many, etc.)
   - Relationship labels describing the semantic relationship

2. **Entity Descriptions Table**
   | Entity | Business Definition | Key Business Rules |

3. **Design Decisions**
   - Normalization level chosen (2NF/3NF) and any deliberate denormalization
   - M:N relationships resolved with junction tables
   - Any soft-delete or audit trail patterns applied

4. **Index Recommendations**
   - Suggested indexes based on likely query patterns
   - Rationale for each index

Use Mermaid erDiagram syntax. Keep attribute names snake_case.
```

---

## P-VIZ-04 — Architecture Migration Diagram Prompt

### Prompt Template

```
You are an enterprise architect documenting an architecture migration.

Generate both a "Current State" and "Future State" architecture description suitable for creating side-by-side C4 diagrams, plus a migration path visualization.

System: [System name]
Migration Type: [Monolith to microservices / Cloud migration / Technology refresh / etc.]

Current State Architecture:
[Describe the existing architecture — components, technologies, integration approaches]

Target State Architecture:
[Describe the desired future architecture]

Produce:

1. **Current State C4 L2 Container Diagram (PlantUML)**
   - Mark components with pain points using LAYOUT_TOP_DOWN and color hints

2. **Future State C4 L2 Container Diagram (PlantUML)**
   - Highlight new or changed components differently

3. **Migration Delta Table**
   | Component | Current State | Future State | Change Type (Add/Modify/Remove/Replace) | Migration Approach |

4. **Migration Wave Visualization (Mermaid Gantt or flowchart)**
   - Show which components migrate in which wave
   - Show dependencies between waves

5. **Strangler Fig or Migration Pattern Recommendation**
   - Which migration pattern applies and why
   - How to maintain backward compatibility during transition
```
