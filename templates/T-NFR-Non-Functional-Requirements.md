# Templates: Non-Functional Requirements (NFR)

> **Category:** Non-Functional Requirements
> **Code Prefix:** T-NFR
> **Framework Alignment:** ISO/IEC 25010 (SQuaRE), TOGAF NFR Framework, FURPS+
> **Audience:** Solution Architects, Systems Engineers, QA Architects

---

## T-NFR-01 — NFR Specification Template

### Purpose
Captures all non-functional requirements for a system in a structured, measurable format. NFRs drive architectural decisions and must be as precise as functional requirements.

### Quality Attributes and Examples

| Category | ID | Scenario | Requirement | Verification Method |
|---|---|---|---|---|
| **Performance** | NFR-PERF-01 | Standard user load | API response ≤200ms at p95 under 1,000 concurrent users | Load test with k6 |
| **Performance** | NFR-PERF-02 | Batch processing | Nightly batch completes within 4-hour window | Batch timing in CI/CD |
| **Scalability** | NFR-SCAL-01 | Traffic spikes | Handles 10x normal load for 30 minutes, no SLA degradation | Stress test |
| **Scalability** | NFR-SCAL-02 | Data growth | Supports 5 years at 20% YoY growth, no schema changes | Capacity modeling |
| **Availability** | NFR-AVAIL-01 | Production uptime | 99.9% availability (≤43.8 min/month downtime) | Uptime monitoring |
| **Availability** | NFR-AVAIL-03 | Recovery | RTO ≤4 hours, RPO ≤1 hour for Tier 1 services | DR drill results |
| **Security** | NFR-SEC-01 | Authentication | All API access requires OAuth 2.0 / JWT | Security code review |
| **Security** | NFR-SEC-02 | Encryption at rest | All PII encrypted AES-256 | Infrastructure audit |
| **Security** | NFR-SEC-03 | Encryption in transit | All communication TLS 1.2+ | SSL scan |
| **Maintainability** | NFR-MAINT-01 | Code coverage | Unit test coverage ≥80%, critical paths 100% | CI pipeline |
| **Compliance** | NFR-COMP-01 | GDPR | Right to erasure within 30 days of request | Process audit |

### Gold Standard Guidance
- Every NFR must have a measurable threshold — "fast" and "highly available" are not valid
- Verification methods must be executable — not "manual review"
- NFRs must be validated with business owners, not just assumed by architects

### Paired Prompt → P-REQ-02 — Non-Functional Requirements Generator

---

## T-NFR-02 — Service-Level Objectives (SLO) Template

### Purpose
Defines reliability targets for a service with associated error budgets. Bridges business availability requirements with engineering practices.

### Template Structure

```
## SLO Definitions
| SLO ID | Category | SLI Definition | SLO Target | Window | Error Budget |
SLO-01 | Availability | % requests returning 2xx/3xx | 99.9% | Rolling 30 days | 43.8 min/month
SLO-02 | Latency | % requests completing <200ms | 95% | Rolling 7 days | 5% of requests
SLO-03 | Error Rate | % requests NOT resulting in 5xx | 99.5% | Rolling 30 days | 0.5%

## Error Budget Policy
>50% remaining → Normal velocity
25-50% remaining → Increased reliability focus; review recent incidents
<25% remaining → Feature freeze; reliability work only
0% exhausted → Incident review required; no feature releases

## Burn Rate Alerting
14.4x burn rate over 1 hour → Page immediately (Critical)
6x burn rate over 6 hours → Page during business hours (High)
3x burn rate over 3 days → Create ticket (Medium)

## Review Cadence
Weekly: Engineering reviews burn rate
Monthly: SLO targets reviewed against actuals
Quarterly: SLO targets renegotiated with business stakeholders
```

---

## T-NFR-03 — Resiliency & Fault Tolerance Design Template

### Purpose
Documents how a system behaves when components fail and how quickly it recovers.

### Sections to Cover

| Section | Content |
|---|---|
| 1. Failure Mode Analysis | Component | Failure Mode | Impact | Probability | Detection |
| 2. Redundancy Strategy | Component | Redundancy Type | Min Instances | Failover Time |
| 3. Recovery Targets | Service Tier | RTO | RPO | Backup Frequency |
| 4. Resilience Patterns | Pattern | Where Applied | Configuration |
| 5. Chaos Engineering Tests | Test | Method | Expected Behavior | Frequency |
| 6. Failover Runbook Reference | Links to operational runbooks for Tier 1 components |

### Resilience Patterns to Document
- **Circuit Breaker** — threshold, open/half-open/closed transitions, fallback behavior
- **Retry with Backoff** — max retries, delay strategy (linear/exponential/jitter)
- **Bulkhead** — thread pool isolation, max concurrent requests
- **Timeout** — connection and read timeouts per dependency
- **Idempotency** — idempotency key strategy for mutating operations

### Chaos Engineering Scenarios (Minimum)
- Pod/service kill → auto-restart within SLA
- Database primary failure → failover within RTO
- Network partition → circuit breaker activates
- High CPU stress → auto-scaling triggers
