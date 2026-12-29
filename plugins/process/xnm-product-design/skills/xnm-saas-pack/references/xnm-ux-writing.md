# UX Writer: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the references of every `xnm-ux-writing` skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Channels
Web application, mobile companion, system emails, in-app and chat notifications, API error messages and documentation snippets where the writer owns them.

## Checks against real conditions
- Scope words carry weight: "this record", "these 12 selected", "all 4,300 matching", "everyone in the workspace". Never leave the reach of an action unstated.
- Delete is not archive; remove from a team is not deactivate; disconnect is not delete data.
- Saved is not published; scheduled is not sent; queued is not done.
- A limit is stated with the number and what happens at it.
- Do not promise security or compliance in interface copy beyond what the company has certified.

## Risk level 1 strings
Besides the general kinds: destructive and bulk confirmations, permission and role descriptions, security settings (SSO, MFA, API scopes), billing, renewal and cancellation text, data export and deletion text, anything quoted from a contract.

## Copy guide additions
- Use the customer's domain words and the product's own object names consistently; one name per object across interface, emails, API and documentation.
- Confirmation of a destructive action names the object, the count and the consequence, and the button repeats the verb: "Delete 12 projects".
- Permission messages say what is blocked, why, and who can grant it: "Only workspace admins can invite people. Ask Sam Lee."
- Empty states say what the area is for and give the first action.
- Error messages for imports and bulk actions report per item, with a way to fix and retry.
- Upsell copy states what the plan adds and never blocks the task in progress.
- Write for frequent use: short labels, no cleverness that wears thin on the hundredth read.

## Vocabulary
| Term | Plain wording |
|---|---|
| SSO | Signing in with your company account |
| Provisioning (SCIM) | Adding and removing users automatically from your company directory |
| Seat | One person's place on the plan |
| Workspace / tenant | Your organisation's own separate area |
| Scope (API) | What a key or app is allowed to do |
| Audit log | The record of who did what and when |

## Law and standards by market (starting points; legal and security to confirm)
- Contracts drive more than law here: the customer's security questionnaire, data processing agreement, service levels and accessibility requirements are design constraints. Ask for them.
- Privacy: GDPR and UK GDPR (the vendor is usually a processor; the product must let the customer meet access, erasure and export requests); CCPA/CPRA and other US state laws; DPDP Act (India); PIPL and data localisation rules (China); the Gulf states' data protection laws.
- EU: the Data Act (switching between data processing services and data portability; check the dates and the scope that apply); NIS2 and, for vendors to financial firms, DORA; the AI Act for AI features; ePrivacy for cookies in the product and the marketing site.
- Accessibility: Section 508 (US federal buyers), EN 301 549 (EU public procurement), the European Accessibility Act where the service is consumer-facing, ADA. Buyers ask for a conformance report (VPAT / ACR) against WCAG.
- Security and assurance frameworks buyers ask for: SOC 2, ISO/IEC 27001, ISO/IEC 27701, CSA STAR; sector add-ons such as HIPAA, PCI DSS, FedRAMP.
- Subscriptions sold online to consumers or small businesses: automatic-renewal and cancellation rules of the market (EU consumer law, UK subscription rules, US ROSCA and state laws).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
