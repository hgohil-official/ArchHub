# Templates: Operations, Runbooks & Site Reliability

> **Category:** Operations, Runbooks & Site Reliability
> **Code Prefix:** T-OPS
> **Framework Alignment:** Google SRE, ITIL 4, AWS Well-Architected (Operational Excellence)
> **Audience:** Solution Architects, SREs, Platform Engineers, On-Call Leads

---

## T-OPS-01 — Operational Runbook Template

### Purpose
Step-by-step operational guide for running, troubleshooting, and recovering a system in production. Every Tier 1 service MUST have a runbook before go-live; runbooks are the last line of defense at 3 AM.

### Template

```markdown
# Runbook: [Service Name]

**Service Owner:** [Team] | **On-Call Rotation:** [Rotation name / PagerDuty schedule]
**SLO:** [Summary — e.g., 99.9% availability, p95 < 200ms]
**Last Validated:** YYYY-MM-DD (runbooks MUST be exercised at least quarterly)

## 1. Service Overview
- Purpose: [One paragraph — what this service does and why it exists]
- Dependencies: [Upstream services, databases, external APIs]
- Consumers: [Downstream services affected if this is degraded]

## 2. Key Dashboards & Logs
| Resource | URL | Purpose |
|---|---|---|
| Golden Signals Dashboard | [URL] | Latency, traffic, errors, saturation |
| Application Logs | [URL] | Structured logs, correlation ID search |
| Distributed Traces | [URL] | Jaeger / X-Ray trace search |
| Infra Metrics | [URL] | CPU / memory / network per pod |

## 3. Common Alerts & Responses

### Alert: [Alert Name — e.g., "Error rate > 1%"]
- **Severity:** SEV-2
- **Symptoms:** [What users experience]
- **First 5 Minutes:** [Immediate checks — dashboards, recent deploys, dependencies]
- **Diagnosis Steps:** [Ordered diagnostic procedure]
- **Resolution Options:** [Rollback / scale up / failover / DB reset]
- **Escalation:** [When and whom to page if not resolved in X minutes]

### Alert: [Next alert...]

## 4. Standard Operating Procedures
- **Deploy:** [Link to deployment pipeline + manual steps]
- **Rollback:** [Exact commands or UI steps with expected rollback time]
- **Scale Up/Down:** [HPA config, manual scale commands]
- **Failover:** [Primary → secondary procedure with validation steps]
- **Data Replay / Backfill:** [Kafka offset reset, event replay command]

## 5. Known Issues & Workarounds
| Issue | Symptom | Workaround | Permanent Fix (ticket) |
|---|---|---|---|

## 6. Emergency Contacts
| Role | Primary | Backup |
|---|---|---|
| Service Owner | [Name/pager] | [Name/pager] |
| Database DBA | | |
| Platform / SRE | | |
| Security Incident Lead | | |

## 7. Post-Incident Review Triggers
- Any SEV-1 or SEV-2 incident requires a blameless post-mortem within 5 business days
- Post-mortems live at [link to PIR folder]
```

### Gold Standard Guidance
- Runbooks must be exercised — a never-tested runbook is fiction. Include a "Last Validated" date and fail the service's ops review if older than 90 days.
- Include exact commands, not "check the database" — at 3 AM, the on-call engineer has zero cognitive budget.
- Every alert listed must correspond to an actual configured alert rule; every alert rule must have a runbook entry.

### Paired Prompt
→ P-DEV-02 — Observability Architecture Designer
→ P-DEV-05 — Disaster Recovery & Chaos Engineering Designer

### Validation Checklist
- [ ] All production alerts have a matching response procedure
- [ ] Rollback procedure has been tested in the last 30 days
- [ ] Emergency contacts have been verified (phone numbers work, people still in role)
- [ ] Dashboards linked are not stale or deprecated

---

## T-OPS-02 — Incident Response Playbook

### Purpose
Defines how an organization detects, communicates, and resolves production incidents. Establishes severity definitions, roles, and communication standards before the pressure of a live incident.

