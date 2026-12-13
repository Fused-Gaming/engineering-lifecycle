# Repository index and delivery readiness — 2026-12-13

Status: draft audit; not an approved dispatch, release, or change to canonical contracts.

Baseline main commit: `6a6857d7e1c77aa341b66e7b0e6d3c92c8c81fba`. Public repository; no GitHub releases at capture. Package @h4shed/engineering-lifecycle 0.1.0 is private (npm publication disabled), Node >=22, no SDK or executable CLI on main. Project #12 is the designated board; native board membership, fields and milestones were not verified by the available connector.

## Main file index

| Area | Files |
|---|---|
| Root | AGENTS.md, README.md, LICENSE.md, package.json, Dockerfile.validation, .dockerignore, .gitignore |
| GitHub templates | .github/ISSUE_TEMPLATE/work-package.md, .github/pull_request_template.md |
| Contracts | docs/LIFECYCLE.md, docs/INTEGRATION.md, docs/LICENSING.md |
| Delivery and evidence | docs/ROADMAP.md, docs/LOCAL-VALIDATION.md |
| Planning | planning/backlog.json |
| Tools | scripts/sync-planning.py, scripts/validate-local.py |

17 tracked files at baseline. No runtime source, schemas, lockfile, plugin or Actions workflow on main. Main planning manifest validates exactly 32 numbered entries, 6 milestones and 21 labels, while live issue search returned 43 open issues (35 tasks, 7 epics, bootstrap #1). Excluding bootstrap, 10 live planning entries are absent from main: #37 and #42–50. PR #51 proposes the 42-entry manifest. The [delivery snapshot](../planning/delivery-index.json) captures all 43, forecast dates, normalized dependency IDs and 19 topological work-package waves. It is informational, not a new source of truth. No unknown dependencies or cycles detected in this snapshot; no task-to-task estimated date overlap detected for direct prerequisites. Dates are forecast issue-body values, not verified native board fields. Epic-level dates are aggregate windows, not dispatch permission.

## Review and integration queue

| Rank | PR | Deliverable and next action |
|---|---|---|
| 1 | #34 / #8 | License and first-party authorization. Owner/legal review full license text, rights, distribution and source disclosure. No commercial grant implied. |
| 2 | #35 / #9 | Normative lifecycle model and taxonomy; review in parallel with licensing, subject to disclosure limits. |
| 3 | #51 / #42–50 | IP roadmap and planning reconciliation. Confirm source boundary and gates, reconcile #37; inspect overlapping manifest changes. |
| 4 | #36 / #10 | Stacked on #35. Review schemas and fixtures after taxonomy approval; test final rebased commit. |
| 5 | #40 / #23, #26 | Package consumption contract, npm/pnpm and typed exports. Review design early; implementation awaits prerequisites. |
| 6 | #39 into #38 / #37 | Stacked planning corrections; reconcile against #51 so 33-entry hardcoding cannot regress 42-entry backlog. |
| 7 | #38 / #37 | Optional agent-readiness profile; resolve overlaps with #35 and #51; implementation remains gated. |
| 8 | #52 / #27 | Skills-only Markdown Studio preview; draft until license/disclosure, schema/validation and runtime dependencies pass. No marketplace submission. |
| Hold | #41 | PR description presents a dependency-only change, but changed-files listing contains 19 paths, including .swarq/board.json, hooks, contracts, frontmatter schemas, release configuration and package files. Review actual diff, split unrelated changes, and verify intended package identity/license. ELP must not import Swarq; downstream Swarq consumes ELP. Do not merge as-is. |

Ranks refer to review order, not authority to merge. Coordinate docs/LIFECYCLE.md (#35/#38/#41), docs/LICENSING.md (#34/#41), docs/INTEGRATION.md (#38/#41), docs/ROADMAP.md and planning/backlog.json (#38/#39/#51; roadmap also #41), scripts/sync-planning.py (#39/#51), package.json and Docker validation (#36/#41). No automatic merges.

## Foundation execution packets

| Work | Output | Gate / evidence |
|---|---|---|
| ELP-001 #8 (Dec 14–18) | Approved licensing and first-party / downstream distribution decision | Owner/legal approval and complete license, contributor rights and disclosure decision; do not grant new rights automatically |
| ELP-002 #9 (Dec 14–18) | Reviewed lifecycle taxonomy, artifact and gate semantics | Normative acceptance, cross-check schema inputs; no sensitive material |
| ELP-003 #10 (Dec 21–23) | Versioned schemas, fixtures, migration policy | #9 accepted, local and Docker evidence against reviewed SHA |
| ELP-028 #43 (Dec 21–23) | Access-controlled IP inventory and source/public boundary | #8 accepted; owner-approved classification; public PR contains only non-sensitive requirements |
| ELP-029 #44 (Jan 4–8) | Protected build/export policy and testable public ABI | #43 accepted; separate private implementation, no keys/marker recipes in public repo |
| ELP-004 #11 (Jan 11–15) | Standalone package scaffold and local/Docker governance | #8/#10/#43/#44 accepted; private flag preserved; no Actions workflows |

Planning review may proceed before implementation gates. Dependency ordering does not replace evidence or approval.

## Remaining release sequence (forecasts)

- v0.2.0: #12–16, Jan 18–Feb 12; templates and diagrams.
- v0.3.0: #17–21, Feb 15–Mar 19; graph, validation, readiness, traceability and security.
- IP work #45–46 Jan 18–Feb 26; selective obfuscation and signatures after foundation/design gates; #47 Mar 22–Apr 9 provenance.
- v0.4.0: #22–25 Mar 22–Apr 23; standalone CLI, SDK, GitHub adapter and profiles. Adapter must support organization and personal projects, scoped access, idempotent creation/update, conflict reporting, field mapping and reconciliation; these are proposed review considerations, not accepted requirements.
- v0.5.0: #26–29, #37, #48–49 May 3–Jun 25; downstream SWARQ/MCP, evidence, entitlement boundaries and infringement response.
- v1.0.0: #30–33, #50 Jun 28–Jul 30; exact protected tarball, independent consumer install, integrity/provenance, licensing, rollback and explicit owner authorization.

## Reconciliation and verification

1. Review PRs #34/#35 and #51; reconcile stacked changes and retain original issue IDs. No duplicate issues or implementation.
2. Verify native Project #12 membership, status, priority, estimated start/target and iteration fields with approved project access. Preview changes before applying; preserve user edits and avoid creating a duplicate project. Main synchronizer has no schedule-field write logic. No board changes made by this audit.
3. For each accepted branch run host checks and local Docker against the final reviewed SHA, record clean/dirty status, tool versions, image ID, exit codes, counts and evidence hashes. Never use Actions or substitute document review for runtime proof.
4. Keep ELP standalone and publication disabled. Public repository content is already disclosed; obfuscation is deterrence, not confidentiality or proof of infringement. Restrict proprietary implementations, private signing keys, fingerprint recipes and entitlement/customer records to approved access-controlled systems.

## Evidence and limitations

GitHub repository metadata, recursive main tree, live open issue search, open pull request metadata and changed-filename lists, release list and core main files were inspected. All 43 issue IDs/numbers unique; 35 work packages; dependencies normalized for #37; graph checked independently in JavaScript for cycles and unknown IDs. The review queue is proposed, not owner-approved. PR contents were not exhaustively reviewed or executed; no host/Docker test or package install was performed for this audit. Native Project #12 and milestone endpoint access were not available; no project fields, issue state, release, repository visibility or license were modified.
