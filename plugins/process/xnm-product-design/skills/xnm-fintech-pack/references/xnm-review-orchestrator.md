# Review Orchestrator: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Channels
Mobile app · web (public pages, application flows, online banking) · branch or ATM screens where in scope.

## Chains
- Fixing the flow: always run `xnm-abnormal-case-finder` with this pack before the audit; money flows fail in more ways than most.
- Finishing the UI: add `xnm-translation-check` for every market with its own amount format.

## Topics triggered by what the inventory finds
| Seen in the design | Add |
|---|---|
| A payment, transfer or order | `xnm-mobile-app-audit` groups PAY, FEE, DSP · `xnm-cognitive-walkthrough-goms` |
| Onboarding and identity checks | groups KYC, APP · `xnm-usability-test-plan` |
| Credit, BNPL, investing | groups LND, INV, DISC · `xnm-writing-review` for disclosures |
| Sign-in and security settings | group SEC |

## Merge order
Loss of money and fraud first, then regulatory disclosure, then task blockers.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