### Template

```markdown
# Incident Response Playbook — [Organization]

## 1. Severity Definitions

| Severity | Definition | Example | Response Time | Paging |
|---|---|---|---|---|
| SEV-1 | Full outage or data loss, revenue-impacting | Prod DB unreachable, checkout broken for all users | 5 min | Auto-page + exec notification |
| SEV-2 | Partial outage or major feature broken | Single region down, payments failing intermittently | 15 min | Auto-page service owner |
| SEV-3 | Degraded performance, workaround exists | Slow dashboard load, non-critical API errors | 1 hour | Ticket + next-business-day |
| SEV-4 | Minor cosmetic or non-user-facing issue | Broken internal report, dev-env flakiness | Best effort | Ticket only |

## 2. Incident Roles (ICS-inspired)

| Role | Responsibility | Who |
|---|---|---|
| Incident Commander (IC) | Owns the response, makes decisions, coordinates roles | Trained IC rotation |
| Communications Lead | Status page updates, stakeholder communication | Rotating |
| Operations Lead | Hands-on remediation, commands execution | Service owner |
| Scribe | Timeline of events, decisions, action items | Observer / EM |

## 3. Incident Workflow

### Detect
- Alert fires → on-call acknowledges within [SLA window]
- If unclear, declare incident — it is cheaper to over-declare than under-declare

### Declare
- Create incident channel `#inc-YYYY-MM-DD-short-description`
- Assign IC, Ops Lead, Comms Lead, Scribe
- Open status page incident (public + internal)

### Diagnose & Mitigate
- Focus on mitigation FIRST, root cause analysis SECOND
- Known quick fixes (rollback, scale, failover) take priority over perfect fixes
- IC keeps a running status update every 15 min in channel

### Resolve
- Monitor for stability for [X minutes] before closing
- Final status page update
- Schedule post-mortem within 48 hours

### Review
- Blameless post-mortem within 5 business days
- Action items tracked to completion

## 4. Communication Standards

### Status Page Updates (SEV-1 / SEV-2)
- **First update:** within 15 minutes of declaration
- **Subsequent updates:** every 30 minutes until resolved
- **Tone:** factual, no blame, no speculation
- **Template:** "We are investigating reports of [symptom] affecting [scope]. Next update in [X] minutes."

### Executive Escalation Triggers
- SEV-1 at declaration
- SEV-2 if not mitigated within 1 hour
- Any incident affecting regulated data or compliance

## 5. Post-Mortem Template Reference
→ T-OPS-03 for the blameless post-mortem template
```

### Gold Standard Guidance
- Severity definitions must be shared with business stakeholders — do not allow engineering to unilaterally downgrade.
- IC is a trained role — not "whoever picks up the page." Train a rotation before you need one.
- Blameless is a cultural practice, not a format — enforce it in post-mortem facilitation.

### Paired Prompt
→ P-DEV-05 — Disaster Recovery & Chaos Engineering Designer

---

## T-OPS-03 — Blameless Post-Mortem Template

### Purpose
Structured review of a significant incident to extract learning, drive systemic improvements, and avoid blame that causes future information hiding.

### Template

```markdown
# Post-Mortem: [Incident Title]

**Incident ID:** INC-YYYY-MM-DD-NNN
**Severity:** SEV-[1/2/3]
**Date:** YYYY-MM-DD | **Duration:** [HH:MM start → HH:MM resolved]
**Author:** [Usually IC or service owner]
**Status:** [Draft / Reviewed / Actions Tracked / Closed]

## 1. Summary (TL;DR — 3–5 sentences)
What happened, what was the impact, what fixed it.

## 2. Impact
| Dimension | Measurement |
|---|---|
| User-facing duration | [X min] |
| Users affected | [N / %] |
| Revenue impact | [$ estimate] |
| Data loss | [Yes / No — scope] |
| Compliance implications | [Describe or N/A] |

