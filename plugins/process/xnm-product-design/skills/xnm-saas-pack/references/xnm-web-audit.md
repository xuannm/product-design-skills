# Web Audit: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Business web applications: dashboards, tables and records, forms and workflows, settings and administration, billing, onboarding; plus the marketing and pricing site where it leads into self-serve sign-up.

## Inputs to ask for
- Roles and the permission model; tenancy; plans and what each unlocks.
- Data volumes (rows, users, workspaces) at the small and the large end.
- Sign-in options (SSO, SCIM provisioning), audit and compliance needs of target customers.
- Supported browsers, minimum viewport, keyboard-heavy users.

## Checks
| Code | Check | Level |
|---|---|---|
| SAAS-ONB-01 | First run leads to a first useful result with sample or imported data; empty states say what the area is for and how to start | M |
| SAAS-ONB-02 | Inviting teammates, choosing roles and connecting a data source are part of setup, skippable and resumable | M |
| SAAS-TEN-02 | Workspace, account and environment are always visible, and production, test and sandbox are unmistakable on every screen; switching never carries an unsaved action across | C |
| SAAS-ROLE-03 | Roles and permissions are understandable: what each role can do is shown before assigning; a blocked action says why, which right is missing and who can give it, without revealing what the person may not know exists | M |
| SAAS-ROLE-02 | The design covers every role's view of a screen, not only the admin's | M |
| SAAS-ADM-01 | User management: invite, deactivate, transfer ownership, bulk actions, last-owner protection. An invitation states the role granted and any effect on the bill before confirming; pending invitations can be seen, resent and withdrawn. Removing a user asks what happens to what they own (transfer, archive, delete), ends their sessions and tokens, and records who removed them | C |
| SAAS-ADM-02 | An audit log shows who did what, when and from where for security, administration and destructive actions; it can be filtered and exported, and is itself protected from editing | M |
| SAAS-ADM-03 | SSO, enforced MFA, session and domain settings explain their effect before saving and offer a recovery route for the last admin | C |
| SAAS-TBL-01 | Data tables: sort, filter, search, column choice, saved views, sticky header, keyboard navigation, clear selection count | M |
| SAAS-TBL-02 | Tables are specified for 0, 1, many and very many rows, with pagination or virtualisation and loading states | M |
| SAAS-BULK-01 | Bulk actions state how many items are affected, including across pages, and show partial failure item by item | C |
| SAAS-DEST-01 | Destructive actions name the object and the consequences, offer undo or a recovery period, and require typed confirmation only for the irreversible, because a dialog seen daily is no longer read | C |
| SAAS-FORM-01 | Long forms and settings: autosave or explicit save made obvious, unsaved-changes warning, validation that points to the field | M |
| SAAS-IMP-01 | Import: template, column mapping, validation preview, row-level error report, and a way to undo the import | M |
| SAAS-EXP-01 | Export in open formats for the customer's own data, including a full export for leaving the service | M |
| SAAS-EXP-02 | Leaving is a designed flow: what the export contains and what not (history, attachments, automations, rights), how long the data can still be fetched, when it is deleted, and a proof of deletion | M |
| SAAS-INT-01 | Integrations and API keys: scopes shown before granting; a key has a name, a scope and an expiry, shows when it was last used, is shown once, and can be rotated or revoked without breaking the others | C |
| SAAS-BILL-01 | Plan, seats, usage against limits and the next invoice are visible to the billing role; approaching a limit warns before blocking; at the limit the product says what stopped, what still works and the options, and never drops data silently | M |
| SAAS-BILL-02 | Upgrade, downgrade and cancel are self-serve where sign-up was, with what is lost (features, limits, data, history), when, how long data is kept and how to export it stated before confirming; no dark patterns at cancellation | C |
| SAAS-BILL-03 | A feature locked by plan is labelled as such, without interrupting the task with repeated upsell | m |
| SAAS-SRCH-01 | Global search and a command palette for frequent users; results show type and location | m |
| SAAS-STAT-01 | Long-running jobs run in the background with progress, completion notice and a place to find results | M |
| SAAS-NTF-01 | Notification settings per type and channel (in-app, email, chat) for each user, with sensible defaults set by the admin | m |
| SAAS-A11Y-14 | Complex widgets (grids, tree views, drag-and-drop boards, charts) have keyboard operation, focus management and non-visual alternatives | M |
| SAAS-DENS-01 | Density and information hierarchy suit all-day use: scannable, consistent, with compact and comfortable options if offered | m |
| SAAS-COL-01 | Where several people edit the same item: who else is here, when it was last saved, and what happens on a conflict are visible; nobody's work is overwritten without notice | M |
| SAAS-INC-01 | During an incident or degraded service the product says so in place, with what is affected and a link to the status page, instead of generic errors | M |
| SAAS-SUP-01 | Support staff of the vendor who look into or act in a customer's workspace: the customer can see it, it is limited in time and rights, and the history names that person, not the customer's user | C |
| SAAS-DEL-01 | An administrator of one unit manages only that unit, sees where their reach ends, and cannot give rights they do not have | C |
| SAAS-MFA-01 | Sign-in requests cannot be approved by reflex: the request shows app, place and time and asks for a number from the sign-in screen; "This was not me" stops the attempt and tells the security owner; a lost second factor has a route that is not weaker than the sign-in | C |
| SAAS-AI-01 | An assistant, agent or connector acts with the rights of the person who asked, never with more; it shows what it read and what it will change before a change that reaches others or cannot be undone; the audit log names person and agent; an administrator can limit and switch it off | C |
| SAAS-MON-01 | Functions that show the activity or performance of single employees say to those employees what is recorded, who sees it and for how long; group figures are the default | M |

## The same problem, two codes
`work-applications.md` in the references of `xnm-web-audit` has checks for the same ground. Where both describe one problem, report it once, cite both codes and keep the stricter level.

| Check of the skill | Here |
|---|---|
| `CRUD-04`, `CRUD-05` | `SAAS-DEST-01` |
| `PERM-01`, `PERM-03`, `PERM-04` | `SAAS-ROLE-02`, `SAAS-ROLE-03` |
| `PERM-06` | `SAAS-ADM-01`, `SAAS-ADM-03`: the last owner or administrator |
| `GRID-02`, `GRID-03`, `GRID-04`, `GRID-06` | `SAAS-TBL-01`, `SAAS-TBL-02` |
| `MASS-01`, `MASS-03` · `MASS-05` · `MASS-06` | `SAAS-BULK-01` · `SAAS-STAT-01` · `SAAS-IMP-01` |
| `DATA-01` · `DATA-07` · `DATA-08` | `SAAS-COL-01` · `SAAS-ADM-02` · `SAAS-TEN-02` |
| `EXCP-06` | `SAAS-INC-01` |

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
