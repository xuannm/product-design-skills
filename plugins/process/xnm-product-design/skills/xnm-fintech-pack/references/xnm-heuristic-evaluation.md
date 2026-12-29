# Heuristic Evaluation: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Set A: check questions for fintech
| # | Check question |
|---|---|
| N1 | Is the real state of the money visible: pending, completed, failed, reversed? Is the balance fresh? |
| N2 | Are IBAN, APR, settlement, margin and other terms explained in plain words where they are used? |
| N3 | Can a payment be cancelled before it leaves? Is it clear when it no longer can? |
| N5 | Are payee, amount and currency confirmed before sending? Are duplicate payments and wrong-account payments prevented? |
| N9 | Does a declined payment say why and what to do, without exposing fraud rules? |

## Set D: money-specific heuristics
| # | Heuristic |
|---|---|
| D1 | No surprise cost: every fee and rate is known before commitment |
| D2 | Irreversibility is announced: the user knows which step cannot be undone |
| D3 | Proof is always available: a receipt and a reference exist for every movement of money |
| D4 | Security is felt but not obstructive: protection is visible at moments of risk and quiet otherwise |
| D5 | The user is never left unsure whether money has moved |
| D6 | Help from a human is reachable when money is missing or an account is locked |

## Severity
Any problem that can cause loss of money, unintended debt or account lock-out is at least level 3.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
