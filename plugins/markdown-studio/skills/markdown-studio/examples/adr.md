# ADR-EXAMPLE-001 — Store documentation as Markdown

Status: proposed (fictional example)

## Context

A small engineering team wants reviewable documentation alongside code.

## Decision

Keep Markdown as the canonical narrative and link machine-readable API contracts. Use Mermaid for diagrams where the target renderer supports it.

## Alternatives

A hosted-only wiki offers convenient editing but creates a separate review workflow. Generated HTML is portable for reading but less convenient as the canonical editing format.

## Consequences

Versioned source can be reviewed with code. Rendered diagrams still require target-specific verification. No actual adoption or test result is asserted.

## Evidence and gate

- Requirements: illustrative only.
- Verification: not run.
- Approval: pending.
