---
title: "Lifecycle specification"
status: draft
---

# Lifecycle specification — draft

| Phase | Primary artifacts | Gate |
|---|---|---|
| Discovery | Vision, scope, requirements, success metrics | Testable scope |
| Planning | Milestones, dependency graph, risks | Prioritized work |
| Architecture | C4, topology, ADRs, environments | Approved boundaries and cost assumptions |
| Experience | Journey, navigation, design contract, accessibility | Approved UX and interaction states |
| Engineering | ERD, API, storage, states, security and permissions | Compatible contracts and failure paths |
| Implementation | Task packets, code, review records | Contract-aware review and integration |
| Verification | Traceability, executable tests, evidence | Blocking tests pass |
| Release | Deployment, migrations, rollback, smoke tests | Production readiness and approval |
| Operations | SLO, incidents, restore, maintenance | Verified ownership and monitoring |

## Baseline 12 artifacts

Requirements; roadmap/dependencies; C4 system architecture; infrastructure topology; user journey; design contract; ER model; state transitions; API/service sequence; task board; verification/traceability; deployment/rollback. Profiles may mark artifacts not applicable with a recorded reason and approval. Gate evaluation must not substitute documentation for executable test evidence. Independent tasks may proceed concurrently when prerequisites pass. Changes to contracts trigger impact analysis and revalidation.

Default Mermaid diagrams, optional D2, PlantUML, Graphviz and DBML. Structured contracts (OpenAPI, JSON Schema, state definitions, design tokens and permissions) remain machine-readable sources of truth. Do not couple the package to an online editor or copy third-party code without permission.
