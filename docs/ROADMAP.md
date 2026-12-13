# Release roadmap

No dates assigned until capacity is agreed. Native milestones pending administrative synchronization.

## v0.1.0 — Foundation & governance

Parent: #2

- #8 — [ELP-001] License and first-party integration policy
- #9 — [ELP-002] Define lifecycle model and artifact taxonomy
- #10 — [ELP-003] Create versioned manifest and metadata schemas
- #11 — [ELP-004] Initialize package, CLI, CI and governance

## v0.2.0 — Templates & diagram toolchain

Parent: #3

- #12 — [ELP-005] Discovery, planning and architecture packs
- #13 — [ELP-006] UX, accessibility and design contracts
- #14 — [ELP-007] Data, storage, API and state contracts
- #15 — [ELP-008] Quality, release and operations packs
- #16 — [ELP-009] Diagram registry and renderer adapters

## v0.3.0 — Validation & traceability engine

Parent: #4

- #17 — [ELP-010] Artifact inventory and dependency graph
- #18 — [ELP-011] Contract validation and evidence integrity
- #19 — [ELP-012] Readiness gates and exception policy
- #20 — [ELP-013] Traceability and drift detection
- #21 — [ELP-014] Regression and security harness

## v0.4.0 — CLI, SDK & project orchestration

Parent: #5

- #22 — [ELP-015] Production CLI commands
- #23 — [ELP-016] Public SDK and versioned API
- #24 — [ELP-017] GitHub planning adapter
- #25 — [ELP-018] Project profiles and incremental adoption

## v0.5.0 — Swarq, MCP & agent interoperability

Parent: #6

- #26 — [ELP-019] Swarq integration adapter
- #27 — [ELP-020] MCP tool server and portable skills
- #28 — [ELP-021] Agent handoff and performance evidence
- #29 — [ELP-022] End-to-end demonstration projects
- #37 — [ELP-027] Agent readiness engineering profile, discovery and verification gates (proposed; IP/disclosure approval required before separate implementation)

## v1.0.0 — Production release & commercial readiness

Parent: #7

- #30 — [ELP-023] Release hardening and supply-chain integrity
- #31 — [ELP-024] Documentation and migration guide
- #32 — [ELP-025] Commercial licensing and distribution approval
- #33 — [ELP-026] Stable release acceptance and rollout

## Agent readiness and SEO/AEO inputs (ELP-027, #37)

Proposed; no dates assigned. #37 keeps its v0.5.0 target. Earlier milestones receive prerequisite inputs only, and no implementation starts before the IP/disclosure gate (#8, with owner approval) passes. The profile covers conventional SEO, answer and citation visibility (AEO), and agent-facing interfaces. It makes no ranking guarantees.

- v0.1.0: #8 adds the IP and disclosure review plus crawl, search and training-rights categories to the licensing policy. #9 adds the agent-readiness profile as an optional overlay with applicability and approved non-applicability rules.
- v0.2.0: #13 adds the semantic HTML, accessibility and reduced-motion contracts that crawlers and agents read. #14 adds OpenAPI, MCP and security contracts for machine-facing routes. #15 adds an SEO/AEO conformance checklist to the release and operations packs.
- v0.3.0: #19 adds fail-closed checks for the profile's required evidence. #21 adds regression fixtures for prompt injection in web content, unauthorized crawling and secret leakage.
- v0.4.0: #25 adds the agent-readiness profile to the minimal, standard, regulated and enterprise profiles, with incremental adoption.
- v0.5.0: #27 exposes read-only discovery and validation operations. #28 records citation and mention observations with model, provider, date and sample size. #37 implementation begins only after the v0.1.0 gate is approved.
- v1.0.0: #33 requires the applicable agent-readiness checks in the release gate. #32 requires owner disclosure approval before public specifications are published.

## Delegation of the draft pull requests

Lanes are execution slots defined in `planning/dispatch-agent-readiness.json`. They are not running agent sessions. Each lane stays on its draft branch. Nothing is merged, marked ready or published without owner review and recorded local validation.

| Wave | Lane | Draft PR | Branch | Scope | Blocked by |
|---|---|---|---|---|---|
| 1 | legal-governance (ELP-001 / #8) | #34 | `work/elp-001-licensing` | IP and disclosure gate; crawl, search and training-rights checklist; dependency and data license review for ELP-027 | Owner and legal approval (blocking for any public specification) |
| 1 | architecture-specification (ELP-002 / #9) | #35 | `work/elp-002-lifecycle-model` | Overlay the ELP-027 profile on the nine phases and twelve baseline artifacts; applicability and non-applicability rules | None |
| 2 | schema-engineering (ELP-003 / #10) | #36 | `work/elp-003-schemas` | Versioned agent-readiness contract schema, stable diagnostic codes, positive and negative fixtures | #35 review (stacked on its branch) |
| 2 | agent-readiness-profile (ELP-027 / #37) | #38 | `docs/elp-agent-readiness-profile` | Roadmap, planning manifest, delegation and discovery inventory template; no runtime or package work | #34 approval before any public specification |

Implementation of adapters, crawl or browser checks and retrieval evaluation is not dispatched. It requires ELP-001 approval, ELP-014, ELP-020 and ELP-021.
