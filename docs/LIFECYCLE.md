# ELP lifecycle specification 0.1 — draft

ELP-002 (#9). Normative words MUST, SHOULD and MAY denote requirements, recommendations and options for this specification. This document is proposed, not yet an approved contract.

## Lifecycle and minimum artifact registry

A project MUST identify applicable artifacts by stable IDs independent of paths. The twelve baseline artifact types below are the standard full-stack profile. Small projects MAY combine artifacts in one file if IDs and verification remain distinct. Riskier profiles MAY require additional artifacts. Independent work MAY run concurrently when its explicit dependencies are approved.

| Phase | Baseline artifact types | Required content | Exit evidence |
|---|---|---|---|
| Discovery | REQ requirements | Scope, actors, goals, constraints, success metrics, testable acceptance criteria | Reviewed requirements and exclusions |
| Planning | PLAN roadmap/dependencies | Milestones, tasks, risks, sequencing, estimates, ownership | Acyclic dependencies and approved priorities |
| Architecture | ARCH system context; INFRA topology | C4 boundaries, trust zones, deployment, environments, secrets, costs, resilience | ADRs, risk review, approved boundaries |
| Experience | UX journey; DESIGN contract | Journeys, navigation, component variants, tokens, responsive behavior, all interaction states, accessibility | Approved flows and measurable accessibility criteria |
| Engineering | DATA ER model; STATE transitions; API service sequence | Storage, indexes, migrations, retention, authorization, event contracts, guards, error paths, retries and idempotency | Compatible schemas and contracts; threat review |
| Implementation | TASK task board | Scope, contract IDs, branch, dependencies, acceptance tests, agent ownership | Reviewed changes and test evidence |
| Verification | VERIFY verification/traceability | Requirement-to-contract-to-code-to-test map, test environments, results and security/accessibility checks | Blocking checks pass with current evidence |
| Release | RELEASE deployment/rollback | Build provenance, migrations, smoke tests, rollout, rollback, approval | Approved release and healthy deployment verification |
| Operations | Operational runbooks (additional mandatory when operating a live service) | SLOs, alerts, restore, incident response, cost, maintenance, ownership | Monitoring and recovery verified; feedback captured |

Baseline count: REQ, PLAN, ARCH, INFRA, UX, DESIGN, DATA, STATE, API, TASK, VERIFY, RELEASE. Operations artifacts are conditional on the actual service lifecycle; they cannot be omitted for a live service without documented exception.

## Artifact identity and relationships

IDs use an uppercase type prefix plus a project-local stable positive sequence (e.g. REQ-001, API-014). IDs MUST be unique within a project and MUST NOT be reassigned after retirement. The project ID namespaces cross-project links. Files can move without changing IDs. A file MAY declare multiple artifact records through a manifest. Each artifact has type, phase, version, owner, applicability, approval state, references and verification criteria.

Relationship types: requires (blocking directed edge), relates-to (nonblocking), verifies (evidence/test to requirement or contract), supersedes (new artifact to retired predecessor). Only requires edges participate in scheduling; unknown endpoints and cycles in requires are errors. Downstream impact analysis traverses reverse requires edges and verification links. Cross-project dependencies MUST identify the project and pinned contract version. External dependencies without verified availability remain blocked.

## State model

Artifact review: draft -> in-review -> approved -> superseded or retired. Rejection returns to draft. Material changes to approved content create a new revision requiring review. Approval records identify reviewer, revision, timestamp and evidence; changing a revision invalidates prior approval.

Readiness is derived, not manually asserted: blocked (missing or failed prerequisite), ready (all required prerequisites approved/current), in-progress (claimed ready work), review (implementation submitted), validated (required checks passed), accepted (review and applicable approval recorded). A failure, material upstream change or stale evidence reopens affected work and blocks dependent transitions. Status does not substitute for evidence.

Evidence statuses: missing, pass, fail, stale, invalid, not-applicable. A blocking check passes only on valid current evidence or an explicitly authorized scoped exception. Exceptions MUST identify reason, affected artifact/check, risk, approver, expiry and compensating controls. Not-applicable means genuinely outside scope, not incomplete work. Expired exceptions block.

## Profiles and verification

Minimal, standard, regulated and enterprise profiles are proposed for later implementation. The selected profile MUST record version, required artifact types, applicable security and quality gates and any overrides. Default to standard when no profile is selected. Regulated/enterprise profiles add controls rather than silently weakening the baseline.

Markdown is the human-readable coordination layer. Use versioned JSON Schema, OpenAPI, AsyncAPI, executable state definitions, infrastructure code, migrations and tests as machine-verifiable contracts where relevant. Mermaid is the default diagram syntax; adapters MAY add alternative formats. A rendered diagram is not proof of runtime behavior.

## Gate evaluation

Gate inputs: project/profile version, artifact revision hashes, explicit dependency edges, review decisions, evidence records and scoped exceptions. Results MUST be deterministic for identical inputs and evaluation timestamp. Report each diagnostic with stable code, artifact ID, severity, reason and remediation. Fail closed for absent, invalid or stale blocking evidence. Record gate evaluation time and exact input versions. No scheduler may claim a blocked work package or silently override a gate.

Changes to contract versions trigger downstream impact analysis and revalidation; accepted work remains historical evidence, not proof that a changed contract still passes. Operations incidents and feedback create new requirements rather than bypass the lifecycle.

## Example

REQ-001 specifies login failure and lockout behavior. UX-001 describes the login journey; STATE-001 requires REQ-001 and defines allowed transitions; API-001 requires STATE-001; TASK-001 requires API-001 and UX-001; VERIFY-001 verifies REQ-001, STATE-001 and API-001 using current unit, integration and E2E evidence. A modified lockout contract invalidates dependent approval/evidence and returns affected work to review.

## Follow-on

ELP-003 (#10) translates these definitions into versioned machine-readable schemas and fixtures after this specification is reviewed. ELP-004 (#11) consumes the schemas in package infrastructure. No schema or runtime is claimed implemented here.
