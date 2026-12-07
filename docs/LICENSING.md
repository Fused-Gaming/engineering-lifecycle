# Licensing and distribution policy — proposed for approval

Status: draft, ELP-001 (#8). This policy does not alter the license or grant commercial permission.

## Baseline

The controlling license is PolyForm Noncommercial 1.0.0 at https://polyformproject.org/licenses/noncommercial/1.0.0. Retain its exact terms and Required Notice. ELP is source-available, not OSI open source. Do not add further restrictions under the PolyForm name. The official license permits qualifying noncommercial purposes and expressly permits use by specified organizations, including government and educational institutions, regardless of funding. A paid engagement is not automatically proof that a use is prohibited: examine the actual terms, parties and purpose.

| Scenario | Review disposition |
|---|---|
| Personal hobby, study or research without anticipated commercial application | Generally permitted by the baseline |
| Qualifying charitable, educational, public research, public safety/health, environmental or government organization | Express permitted-purpose provision; confirm actual user and use |
| Commercial software delivery, commercial internal tooling or hosted paid use not otherwise permitted | Obtain separate written commercial authorization |
| Fused Gaming first-party use of IP it owns | Owner rights, subject to third-party and contributor rights |
| Bundling ELP in Swarq for customers | Review redistribution and end-user commercial rights separately |
| Consulting for a permitted organization | Evaluate consultant's own use and permissions; do not assume client's exemption transfers |

## Separate commercial grants

Maintain a private register of grants: grant ID, licensor, verified licensee entity, authorized versions, use cases, redistribution/SaaS/OEM rights, covered affiliates, term, fees if any, approval and signed agreement reference. Never store agreements or customer identities in this public repository. No proposed tier or price is a binding grant. No commercial grant is issued by this document.

## Contributions

Before accepting outside contributions, verify provenance and contributor authority. Owner/legal reviewer must decide whether an appropriate contributor agreement or assignment is necessary to preserve dual-licensing rights. A DCO or inbound noncommercial license by itself should not be assumed to permit relicensing. Record approvals separately; do not fabricate consent or accept code of uncertain origin.

## Third-party code and assets

Record component, version, license, origin and obligations; evaluate runtime, templates, generated output and redistribution separately. Prefer compatible dependencies; require review of copyleft, noncommercial, source-available and unclear terms. Do not scrape or copy Markdown.org implementation merely because tools are publicly accessible. Maintain notices and SBOM before release.

## Release gate

- Owner confirms chain of title and first-party Swarq integration policy.
- Legal reviewer confirms license selection, full official text, notices and contributor policy.
- Distribution scenarios, template/output rights and dependency obligations reviewed.
- npm private flag remains true until separate publication authorization.
- Record review evidence and date in #8; commercial release remains blocked by #32.

References: official PolyForm terms above and https://github.com/polyformproject/polyform-licenses/tree/1.0.0.
