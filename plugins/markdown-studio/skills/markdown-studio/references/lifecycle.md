# Engineering lifecycle template catalog

Use existing ELP phase names and source-of-truth contracts. This is an authoring profile, not the future versioned ELP schema.

| Phase | Draft artifacts | Gate to assess (not assert) |
| --- | --- | --- |
| Discovery | Vision, scope, requirements, success metrics | Testable scope |
| Planning | Roadmap, dependencies, risks | Prioritized work |
| Architecture | C4, topology, ADRs, environments | Approved boundaries and costs |
| Experience | Journey, navigation, design contract, accessibility | Approved UX and states |
| Engineering | ERD, API, storage, states, security | Compatible contracts and failure paths |
| Implementation | Task packets, board, review records | Contract-aware integration |
| Verification | Traceability, executable tests, evidence | Blocking tests pass |
| Release | Deployment, migration, rollback, smoke tests | Approval and readiness |
| Operations | SLOs, incident playbook, restore, maintenance | Verified monitoring and ownership |

## Baseline artifact skeletons

Each document starts with title, status, owner (unknown if not supplied), relevant requirement/issue IDs, assumptions and linked evidence. End with open decisions, dependencies and gate status.

1. Requirements: problem, scope/non-goals, numbered requirements, acceptance checks.
2. Roadmap: milestones, dependencies, risks, owners, priority; no guessed dates.
3. C4: context, containers, boundaries, trust and external actors.
4. Topology: environments, network, dependencies, recovery and costs.
5. Journey: persona, goal, steps, pain points, alternative/error paths.
6. Design contract: tokens, component states, breakpoints, accessibility, reduced motion, evidence.
7. ER model: entities, keys, cardinalities, retention, migrations; link schema.
8. State transitions: state/event/guard/next state, invalid transition and recovery.
9. API/service sequence: request/response, authorization, retries, errors, idempotency; link OpenAPI.
10. Task board: issue ID, deliverable, dependencies, branch, acceptance, actual status.
11. Verification: requirement-to-test mapping, command, observed result, evidence link, blocker.
12. Deployment/rollback: prerequisites, migrations, smoke checks, rollback trigger, restore, approval.

Record not-applicable with rationale and required approval. Missing evidence means not verified. Never create fictitious issue links. Changes to an artifact require impact analysis and downstream revalidation.
