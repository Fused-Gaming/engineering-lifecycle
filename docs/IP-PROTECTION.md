# IP protection and license assurance — proposed

EPIC-07 (#42), ELP-028 through ELP-035 (#43–#50).

Public documentation contains requirements and approved contracts only. Confidential source, private source maps, sensitive build configuration, signing keys, marker recipes, entitlement mappings and case evidence require separate access-controlled storage. Existing public history remains exposed.

## Engineering protection stages

1. Inventory ownership, third-party rights and disclosure; approve the source boundary before foundation implementation.
2. Selectively obfuscate owned compiled JavaScript using an approved pinned tool (candidate: javascript-obfuscator). Preserve SDK exports, public object keys, declarations, canonical schemas/templates and notices. Do not ship protected raw source or private source maps.
3. Protect confidential assets with reviewed authenticated encryption and managed keys; sign release manifests and entitlement claims using reviewed standard primitives. Never ship private signing or decryption keys. No custom cryptography or claims of unbreakable executable code.
4. Preserve copyright notices and non-personal release fingerprints through builds and downstream bundling. Maintain restricted provenance and optional licensed artifact mappings. Matches are investigative leads, not proof of infringement.
5. Enforce owner-approved commercial entitlements at the authorized downstream boundary. ELP stays offline-capable and independent. No covert telemetry or destructive enforcement.
6. Review authorized public search matches, retain lawful evidence, verify rights and escalate suspected infringement to owner/legal review.
7. Verify the exact protected tarball using local and Docker tests, clean npm/pnpm installs, export and runtime equivalence, performance budgets, leak checks, integrity/signature checks, SBOM, rights approval and rollback. Block distribution on missing or stale evidence.

ELP-004 requires ELP-028 and ELP-029 acceptance; ELP-026 requires ELP-035 acceptance. Distribution at any version requires applicable IP, license and release approvals. Do not bypass AGENTS.md or LOCAL-VALIDATION.md. No publication, change of repository visibility or commercial rights grant is authorized by this contract.
