# Engineering Lifecycle Protocol (ELP)

Independent, Markdown-first engineering contracts, validation, project planning and lifecycle gates for full-stack applications. Swarq is a downstream consumer, not a runtime dependency.

**Status:** pre-release planning scaffold (0.1.0); no production runtime or published npm package yet.

- [Lifecycle specification](docs/LIFECYCLE.md)
- [Roadmap and live issues](docs/ROADMAP.md)
- [Integration boundary](docs/INTEGRATION.md)
- [Licensing policy](docs/LICENSING.md)
- [Planning manifest](planning/backlog.json)
- [Bootstrap issue #1](https://github.com/Fused-Gaming/engineering-lifecycle/issues/1) contains the original archive. This live scaffold is adapted to the already-created public repository and live issue IDs.

Run `python3 scripts/sync-planning.py` for local validation. With authenticated GitHub CLI and appropriate permissions, `python3 scripts/sync-planning.py --apply` synchronizes planned labels, milestones and native sub-issues; `--project` additionally creates/links the board. Review before applying. Do not run the original archive bootstrap on this public repository: its private-repository guard and issue matching differ.

Copyright 2026 Fused Gaming, LLC. See LICENSE.md.