## 3. Timeline (UTC)
| Time | Event | Source |
|---|---|---|
| 14:02 | Deployment of v1.42 to production | Deploy log |
| 14:07 | Error rate alert fires in payments service | Alertmanager |
| 14:09 | On-call acknowledges, opens channel #inc-... | Slack |
| 14:14 | IC declares SEV-2, communications started | Channel |
| 14:28 | Rollback to v1.41 initiated | Deploy log |
| 14:34 | Error rate returns to baseline | Grafana |
| 14:45 | Incident resolved, status page closed | Status page |

## 4. Root Cause Analysis (Five Whys)
- **Why did the error rate spike?** Deployment introduced N+1 query on payment lookup.
- **Why was the N+1 not caught?** No load test was run against the pre-prod environment before this deploy.
- **Why was there no load test?** The pre-prod env is not wired to the CI pipeline.
- **Why is it not wired?** It was deferred 2 quarters ago when the platform team was understaffed.
- **Why does it remain deferred?** No clear owner after reorg; backlog item without champion.

## 5. What Went Well
- Alert fired within 5 minutes of user impact
- Rollback procedure worked as documented
- Communications were clear and timely

## 6. What Went Poorly
- Load test gap allowed the regression to ship
- Rollback took 6 minutes longer than RTO target
- Exec was not notified until 20 min after SEV-2 declaration

## 7. Where We Got Lucky
- Error was deterministic — made rollback safe
- Peak traffic was not occurring during the window

## 8. Action Items
| Action | Type | Owner | Priority | Due Date | Ticket |
|---|---|---|---|---|---|
| Wire pre-prod to CI with load-test stage | Prevention | Platform Lead | P0 | YYYY-MM-DD | PLAT-1234 |
| Reduce rollback time to <2 min | Mitigation | Service Owner | P1 | YYYY-MM-DD | SVC-567 |
| Add exec-notification automation on SEV-2 | Process | SRE Lead | P1 | YYYY-MM-DD | SRE-890 |

## 9. Lessons Learned
[2–3 sentences — the institutional lesson, not just the fix. This is what gets shared widely.]

## 10. Review
- Reviewed by: [IC, service EM, architecture, SRE lead]
- Review date:
- Action items reviewed at: [next ops review date]
```

### Gold Standard Guidance
- No names of individuals in cause analysis — describe systems and processes, not people
- Action items must have owners and due dates — untracked actions = nothing learned
- "Where we got lucky" is essential — reveals latent risks that did not manifest this time
- Publish every SEV-1/SEV-2 post-mortem internally — learning opportunities compound

### Paired Prompt
→ P-REV-04 — Architecture Risk Assessor (to turn lessons into risk register updates)

---

## T-OPS-04 — Disaster Recovery (DR) Plan Template

### Purpose
Documents how critical services are recovered from a regional or systemic disaster — complete with RTO/RPO targets, runbook steps, and exercise cadence.

### Template

```markdown
# Disaster Recovery Plan — [System / Program]

**Owner:** [Lead Architect / Platform Lead]
**Last DR Drill:** YYYY-MM-DD | **Next Scheduled:** YYYY-MM-DD
**Plan Version:** | **Approved By:** [CTO / Chief Architect]

## 1. Recovery Objectives by Service Tier
| Tier | Example Services | RTO | RPO | Backup Frequency | DR Region |
|---|---|---|---|---|---|
| Tier 1 (Critical) | Order, Payment, Auth | 1 hour | 5 minutes | Continuous replication | us-west-2 |
| Tier 2 (Important) | Reporting, Search | 4 hours | 1 hour | Hourly snapshot | us-west-2 |
| Tier 3 (Standard) | Batch, Archival | 24 hours | 24 hours | Daily backup | us-west-2 |

## 2. Disaster Scenarios & Response

### Scenario A: Primary Region Unavailable
- **Detection:** [Multi-region health check failure for >5 min]
- **Decision Authority:** CTO or delegated Incident Commander
- **Procedure:**
  1. Declare DR event, open #dr-YYYY-MM-DD channel
  2. DNS failover to DR region (change TTL to 60s 24h in advance if planned)
  3. Promote DR database read-replicas to primary
  4. Scale up DR-region compute to production capacity
  5. Validate smoke tests and synthetic monitors
  6. Update status page, communicate to stakeholders

