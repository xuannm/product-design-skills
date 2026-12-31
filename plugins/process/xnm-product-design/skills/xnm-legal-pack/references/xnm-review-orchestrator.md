# Review Orchestrator: legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## When to add this pack
Whenever the design binds the user to terms, charges money, runs a subscription, shows advertising, includes AI features, hosts user content, targets several countries, or must meet an accessibility law. Use it with the privacy pack for personal data and with the industry pack for sector law: apply all, the stricter rule wins.

## Chains
- Fixing the flow: `xnm-abnormal-case-finder` and `xnm-use-case-writer` with this pack for sign-up, purchase and cancellation.
- Finishing the UI: `xnm-ui-pixel-qa` on every committing dialog; `xnm-translation-check` on legal texts; `xnm-writing-review` on disclosures.

## Topics triggered by what the inventory finds
| Seen in the design | Add |
|---|---|
| Sign-up, terms, consent to terms | group TRM |
| Prices, checkout, trials, subscriptions | groups PRC, SUB, WDR, ORD, DP |
| Ads, sponsored content, reviews, claims | groups ADV, REV, CMP, CLM |
| Chatbot, companion, generated content | group AIT · `xnm-ai-experience-review` with this pack |
| Posts, comments, uploads, marketplaces | group UGC |
| Young users | group AGE |
| Any consumer product in the EU or US | groups A11Y-L · the accessibility checks of the audit skill |

## Merge order
Unassented obligations and charges, then mandatory information, then asymmetry of exit, then labels.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
