# Cognitive Walkthrough & GOMS: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Friction is sometimes the goal. Count separately the steps that protect the user (confirmation, payee check, step-up) and the steps that only slow them; propose cutting the second kind.
- Question 3 of the walkthrough: check that the label of the final button states the action and the amount ("Send €250"), not "Confirm".
- Payee, amount, account and release: also predict errors by operation (`predicting-errors.md` of the skill). A check of the payee compares with the bank's record, not with what was typed.
- Add a memory check: does the user have to carry an account number, a code or an amount from one screen or app to another?
- Estimate time for the first payment to a new payee and for a repeat payment; they should differ clearly.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
