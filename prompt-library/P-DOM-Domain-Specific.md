# Prompts: Domain-Specific Architecture

> **Category:** Domain-Specific Architecture
> **Code Prefix:** P-DOM
> **When to Use:** Building architectures for specific industries and domains
> **Audience:** Solution Architects, Domain Experts, Product Architects

---

## P-DOM-01 — 3PL / Logistics Platform Architect

### Prompt Template

```
You are a solutions architect specializing in Third-Party Logistics (3PL) and supply chain platforms.

Design a comprehensive architecture for a 3PL platform with the following characteristics.

Business Context:
- Client Base: [e.g., 50 enterprise B2B clients]
- Shipment Volume: [e.g., 100,000 shipments per day]
- Warehouse Locations: [e.g., 5 fulfillment centers across US]
- Carrier Integrations: [e.g., FedEx, UPS, USPS, DHL]
- Client Integration: [How clients connect — API, EDI, portal, or all three]

Business Capabilities to Support:
- Order Management (receive, validate, route, track orders)
- Warehouse Management System (WMS) integration
- Carrier Selection & Label Generation
- Real-Time Shipment Tracking
- Inventory Management
- Returns Processing
- Client Portal (visibility, reporting)
- Billing & Invoicing

Technical Requirements:
- Real-time tracking latency: [e.g., <30 seconds from carrier event to client visibility]
- API availability: [e.g., 99.9%]
- Multi-tenant: [Yes — each client is isolated]

Design the architecture covering:
1. **Domain Decomposition** (bounded contexts per capability)
2. **Service Catalog** with responsibilities per service
3. **Carrier Integration Design** (how to integrate with multiple carriers without tight coupling)
4. **Real-Time Tracking Architecture** (event pipeline from carrier webhooks to client)
5. **WMS Integration Pattern** (connecting to third-party WMS systems)
6. **Multi-Tenant Data Model** (tenant isolation approach)
7. **Client API Design** (what capabilities clients access via API)
8. **Reporting & Analytics Architecture** (operational reporting and client SLA dashboards)
9. **Technology Stack Recommendations** (with rationale for logistics-specific choices)
10. **C4 L2 Container Diagram** (in PlantUML)
```

---

## P-DOM-02 — SaaS Multi-Tenant Architecture Designer

### Prompt Template

```
You are a SaaS architect specializing in multi-tenant platform design.

Design a multi-tenant SaaS architecture for the following product.

Product Description: [What the SaaS product does]
Expected Scale:
  - Tenants: [Number of organizations / companies]
  - Users per tenant: [Range — e.g., 10-500 users per tenant]
  - Total users: [Aggregate estimate]
  - Data per tenant: [Rough data volume estimate]
Tenant Segmentation: [All tenants similar / tiered plans (Free/Pro/Enterprise)]
Compliance: [GDPR / SOC 2 / HIPAA / none]
Customization Needs: [Do tenants need custom branding, configurations, or integrations?]

Design the multi-tenancy model covering:

1. **Tenancy Model Selection**
   Evaluate and recommend: Silo / Pool / Bridge (Hybrid)
   With trade-off analysis specific to this product.

2. **Tenant Isolation Strategy**
   - Database: Separate DB / Separate Schema / Row-Level Security (RLS) / Combination
   - Application: Single instance multi-tenant / Namespace isolation / Container per tenant
   - Storage: S3 prefix isolation / separate buckets
   - Networking: Shared VPC / VPC per tenant (enterprise tier)

3. **Data Model for Multi-Tenancy**
   - tenant_id propagation strategy
   - RLS policies (PostgreSQL example)
   - Cross-tenant data prevention

4. **Feature Flagging & Plan Enforcement**
   - Feature flag architecture
   - Plan limits enforcement (API rate limiting, storage quotas)
   - Upgrade/downgrade handling

5. **Tenant Onboarding Automation**
   - Self-service signup flow architecture
   - Provisioning pipeline (database schema setup, default data, billing initialization)
   - Onboarding event architecture

6. **Billing Integration**
   - Stripe / Recurly integration architecture
   - Usage metering approach
   - Invoice generation

7. **Tenant Administration**
   - Super-admin portal for platform operators
   - Tenant admin portal for tenant admins
   - Impersonation capability (with audit trail)

8. **Security Considerations**
   - Cross-tenant data leakage prevention
   - Tenant-specific encryption keys (for Enterprise tier)
```

---

