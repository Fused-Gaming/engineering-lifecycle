# ELP Project #12 date synchronization — operator preview

Refs #24 (ELP-017), Fused-Gaming/swarq#145, #154 and Fused-Gaming/swarq#262. This standalone Python tool is a repository-specific operational bridge, not the completed TypeScript SDK or hosted connector. It does not import SWARQ or change the canonical roadmap. The ELP-017 dependencies and mandatory gates remain in force.

## Prerequisites

- Approved GitHub CLI credentials with repository issue read and Project #12 access; write permissions are needed only for apply. Use a trusted operator environment and never put tokens in source, prompts or logs.
- An existing board with two distinct Date fields (default Start date and Target date) and an Iteration field (default Sprint) covering the task start dates. Configure the roadmap/view layout separately.
- Review all existing issue estimate blocks. As of 2026-12-16, all 43 open issues had blocks. Forecast dates do not authorize implementation or release.

## Local tests and dry run

```sh
python3 scripts/test-sync-project-dates.py
python3 scripts/sync-project-dates.py
```

Only after reviewing the plan and with approval, run during a quiet period:

```sh
python3 scripts/sync-project-dates.py --apply --approve-plan '<reviewed SHA-256>'
python3 scripts/sync-project-dates.py
```

The dry run prints a SHA-256 that binds the exact repository, project, issue and board snapshots, field names, and overwrite choice. This is an integrity check, not a cryptographic proof of operator identity. Use the same options during preview and apply; any mismatch requires a fresh review. GitHub CLI is pinned to github.com, prompts disabled, with a 60-second timeout per call. Field names are configurable using --start-field, --target-field and --iteration-field. Existing conflicting values stop the whole plan unless --overwrite is explicitly supplied. Do not use that flag without reviewing the affected fields. The tool adds missing ELP issues, fills the two dates and maps ELP task starts to the unique configured sprint. Epics and bootstrap receive dates but not a single sprint. Other fields, issue descriptions, statuses, assignees and milestones are not written. Existing GitHub automation may independently react to item additions.

A second issue and board read immediately precedes writes; a post-apply read verifies all intended values. GitHub does not provide compare-and-set here, so this is not atomic or concurrency-proof. A mid-run error may leave partial changes; rerun dry run and reconcile before retrying. Missing fields, uncovered iterations, duplicate items, archived items, conflicts and unsupported pagination are blockers. The script deliberately does not create fields or change view configuration.

## Verification and integration status

Local Python 3.13.5 compilation and 20 mock tests passed on isolated copies of the two source files (exit 0). The five additional tests cover required approval, mismatched digest, changed issues, approval binding to overwrite/board, and fixed host/timeout. Tested Git blob hashes: source 5b8d46f63cee370c953273c24da36ac631dc89a7; tests ce54a68f1f96cf81db8f1df23b5d25e388d578d9. Full repository validation, Docker, live GitHub API compatibility, actual field configuration and mutation are not established. No production write, deployment, or package publication is authorized by this draft. Keep the credential provider interface independent of SWARQ; consume a separately authorized provider when the SDK is ready.
