# Review Orchestrator: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Channels
Web application · mobile companion · email and chat notifications · admin console · public API documentation where design owns it.

## Chains
- Fixing the flow: run `xnm-use-case-writer` per role before the audit; most gaps are a role nobody drew.
- Finishing the UI: `xnm-design-system-lint` first; consistency across modules is the main quality risk.
- Before handover: `xnm-web-audit` groups ROLE, DEST and BULK are mandatory.

## Topics triggered by what the inventory finds
| Seen in the design | Add |
|---|---|
| Tables, filters, bulk actions | groups TBL, BULK · `xnm-ui-pixel-qa` |
| Settings, users, security | groups ROLE, ADM, INT |
| Records, approvals, exceptions, daily work | `xnm-web-audit` with its `work-applications.md` |
| Sign-up, trial, first run | group ONB · `xnm-cognitive-walkthrough-goms` · `xnm-ux-metrics-heart` |
| Pricing, plans, limits | group BILL · `xnm-writing-review` |
| Import, export, integrations | groups IMP, EXP, INT · `xnm-abnormal-case-finder` |

## Merge order
Data safety and access control, then enterprise blockers, then task blockers, then efficiency.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
