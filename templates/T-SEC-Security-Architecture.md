# Templates: Security Architecture

> **Category:** Security Architecture
> **Code Prefix:** T-SEC
> **Framework Alignment:** NIST CSF, OWASP, STRIDE, Zero Trust Architecture (NIST SP 800-207)
> **Audience:** Security Architects, Solution Architects, Cloud Security Engineers

---

## T-SEC-01 — Security Architecture Document

### Purpose
Comprehensive security design for a system or program covering all layers of the security stack.

### Sections to Cover

| Section | Content |
|---|---|
| 1. Security Principles | Zero Trust, least privilege, defense in depth, secure by default |
| 2. Threat Model Summary | Key threats identified, risk classification, top mitigations |
| 3. Identity & Access Management | IdP selection, OAuth 2.0/OIDC flows, RBAC/ABAC design, MFA |
| 4. Network Security Controls | WAF, firewall rules, micro-segmentation, private endpoints, DDoS |
| 5. Data Protection | Encryption at rest (AES-256), in transit (TLS 1.2+), key management |
| 6. Secrets Management | Vault/Secrets Manager usage, rotation policies, no hardcoded secrets |
| 7. Vulnerability Management | SAST, DAST, SCA in CI/CD, CVE SLA (Critical 24h, High 7d) |
| 8. Compliance Mapping | Controls mapped to SOC 2 / ISO 27001 / GDPR / HIPAA / PCI-DSS |
| 9. Incident Response | Detection, containment, eradication, recovery, post-mortem process |
| 10. Security Testing Plan | Penetration test cadence, red team scope, bug bounty |

### Gold Standard Guidance
- Every sensitive data flow must have encryption documented
- IAM roles must follow least-privilege — no role attached to admin policy
- Compliance mapping must show evidence, not just assertion

### Paired Prompt → P-DES-08 — Security Architecture Reviewer

---

## T-SEC-02 — Threat Model (STRIDE)

### Purpose
Systematic identification and mitigation of threats against a system using the STRIDE framework.

### STRIDE Categories
| Category | Threat Type | Example |
|---|---|---|
| **S**poofing | Identity impersonation | Attacker claims to be another user |
| **T**ampering | Data modification | Man-in-the-middle alters API payload |
| **R**epudiation | Denying actions | User denies placing an order |
| **I**nformation Disclosure | Unauthorized data exposure | API leaks PII in error messages |
| **D**enial of Service | Availability disruption | Flood of requests overwhelms service |
| **E**levation of Privilege | Unauthorized access level | Regular user gains admin access |

### Template Structure

```
1. System Boundary Definition
   - Assets in scope, data stores, external entities, trust boundaries

2. Data Flow Diagram
   - DFD Level 1 showing all flows and trust boundary crossings

3. Threat Enumeration
   | Threat ID | Component | STRIDE Category | Threat Description | Severity | Likelihood |

4. Mitigations Per Threat
   | Threat ID | Current Mitigation | Mitigation Status | Residual Risk |

5. Threat Priority Matrix
   High Severity + High Likelihood = Critical (must mitigate before go-live)
   High Severity + Low Likelihood = High (mitigate in next sprint)
   Low Severity + High Likelihood = Medium (mitigate in current quarter)
   Low Severity + Low Likelihood = Low (accept or monitor)
```

### Gold Standard Guidance
- Threat model must be updated with every major feature addition
- External team or red team should validate the threat model annually
- All Critical threats must be mitigated before production launch

### Paired Prompt → P-DES-08 — Security Architecture Reviewer

---

## T-SEC-03 — Zero Trust Architecture Design Template

### Purpose
Design blueprint for implementing Zero Trust security — "never trust, always verify" across all network, identity, and application layers.

### Zero Trust Principles
1. Verify explicitly — authenticate and authorize every request based on all available data points
2. Use least privilege access — limit user access with JIT/JEA, risk-based adaptive policies
3. Assume breach — minimize blast radius, segment access, verify end-to-end encryption

### Sections to Cover

| Section | Content |
|---|---|
| 1. Identity Provider Design | Primary IdP, federation with external IdPs, MFA enforcement policy |
| 2. Device Trust Requirements | Device enrollment, compliance checks, conditional access policies |
| 3. Network Micro-segmentation | Segment definitions, east-west traffic controls, default-deny posture |
| 4. Application Access Proxy | Zero Trust Network Access (ZTNA) design, clientless vs. agent-based |
| 5. Continuous Verification Policy | Session duration limits, re-authentication triggers, anomaly detection |
| 6. Lateral Movement Prevention | Service account restrictions, network segment isolation, just-in-time access |
| 7. Privileged Access Management | PAM solution, just-in-time elevation, session recording for privileged sessions |
| 8. Monitoring & Analytics | SIEM integration, UBA/UEBA, Zero Trust score dashboard |
