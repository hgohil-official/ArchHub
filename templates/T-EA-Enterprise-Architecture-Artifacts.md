# Templates: Enterprise Architecture Artifacts (TOGAF-Aligned)

> **Category:** Enterprise Architecture Artifacts
> **Code Prefix:** T-EA
> **Framework Alignment:** TOGAF ADM Phases A–H, Zachman Framework, ArchiMate 3.x
> **Audience:** Enterprise Architects, Chief Architects, EA Practice Leads

---

## T-EA-01 — Architecture Principles Catalog

### Purpose
Fundamental rules governing architectural decisions across the enterprise. Principles serve as the foundation against which all solutions are evaluated.

### Template Structure
```
# Architecture Principles Catalog — [Organization Name]
Version | Owner: Chief Architect | Last Reviewed: YYYY-MM-DD

## Business Architecture Principles
### BP-01: [Principle Name]
- Statement: [One clear declarative sentence]
- Rationale: [Business motivation]
- Implications for Architecture: [Design impact]
- Implications for Operations: [Operational impact]
- Owner: [Role]

## IT Architecture Principles
### IP-01: [Principle Name]
[same structure as above]
```

### Example Principles
- **Reuse Before Buy, Buy Before Build** — maximize value from existing assets
- **Design for Failure** — every component assumes dependencies will fail
- **API-First** — capabilities exposed via APIs before building UIs
- **Data as a Product** — domains own and publish data with quality SLAs

### Gold Standard Guidance
- Maximum 15–20 principles — quality over quantity
- Each principle needs both architecture AND operations implications
- Review annually; retire principles that are no longer relevant
- Number principles for citation in ADRs and ARB submissions

### Paired Prompt → P-EA-03 — Architecture Principles Generator

---

## T-EA-02 — Business Capability Map

### Purpose
Structured inventory of WHAT the business does, independent of how. Foundation of business architecture and primary tool for identifying technology gaps.

### Template Structure
```
# Business Capability Map — [Organization]
Level 1 Capabilities table (Capability | Description | Business Owner)
Level 2 Breakdown per L1 (L2 Capability | Description | Current Maturity 1-5 | Target Maturity | Strategic Importance)
Maturity Scale: 1=Initial, 2=Developing, 3=Defined, 4=Managed, 5=Optimizing
Capability Heat Map: Red=Critical Gap, Amber=Improvement Needed, Green=Target Met
```

### Gold Standard Guidance
- Capabilities describe WHAT, never HOW — avoid tech/process names
- Each L2 capability owned by a single business owner (not IT)
- Heat map generated from maturity scores, not subjective opinion

### Paired Prompt → P-EA-01 — Business Capability Gap Analyzer

---

## T-EA-03 — Application Portfolio Catalog

### Purpose
Complete enterprise application inventory enabling rationalization, investment planning, and lifecycle management.

### Template Structure
Columns: App ID | App Name | Business Capability | Business Owner | Lifecycle Status | Tech Stack | Vendor/License | Hosting | Integration Dependencies | Rationalization Recommendation

Lifecycle Status: Active / Maintain / Sunset (date) / Retired
Rationalization: Invest / Maintain / Migrate / Retire

### Gold Standard Guidance
- Every application must have a business owner — "IT" is not valid
- Integration dependencies must be current — stale data causes migration failures
- Rationalization reviewed by business owners before publishing

### Paired Prompt → P-AI-02 — Tech Debt Analyzer

---

## T-EA-04 — Technology Standards Catalog

### Purpose
Approved technologies for enterprise use, ensuring consistency, reducing risk, and enabling governance.

### Template Structure
Columns: Category | Standard | Approved Version(s) | Approved Use Cases | Support Status | Exceptions Process | Review Date

### Gold Standard Guidance
- Never use "Latest" as a version spec — always pin to major.minor
- Review catalog at minimum semi-annually
- Include exceptions process — blanket prohibitions are impractical

---

## T-EA-05 — Business Interaction Matrix

### Purpose
Visualizes how organizational units or capabilities interact — information flows, service dependencies, integration points.

### Template Structure
Matrix: From (rows) x To (columns) showing interaction type and direction
Interaction Types: API (sync) | Event (async) | Batch | Portal (human-mediated)

### Paired Prompt → P-DES-06 — Integration Pattern Selector

---

## T-EA-06 — Application/Data Matrix (CRUD Matrix)

### Purpose
Maps which applications Create, Read, Update, Delete each data entity — establishing data ownership and authoritative sources.

### Template Structure
Matrix: Data Entity (rows) x Application (columns) showing CRUD codes
Rule: Only ONE application should have "C" (Create) per entity — this is the System of Record

---

## T-EA-07 — Architecture Roadmap

### Purpose
Transition path from current state to target state, sequenced as work packages across time horizons.

### Sections to Cover
- Current State Summary (limitations, pain points)
- Target State Vision
- Transition Architectures (Wave 1, Wave 2, Wave 3)
- Per-wave: Work Package | Description | Impacted Systems | Effort | Dependencies
- Risk Register per work package
- Success KPIs with current vs. target vs. target date

### Effort Scale: XS=<1wk | S=1-2wk | M=2-4wk | L=1-2mo | XL=2mo+

### Paired Prompt → P-EA-05 — Digital Transformation Roadmap Generator

---

## T-EA-08 — Capability Assessment Template

### Purpose
Evaluates current state and gap of a specific business capability across People, Process, Technology, and Data dimensions.

### Template Structure
```
Maturity Summary table: Dimension | Current Maturity | Target Maturity | Gap
Dimension Detail: Current State | Target State | Gap Actions (per dimension)
Recommended Investments: Investment | Priority | Effort | Impact | Timeline
```

### Paired Prompt → P-EA-01 — Business Capability Gap Analyzer

---

## T-EA-09 — EA Maturity Model Assessment

### Purpose
Evaluates the maturity of the EA practice itself (not individual capabilities), enabling continuous improvement of the EA function.

### Practice Areas to Score (1–5)
- EA Governance (ARB charter, decision processes)
- EA Repository (tooling, artifact management)
- Stakeholder Engagement (roadshow cadence, business relationships)
- EA Methodology (TOGAF adoption, ADM usage)
- EA Tooling (modeling tools, repository platform)
- EA Metrics (value KPIs, outcome tracking)

---

## T-EA-10 — Stakeholder Map Matrix

### Purpose
Identifies all stakeholders affected by or influencing an architecture initiative, enabling targeted communication and engagement.

### Template Structure
Columns: Stakeholder | Role/Title | Org Unit | Concerns | Power (High/Low) | Interest (High/Low) | Engagement Approach | Frequency

Power/Interest Grid:
- High Power + High Interest → Manage Closely
- High Power + Low Interest → Keep Satisfied (Monitor)
- Low Power + High Interest → Keep Informed
- Low Power + Low Interest → Monitor
