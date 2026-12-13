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

## Agent-readiness engineering profile (proposed, ELP-027)

For public web applications and explicitly authorized machine-facing services, assess a versioned optional profile across the existing nine phases. Do not alter the twelve baseline artifacts; extend them with profile requirements and evidence. Record approved non-applicability or exceptions. See #37.

| Phase | Profile requirements |
|---|---|
| Discovery | Public resource inventory, permitted crawling/search/training purposes, agent audiences and measurable objectives |
| Planning | Agent journeys, capability scope, licensing/data rights, IP and disclosure approval |
| Architecture | Public/private route boundaries, versioned interfaces and discovery metadata |
| Experience | Accessible semantic navigation, agent workflows and human approval states |
| Engineering | Canonical URLs, sitemap/robots, structured data, optional llms.txt/Markdown, API/MCP and experimental WebMCP where supported; threat model and authorization |
| Implementation | Approved adapters, local fixtures, versioned contracts and controlled side effects |
| Verification | Crawl coverage, retrieval relevance, observable citation/mention results, task success, accuracy, cost and security regression evidence |
| Release | Applicable checks pass, private resources protected, owner approves disclosure and distribution |
| Operations | Authorized monitoring, drift detection, rollback, audit and policy changes |

Repository AGENTS.md and skills are engineering instructions, not search ranking directives. Website discovery proposals do not guarantee indexing, citation or ranking. Never conflate retrieval with model training. Metrics identify model/provider, date, sample size and baseline; no fabricated evidence. Offline validation is the default, and network-backed checks require explicit authorization.

Before separate product implementation or publication, verify ownership, contributor and human authorship records, dependencies and dataset rights, confidentiality, commercial licensing, trademark and patent disclosure review. Keep confidential methods, datasets and invention details out of public artifacts. ELP owns the profile, schemas and gate evidence, not an external proprietary runtime.
