# Package consumption contract — proposed

Status: proposed; implementation and distribution remain subject to the existing approval gates.
Work packages: ELP-004 (#11), ELP-016 (#23), ELP-019 (#26), ELP-023 (#30), ELP-025 (#32).

## Dependency direction

ELP is a standalone Node.js 22+ TypeScript/ESM package. A downstream project manager such as Swarq consumes it through a versioned SDK, not a source checkout, duplicated lifecycle rules, CLI subprocess, MCP transport or circular dependency. A downstream manager may require ELP as its sole lifecycle authority; it owns execution, project persistence and GitHub operations. ELP owns lifecycle contracts, deterministic validation, dependency planning, readiness and evidence. No dependency on Swarq or network access during SDK import.

## Package interface

Retain the existing package identity `@h4shed/engineering-lifecycle` unless the owner approves a change. Keep `private: true` until explicit distribution approval. The foundation must produce a locally installable tarball using `npm pack` after a reproducible build. Subsequent authorized registry releases must support normal npm and pnpm installation with an exact compatible version and a committed consumer lockfile.

- ESM root export with compiled JavaScript and matching TypeScript declarations; no consumer-side TypeScript compilation or install-time build scripts.
- Explicit supported exports for SDK and versioned schemas/templates (paths or typed resource accessors); no deep imports into internal source. Include only approved compiled code, canonical resources, package metadata, license and notices.
- Expose version/schema compatibility information early. As ELP-016 matures, expose loadProject, validate, buildGraph, evaluateGates, planTasks and report via typed APIs; define deterministic diagnostics and evidence. Do not expose stub success as a valid gate.
- CLI and MCP are adapters over the SDK; installing or importing the SDK must not start either. No implicit writes or telemetry.
- Maintain compatibility matrix, semver policy, schema migration/rollback and explicit unsupported-version errors. During 0.x, pin exact versions. Preserve public exports and declarations through approved IP protection.

## Acceptance by existing work package

- ELP-004 (#11): approved package build/exports, declarations and resource loading; npm pack and install the exact tarball into a clean Node 22 consumer using npm and pnpm; import and typecheck without ELP repository access; no install-time build, private files, credentials, or publication. Verify package integrity and record commands, versions, exit codes and artifact digest.
- ELP-016 (#23): contract tests of real SDK functions against installed tarball, including invalid inputs, unsupported schema/version and deterministic gate failures; no hidden network or Swarq dependency.
- ELP-019 (#26): downstream application owns an adapter and consumes the versioned dependency through the SDK. Exercise initialization, project planning, agent dispatch eligibility, review and gate evidence, including missing/incompatible package and blocked states. Maintain a tested compatibility matrix. No duplicated authoritative lifecycle implementation or fail-open fallback for mandatory ELP workflows.
- ELP-023 (#30): inspect packed output, SBOM, dependency licenses, integrity/provenance; test post-obfuscation package API where approved. Obfuscation is not a license enforcement mechanism.
- ELP-025 (#32): document first-party use and approved downstream commercial usage, SaaS/bundling/redistribution and customer rights separately. Package availability or installation is not itself a commercial license grant. Do not embed credentials or entitlement secrets in distributed code; downstream services enforce applicable entitlement and authorized use. Owner/legal and release approval required before registry publication or customer distribution.

Local host and Docker evidence must follow LOCAL-VALIDATION.md. No GitHub Actions. No publish, release, new license grant or implementation beyond approved prerequisites is authorized by this specification.
