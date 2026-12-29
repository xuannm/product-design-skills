# Use Case Writer: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Template fields
```
Primary actor: Member | Manager | Workspace admin | Billing owner | IT / security admin | External guest | API client | System
Secondary actors: identity provider, integrated apps, billing provider, email and chat
States allowed: role and permissions · plan and limits · workspace state (trial, active, past due, suspended) · feature flag   ← state how behaviour differs
Scope of effect: one record | selection | whole workspace | organisation
```

## Writing rules
- Write the same UC from each role that can meet it; "permission denied" is a flow, not an afterthought.
- Exception flows cover: limit reached, plan does not include it, seat not available, SSO session expired, partial failure of a bulk action, concurrent edit, integration disconnected.

## Review
| Code | Addition | Level |
|---|---|---|
| UC-01 | Role, plan or workspace state missing from the allowed states | M |
| SAAS-UC-06 | A UC written only for the admin when members also meet the screen | M |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
