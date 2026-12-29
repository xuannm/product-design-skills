# Accessibility review: fintech pack

Additions for financial products: banking, payments, wallets, cards, lending, investing, insurance. Apply them on top of the skill; where the two differ, the stricter one applies. Every code here carries this pack's tag (`FIN-`) and is the pack's own check: it adds to the skill's checks and never replaces one. Legal points are risks to confirm, never findings of violation.

## Added checks
| Code | Check | Level |
|---|---|---|
| FIN-AX-01 | Statements, transaction tables and charts have an accessible structure or an equivalent table. | M |
| FIN-AX-02 | Authentication offers a route that needs neither a memory test nor transcribing a code under a time limit. | M |
| FIN-AX-03 | Session timeouts warn and can be extended without losing a transaction in progress. | M |
| FIN-AX-04 | Amounts, signs and currency are read correctly by a screen reader; colour is never the only sign of money in or out. | M |

Levels are a starting point: raise to C where the problem blocks a task for some users.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
