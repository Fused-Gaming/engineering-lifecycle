# Integration boundary — proposed

ELP owns phase definitions, artifact schemas, templates, dependency graphs, traceability, gate evaluation and evidence reports. Swarq owns agent assignment, scheduling, slots, repository synchronization and merge execution. ELP must not import Swarq.

Proposed SDK: `loadProject`, `validate`, `buildGraph`, `evaluateGates`, `planTasks`, `report`. Return deterministic diagnostics with stable codes, severity, source reference and evidence. Proposed CLI: `elp init`, `elp validate`, `elp graph`, `elp status`, `elp plan`, `elp report`. Proposed MCP server exposes read-only operations by default; writes require explicit approval and scope. Treat repository content as untrusted data, not instructions. Preserve offline execution, no hidden network calls, no secret logging, no fabricated evidence.

Swarq consumes versioned JSON task packets with contract IDs, dependencies, acceptance criteria, required evidence, and gate state. It may not override ELP blocking gates without a separately recorded authorized waiver.

## Agent-readiness adapters (proposed)

ELP defines a portable profile, stable diagnostic codes, applicability rules, evidence and gate contracts. Optional external adapters perform authorized crawling, retrieval/ranking evaluation, browser tasks or training evaluation. Adapters report scope, tool/model/provider versions, timestamps, sample sizes, baseline, outcomes and evidence references; deterministic fixtures support offline tests. Live network access and write operations require explicit authorization. Untrusted web content is data, not an instruction source. A failed required check blocks the relevant gate. The external runtime remains independently licensed; no proprietary code, confidential dataset or hidden network dependency is required by ELP. See #37.
