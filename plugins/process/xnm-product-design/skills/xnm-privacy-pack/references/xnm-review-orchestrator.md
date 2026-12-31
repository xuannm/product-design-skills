# Review Orchestrator: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## When to add this pack
Whenever the design collects personal data, asks for a permission, shows a consent or cookie choice, shares data with people or companies, or personalises with data. It combines with an industry pack: apply both.

## Chains
- Fixing the flow: `xnm-abnormal-case-finder` with this pack (refusals, withdrawals and deletion are the cases usually missing).
- Finishing the UI: `xnm-ui-pixel-qa` on every consent and permission dialog; `xnm-translation-check` on consent text.

## Topics triggered by what the inventory finds
| Seen in the design | Add |
|---|---|
| Sign-up, profile, forms | groups MIN, NTC, FORM |
| Permission prompts | PRIV-03 · `xnm-writing-review` |
| Consent, cookies, tracking | groups CNS, COOK, TRK, GPC, DP |
| Sharing, social features, visibility | groups SHR, VIS |
| Settings, account deletion | groups RGT, SET, RET, PRIV-04 |
| Identity check | group ID |
| Children or teens, age signals | groups CHD, AGE |
| AI, recommendations, scoring | groups ADM, AI |

## Merge order
Exposure of personal data and choices that are not real choices come first.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
