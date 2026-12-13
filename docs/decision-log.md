---
title: "Decision log"
status: proposed
---

# Decision log

Records decisions and proposals that gate ELP work. An entry is **not approved** until the owner records approval here. Proposals are drafts, not legal conclusions.

## DL-001: Pre-development IP and disclosure gate (issue #37, depends on ELP-001 / #8)

- **Date recorded:** 2026-12-13
- **Recorded by:** Claude Code session, from a drafted report
- **Status:** proposed; owner confirmation required for all eight items
- **Blocks:** any milestone 5 implementation (#37, v0.5.0) and any publication
- **Source of drafts:** an Opus subagent review of the repo, read-only; no approvals were given or implied

| # | Gate item | Proposed answer | Evidence in repo | Status |
|---|---|---|---|---|
| 1 | Ownership and assignments | Fused Gaming, LLC named as copyright holder; contributor assignments not shown | `LICENSE.md:3,7`; `docs/LICENSING.md:8` | blocked: owner input needed |
| 2 | Human authorship records | Adopt a record of human and AI-drafted artifacts and reviewers (13 human-authored and 7 Claude-authored commits exist; no record yet) | `git log` | blocked: owner input needed |
| 3 | Contributor rights and terms | Accept no outside contributions until a CLA, DCO or assignment is approved | `docs/LICENSING.md:10`; `planning/backlog.json` ELP-001, ELP-025 | blocked: owner input needed |
| 4 | Dependency and data licenses | `@h4shed/swarq` 0.8.0 is PolyForm Noncommercial 1.0.0; `@h4shed/rock-hardened` 1.1.0 is MIT and not yet accepted; data sources not reviewed. Conflict: `package.json` declares `@h4shed/swarq` as a runtime dependency, which contradicts `README.md` and `docs/INTEGRATION.md` | swarq `package.json`, `LICENSE`, `THIRD_PARTY_LICENSES.md`; `docs/adr/0001-release-evidence-rock-hardened.md` | blocked: owner input needed |
| 5 | Trademark and patent disclosure | Not yet reviewed. List marks to protect and decide whether any invention needs evaluation before public disclosure | none in repo; ELP-027 body on the milestone 5 branch | blocked: owner input needed |
| 6 | Confidentiality boundaries | Keep confidential algorithms, datasets, business terms, invention details, private links, credentials and private fixtures out of this repo; public specs only after owner disclosure approval | ELP-027 body; `planning/backlog.json` visibility; `.gitignore` | proposed: owner confirm |
| 7 | Distribution and commercial model | Source-available under unmodified PolyForm Noncommercial 1.0.0; commercial rights only by separate permission; no npm publish before ELP-025 approval | `docs/LICENSING.md:8,10`; `LICENSE.md:5,9`; `package.json` (`"private": true`) | proposed: owner confirm; legal review required |
| 8 | Swarq redistribution boundary | ELP stays independent; Swarq is a downstream consumer only; distribution with Swarq needs separate written authorization; Swarq's license does not authorize ELP commercial use | `README.md:3`; `docs/INTEGRATION.md:8,12`; `docs/LICENSING.md:10` | blocked: owner input needed (includes the swarq dependency conflict) |

**Result:** no item is passed. The gate stays blocking until the owner, and legal review where required, confirms each item.

### Owner decisions (to be recorded by the owner)

- [ ] Item 1: assignments confirmed (who, how)
- [ ] Item 2: authorship and review record policy adopted
- [ ] Item 3: contributor mechanism chosen, or contributions closed
- [ ] Item 4: swarq licensing confirmed; rock-hardened accepted or rejected; data sources listed; swarq runtime dependency kept or removed
- [ ] Item 5: marks listed; patent decision made
- [ ] Item 6: confidential-material location and disclosure approver named
- [ ] Item 7: commercial grant model and legal review complete
- [ ] Item 8: Swarq distribution authorization decided; swarq runtime dependency resolved

Approved by: ______________________  Date: ____________
