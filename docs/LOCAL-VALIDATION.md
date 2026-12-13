---
title: "Local validation policy"
status: current
---

# Local validation policy

GitHub Actions is not an approved execution or verification provider for ELP. Do not add workflows, rerun Actions jobs or rely on their status as release evidence. Use isolated local checkouts, host checks for fast feedback, and Docker for reproducible verification. The repository owner must separately disable repository Actions and any organization-managed/default CodeQL setup in GitHub settings; removing a workflow file does not disable those features.

## Current foundation checks

```sh
npm test
# Original planning check only
npm run test:planning
# Container verification (Python 3.12, equivalent to previous planning workflow)
npm run test:docker
```

The Docker build fetches its base image; the test container runs without network, as an unprivileged user, read-only, with capabilities dropped. Base image tag is not yet pinned by digest; record the resolved image ID/digest in evidence. The current scaffold has no TypeScript build or executable SDK. When those exist, extend the harness with pinned Node/Python toolchain, lockfile install, typecheck, lint, unit/integration/contract tests, security and dependency scans as applicable. CodeQL is not replaced by planning tests; an approved local security scanner must be selected and validated before the relevant security gate.

## Evidence contract

For every review, record commit SHA, clean/dirty status, commands, host/tool versions, image ID/digest (if Docker), exit codes, test counts, and actual logs or hashes. Identify host-only validation separately from Docker; unavailable checks are blocked, not passed. Never claim CI ran when it did not. Do not merge while mandatory checks are failing or missing, and never publish without explicit approval. Keep evidence free of credentials and private data.

## Agent workflow

Each work package gets an isolated branch/worktree. Run host checks while implementing; run Docker against the final reviewed revision; attach evidence to its PR. Repeat after base changes and before merge. Swarq may consume the evidence but must not mark a gate passed without current verified results.
