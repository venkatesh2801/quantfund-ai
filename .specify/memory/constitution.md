<!--
Sync Impact Report
- Version change: 1.0.0 → 1.0.0 (no changes)
- List of modified principles: none
- Added sections: none
- Removed sections: none
- Templates requiring updates: plan-template.md (✅ aligned); spec-template.md (✅ aligned); tasks-template.md (✅ aligned); commands/*.md (not present)
- Follow-up TODOs: none
-->

# QuantFund AI Constitution

## Core Principles

### I. Security & Compliance
All design and implementation decisions MUST adhere to industry-standard secure
coding practices and applicable financial regulations (e.g. GDPR, PCI‑DSS,
local securities laws). Sensitive data must be encrypted in transit and at rest,
credentials stored securely, and access controls audited. Security reviews are
required for any new data flow or third‑party dependency.

*Rationale*: Financial data is highly sensitive and regulated; lapses expose
users and the organization to legal, reputational, and financial risk.

### II. Data Privacy & Integrity
Personal, questionnaire, and fund data MUST be collected minimally, stored
with strong integrity checks, and accessible only to authorized components.
Pipelines must validate inputs, handle corrupt or missing records gracefully, and
maintain audit trails. Data retention policies and anonymization techniques
shall be documented and enforced.

*Rationale*: Trust in our analysis depends on accurate, private data; errors or
leaks undermine both user confidence and model effectiveness.

### III. Model Transparency & Auditability
Machine learning components MUST be versioned, logged, and accompanied by
explanatory metadata (features used, training dataset snapshot, hyperparameters,
performance metrics). Predictions should be reproducible, and there must be a
clear path for investigating any decision (e.g., risk classification).

*Rationale*: Regulators and users require justification for automated financial
advice; transparent models reduce bias and support debugging.

### IV. Test-First Development (NON-NEGOTIABLE)
All code—including backend API endpoints, database migrations, and ML training
scripts—MUST have tests written before implementation. Unit tests, contract
tests, and integration tests are mandatory. Models require evaluation metrics as
part of their test suite, and tests must fail before the corresponding code is
added.

*Rationale*: Rigorous testing prevents regressions, ensures reliability, and is
critical in a domain where errors can have monetary consequences.

### V. Observability & Performance
The system MUST emit structured logs, metrics, and tracing information for
business-critical flows. Performance targets (e.g., API latency, model scoring
throughput) shall be defined and monitored, and automated benchmarks
established. Alerts must trigger on anomalies in behavior or resource usage.

*Rationale*: 24/7 availability and quick issue resolution are essential in
fintech; lacking observability impedes diagnosis and harms service quality.

## Technical & Regulatory Requirements
The backend shall use FastAPI with Python 3.x, connecting to PostgreSQL for data
storage. Scikit-learn (or a compatible framework) shall produce the ML models.
The frontend will be minimal HTML/CSS/JS without heavy frameworks. All software
components must be containerizable and deployable via the project's CI/CD
pipeline. Compliance requirements (data encryption, audit logging, consent
management) are enforced at design time and verified in code reviews.

## Development Workflow
Pull requests require at least one peer review and successful execution of the
full test suite. CI pipelines must run linting, formatting, security scans, and
model validation checks. Database schema changes use migration files tracked in
version control. Any deviation from core principles must be documented in the
PR and approved by the project lead. Model retraining, dataset updates, and
evaluation must be reproducible through provided scripts.

## Governance
The constitution supersedes all other practices for QuantFund AI. Amendments
require a written proposal submitted as a pull request, explicit team approval
(majority of active maintainers), and, when applicable, a migration plan to
bring existing code into compliance. Versioning follows semantic rules:
- **MAJOR** bump for incompatible principle changes or removals
- **MINOR** bump for added principles or substantial new guidance
- **PATCH** bump for clarifications, wording fixes, or non‑substantive edits

All PRs and reviews MUST reference the relevant principle(s) they affect. A
formal compliance review is conducted quarterly to ensure ongoing adherence.
Runtime development guidance lives in `docs/development.md` and any other
linked resources.

**Version**: 1.0.0 | **Ratified**: 2026-02-27 | **Last Amended**: 2026-02-27
