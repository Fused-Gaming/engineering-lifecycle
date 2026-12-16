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
python3 scripts/sync-project-dates.py --apply
python3 scripts/sync-project-dates.py
```

Field names are configurable using --start-field, --target-field and --iteration-field. Existing conflicting values stop the whole plan unless --overwrite is explicitly supplied. Do not use that flag without reviewing the affected fields. The tool adds missing ELP issues, fills the two dates and maps ELP task starts to the unique configured sprint. Epics and bootstrap receive dates but not a single sprint. Other fields, issue descriptions, statuses, assignees and milestones are not written. Existing GitHub automation may independently react to item additions.

A second board read immediately precedes writes; a post-apply read verifies all intended values. GitHub does not provide compare-and-set here, so this is not atomic or concurrency-proof. A mid-run error may leave partial changes; rerun dry run and reconcile before retrying. Missing fields, uncovered iterations, duplicate items, archived items, conflicts and unsupported pagination are blockers. The script deliberately does not create fields or change view configuration.

## Verification and integration status

Local Python compilation and 15 mock tests were executed on isolated copies of the two source files. Full repository validation, Docker, live GitHub API compatibility, actual field configuration and mutation are not established. No production write, deployment, or package publication is authorized by this draft. Keep the credential provider interface independent of SWARQ; consume a separately authorized provider when the SDK is ready.
