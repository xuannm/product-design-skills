# Heuristic Evaluation: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Set A: check questions for SaaS / B2B
| # | Check question |
|---|---|
| N1 | Is it clear which workspace and environment the user is in, whether a change is saved, and whether a background job is still running? |
| N3 | Is there undo or a recovery period for deletion and bulk changes? Can a long workflow be left and resumed? |
| N4 | Do tables, filters and forms behave the same in every module? Do terms match the customer's domain language? |
| N5 | Are bulk and destructive actions scoped, previewed and confirmed in proportion to their reach? |
| N7 | Are there shortcuts, saved views, bulk actions and a command palette for people who use the product all day? |

## Set D: business-software heuristics
| # | Heuristic |
|---|---|
| D1 | Learnable for the newcomer, fast for the expert: neither is sacrificed |
| D2 | Scales with data: the design holds with ten rows and with a million |
| D3 | Every role is designed for: member, manager, admin, billing owner, external guest |
| D4 | Permission is explained: a blocked action says why and who can unblock it |
| D5 | Reach is visible: the user knows how many records, people or systems an action touches |
| D6 | The customer's data stays theirs: easy to import, export and leave |
| D7 | Accountable: who changed what, and when, can be found |

## Severity
A problem that can cause loss or exposure of a customer's data, lock out an organisation, or affect many records or users at once is at least level 3.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