### Scenario B: Database Corruption
- Point-in-time restore to pre-corruption timestamp
- Validate data integrity before resuming writes
- Reconcile any events that arrived post-corruption

### Scenario C: Ransomware / Security Compromise
- Isolate affected systems from network
- Rotate all credentials and secrets
- Restore from immutable backup (must predate compromise window)
- Engage security incident response (T-SEC-01 referenced)

## 3. Data Backup Strategy
| System | Backup Type | Frequency | Retention | Storage Location | Immutability |
|---|---|---|---|---|---|
| Primary Postgres | Streaming replication + daily snapshot | Continuous + 24h | 35 days | Cross-region S3 | Object Lock enabled |
| Object Store | Versioned + cross-region replication | Continuous | Indefinite | Cross-region bucket | Yes |
| Kafka | Cross-cluster replication | Continuous | 7 days | DR cluster | No (replayable from source) |

## 4. DR Exercise Cadence
- **Tabletop exercise:** Quarterly (walk through scenario without touching systems)
- **Partial failover drill:** Semi-annually (single service or data store)
- **Full regional failover:** Annually (full traffic cutover for defined window)

## 5. RTO/RPO Validation
| Last Drill Date | Scenario | Measured RTO | Measured RPO | Pass/Fail | Actions |
|---|---|---|---|---|---|

## 6. Contacts & Approvals
[DR commander, tech leads, exec approvers, vendor support numbers]
```

### Gold Standard Guidance
- Undocumented RTO/RPO is aspirational, not real — must be measured during drills
- Immutable backups are non-negotiable for ransomware resilience
- DR plan is stale within 6 months of any major architecture change — mandate review gate

### Paired Prompt
→ P-DEV-05 — Disaster Recovery & Chaos Engineering Designer

---

## T-OPS-05 — On-Call Rotation & Service Ownership Charter

### Purpose
Defines who owns what, how on-call works, and the compensation and escalation model. Prevents the "everyone-and-no-one" pattern that kills services.

### Template

```markdown
# On-Call Charter — [Team / Service Group]

## 1. Services Owned
| Service | Tier | Primary On-Call Rotation | Secondary | Escalation |
|---|---|---|---|---|
| Order Service | Tier 1 | Order Team rotation | Order Team Lead | Service VP |
| Reporting | Tier 2 | Data Team rotation | Platform Team | EM |

## 2. Rotation Model
- **Size:** Minimum 5 engineers per rotation (no rotation of 1 or 2)
- **Shift length:** 1 week (Mon 09:00 → Mon 09:00 local time)
- **Handoff ritual:** 30-min handoff meeting with written summary
- **Compensation:** [Stipend / time off / as per HR policy]

## 3. Response Expectations
| Severity | Ack SLA | Action SLA |
|---|---|---|
| SEV-1 | 5 min | 15 min |
| SEV-2 | 15 min | 30 min |
| SEV-3 | 1 hour | Next business day |

## 4. Escalation Chain
Primary → Secondary (after 15 min ack failure) → Service Lead → Service VP → CTO

## 5. On-Call Readiness Checklist (before first shift)
- [ ] VPN access validated
- [ ] Paging tool installed and test-paged
- [ ] Access to all dashboards verified
- [ ] Ran through top 3 runbooks with a senior engineer
- [ ] Has access to break-glass credentials (stored in [vault])

## 6. Toil Budget
- On-call engineer should spend no more than 50% of shift on interrupt work
- If toil exceeds budget, team must fund reliability work next sprint
- Pages/week is a tracked KPI; reviewed monthly
```

### Gold Standard Guidance
- Rotations of <5 people are abuse — rotate people out or merge rotations
- On-call readiness is NOT optional — new engineers shadow before being primary
- Toil budget is a contract, not a suggestion — enforce via EM review