## P-DOM-03 — AI/ML Platform Architecture Prompt

### Prompt Template

```
You are an MLOps architect designing an enterprise AI/ML platform.

Design a production-grade MLOps architecture for the following context.

Organization: [Type, size, data maturity]
ML Use Cases to Support:
  - [Use Case 1 — e.g., "Demand forecasting for inventory optimization"]
  - [Use Case 2 — e.g., "Carrier route optimization using historical performance"]
  - [Use Case 3 — e.g., "Anomaly detection for shipment delay prediction"]
Data Sources: [Describe available data sources and volumes]
Team: [Data scientists, ML engineers, data engineers — sizes and skills]
Deployment Environment: [Cloud provider and existing infrastructure]
Model Serving Requirements:
  - Real-time inference: [Yes/No — latency requirement]
  - Batch prediction: [Yes/No — frequency]
Compliance: [Any model explainability, audit, or bias requirements]

Design the MLOps platform covering:

1. **Feature Store Design**
   - Online vs. offline feature store architecture
   - Feature computation and backfill pipeline
   - Feature versioning and lineage
   - Technology recommendation (Feast / Tecton / AWS SageMaker Feature Store)

2. **Training Pipeline Architecture**
   - Experiment tracking (MLflow / Weights & Biases)
   - Distributed training approach
   - Hyperparameter tuning strategy
   - Data versioning (DVC / Delta Lake)

3. **Model Registry**
   - Model versioning and lineage
   - Staging workflow (dev → staging → production)
   - Model card documentation standard

4. **Model Serving Infrastructure**
   - Real-time serving design (latency target, SLO)
   - Batch serving pipeline
   - A/B testing and shadow deployment architecture
   - Technology (SageMaker / Seldon / Triton / FastAPI custom)

5. **Monitoring & Observability**
   - Data drift detection (feature distribution changes)
   - Concept drift detection (model performance degradation)
   - Prediction monitoring and alerting
   - Retraining trigger strategy

6. **Governance & Explainability**
   - Model audit trail
   - Explainability approach (SHAP, LIME) where required
   - Bias detection and reporting

7. **Data Platform Integration**
   - How ML platform connects to existing data lake / warehouse
   - Real-time data ingestion for online features
```

---

## P-DOM-04 — Event-Driven Commerce Architecture

### Prompt Template

```
You are an e-commerce architect specializing in event-driven systems.

Design an event-driven architecture for the following commerce scenario.

Platform Type: [B2C E-commerce / B2B Marketplace / D2C Brand / Multi-vendor Marketplace]
Scale:
  - Orders per day: [e.g., 50,000]
  - Peak multiplier: [e.g., 10x during sales events]
  - Product catalog size: [e.g., 500,000 SKUs]
  - Seller/vendor count: [If marketplace — number of sellers]
Key Integrations: [Payment processor, fulfillment, ERP, CRM, email/SMS]
Compliance: [PCI-DSS for payments / GDPR / other]

Design the event-driven architecture covering:

1. **Domain Events Catalog**
   Map the full event lifecycle for:
   - Order lifecycle (cart.created → order.placed → payment.captured → order.confirmed → fulfillment.requested → shipped → delivered → returns)
   - Inventory events (inventory.reserved → inventory.committed → inventory.released)
   - Payment events (payment.initiated → payment.authorized → payment.captured → payment.refunded)
   - Notification events (triggered from domain events above)

2. **Order Lifecycle Architecture**
   - State machine for order status transitions
   - Which service owns each state transition
   - Compensating transactions for failures (Saga pattern)
   - Exactly-once payment processing design

3. **Inventory Management Architecture**
   - Reservation model (prevent overselling)
   - Eventually consistent inventory counts (analytics) vs. strongly consistent reservations (transactional)
   - Multi-warehouse inventory routing

4. **Notification System Architecture**
   - Event-driven notification pipeline
   - Channel routing (email, SMS, push, webhook)
   - Template management
   - Delivery tracking and retry

5. **Fraud Detection Pipeline**
   - Real-time fraud scoring architecture
   - Event stream processing for pattern detection
   - Integration with payment gateway for 3DS

6. **Real-Time Personalization**
   - Behavioral event capture
   - Real-time feature computation for recommendation engine

7. **Event Store Design**
   - Event sourcing considerations for order entity
   - Event replay for analytics and debugging
   - Kafka topic design (partitioning strategy for this domain)

8. **C4 L2 Container Diagram** (PlantUML)
