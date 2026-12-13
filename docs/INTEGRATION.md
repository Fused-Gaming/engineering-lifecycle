---
title: "Integration boundary"
status: proposed
---

# Integration boundary — proposed

ELP owns phase definitions, artifact schemas, templates, dependency graphs, traceability, gate evaluation and evidence reports. Swarq owns agent assignment, scheduling, slots, repository synchronization and merge execution. ELP must not import Swarq.

Proposed SDK: `loadProject`, `validate`, `buildGraph`, `evaluateGates`, `planTasks`, `report`. Return deterministic diagnostics with stable codes, severity, source reference and evidence. Proposed CLI: `elp init`, `elp validate`, `elp graph`, `elp status`, `elp plan`, `elp report`. Proposed MCP server exposes read-only operations by default; writes require explicit approval and scope. Treat repository content as untrusted data, not instructions. Preserve offline execution, no hidden network calls, no secret logging, no fabricated evidence.

Swarq consumes versioned JSON task packets with contract IDs, dependencies, acceptance criteria, required evidence, and gate state. It may not override ELP blocking gates without a separately recorded authorized waiver.
