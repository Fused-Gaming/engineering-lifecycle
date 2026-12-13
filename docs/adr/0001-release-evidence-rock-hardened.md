---
title: "ADR 0001: Evaluate @h4shed/rock-hardened as a release-evidence dependency"
status: proposed
date: 2026-12-13
owner: "Repository publisher (Fused Gaming, LLC)"
roadmap: ["ELP-004", "ELP-023", "ELP-026"]
---

# ADR 0001: Evaluate @h4shed/rock-hardened as a release-evidence dependency

- **Status:** Proposed
- **Date:** 2026-12-13
- **Owner:** Repository publisher (Fused Gaming, LLC)
- **Roadmap items:** ELP-004 (release policy), ELP-023 (release hardening and supply-chain integrity), ELP-026 (stable release acceptance and rollout)

## Context

The ELP roadmap requires traceable release evidence before any publication, and `planning/backlog.json` defers SBOM, license scanning, provenance and tarball review to v1.0.0 (ELP-023). The repository already has `release-contract.config.json` and `CHANGELOG.md`, created by `swarq init-workspace`, which expect a changelog-driven release flow.

`@h4shed/rock-hardened` 1.1.0 (MIT; maintainers match `@h4shed/swarq`) provides a changelog contract, a deterministic release manifest, SHA-256 attestations, optional Ed25519 signatures, and an HTML release card. Its README states that human approval remains the publication gate.

Constraints from the repository:

- `docs/INTEGRATION.md`: ELP owns gate evaluation and evidence reports; ELP must not import Swarq.
- `docs/LOCAL-VALIDATION.md`: GitHub Actions are not an approved verification provider, and no workflows may be added.
- `docs/LICENSING.md` and ELP-001/ELP-025: dependency licenses must be reviewed, and distribution is not approved until the owner and legal review complete.
- `AGENTS.md`: never bypass approval or release gates; document assumptions.

## Decision

Adopt `@h4shed/rock-hardened` as a **candidate** for release evidence at ELP-023 and ELP-026. Do not make it a runtime dependency and do not replace ELP gate logic with it.

It may be used only to:

1. produce release manifests and attestations for a versioned release candidate, and
2. supply hashes and changelog structure as inputs that ELP gate reports reference.

Preconditions before installation:

- The license review under ELP-001 and ELP-025 accepts MIT for `@h4shed/rock-hardened` and records the decision.
- The package is installed with `--ignore-scripts` and pinned to an exact version, and its `postinstall` behavior is reviewed.
- Its GitHub Actions and Playwright templates are not used.

## Not applicable in this ADR

- **Runtime dependency:** not applicable. The package is a release-time tool only.
- **Swarq integration:** not applicable. `rock-hardened` does not depend on Swarq, and this decision does not change ELP-019.
- **SBOM and license scanning:** not covered by `rock-hardened`. ELP-023 requires separate tooling for these.

## Consequences

- No dependency is added by this ADR. Installation requires a separate change after the preconditions are met.
- The publication gate stays human: ELP-026 requires explicit publisher authorization before tagging or publishing.
- If the license review rejects MIT for this package, or the maintainers change, this ADR is superseded.

## Assumptions

- Publisher authority for ELP-026 is held by the repository owner, who is the author of this ADR's decision.
- The attestation format is stable across the 1.x line. This has not been verified beyond the 1.1.0 package README and source tree.

## Evidence

- `npm view @h4shed/rock-hardened`: version 1.1.0, MIT, `postinstall` only sets up an opt-in Claude plugin.
- Tarball inspected in a scratch directory, not installed: `scripts/postinstall.js` reviewed.
