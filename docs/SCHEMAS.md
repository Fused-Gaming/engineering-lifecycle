# Record schemas — 0.1.0 (draft)

Refs ELP-003 (#10), stacked on ELP-002. The schema is JSON Schema Draft 2020-12, bundled with internal references only, so validation does not retrieve remote schemas. The root accepts a discriminated project, artifact (Markdown front matter after parsing), or evidence record. Use UTF-8 JSON or a safe YAML parser that rejects duplicate keys and executable tags; YAML parsing itself is not implemented here.

- `schemaVersion` identifies the record format, separate from project/artifact version. Unknown versions fail closed; do not silently upgrade.
- Project manifest references artifact paths and evidence paths, records profile, required gates and exceptions. A live service requires OPS in the profile; actual artifact coverage is a separate graph check.
- Artifact metadata encodes stable type-prefixed IDs, phase, revision SHA-256, ownership, applicability, state, relationships and checks. Approved records require approval metadata. Paths are relative lexical paths; a later loader must resolve symlinks, enforce workspace containment and handle encoding. Cross-project relationships must pin a project and version.
- Evidence records encode status, artifact revision, local verification provider, command/exit status for executed checks, log path and digest. Passing executable checks require exit zero; manual review is distinct from execution. GitHub Actions is not an accepted provider.
- An exception reference is not an approved waiver. Actual exception validity, scope, authority and expiry must be checked by the gate engine.

## Scope and known limitations

This is structural validation only. Project-wide ID uniqueness, path existence, revision hash equality, evidence authenticity, approval identity, duplicate check IDs, dependency cycles, required artifact coverage, chronological comparisons, exception lookup and gate readiness must be implemented in ELP-010 through ELP-014. A schema-valid record does not imply readiness. Profiles and types are draft; OPS is an additional type. Example records use synthetic hashes and are not real evidence.

## Migration policy

Breaking format changes require a new schema version and separate immutable schema directory. Preserve stable artifact IDs and original input; migrate into a separate output, produce a report and revalidate. Never promote a migrated record to approved or pass automatically. Nonbreaking additions require documented compatibility review and updated fixtures. No migration executor exists yet.

## Local verification

`python3 -m pip install -r requirements-validation.txt` (isolated environment), then `npm test`. Docker builds install the pinned validation dependencies; container execution remains network-disabled. The pinned requirements are version pins, not a hash-locked supply-chain manifest. Actual Docker verification is required before acceptance.
