# Design Benchmark Research: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Targets
The category leader, the strongest product-led challenger, and the suite incumbent the buyer already owns; plus one tool outside the category that power users love for the same interaction (tables, search, command palette, onboarding).

## What published research supports
Use these as reasons to look, not as rules, and say how far they reach.

| Finding | Reach | Source |
|---|---|---|
| When a refusal of access said what was missing, administrators found the cause in 64% less time, and insecure repairs (opening more than needed) fell from 27 to 1. SAAS-ROLE-03 | 32 system administrators, real cases, USENIX Security 2023 | https://www.usenix.org/conference/usenixsecurity23/presentation/shen-bingyu-logging |
| Warnings that always look the same wear off: after three weeks the risky request was refused in 55% instead of 87% of cases; with a changing look in 76%. SAAS-DEST-01 | 102 students, permission warnings on phones | https://misq.umn.edu/pub/skin/frontend/default/misq/pdf/V42I2/14124_RA_VanceJenkins.pdf |
| Making people act on the important words before going on (for example type them) let 44 to 74% notice a changed text, against 20% or less. It costs time: keep it for what cannot be undone. SAAS-DEST-01 | Online experiments, SOUPS 2013 | https://microsoft.com/en-us/research/wp-content/uploads/2016/02/a6_Bravo-Lillo.pdf |
| Attackers send approval requests until somebody taps "Yes"; entering a number from the sign-in screen is the advised answer. SAAS-MFA-01 | Advice of the US cybersecurity agency, not a study | https://www.cisa.gov/sites/default/files/publications/fact-sheet-implement-number-matching-in-mfa-applications-508c.pdf |
| For about a month in 2025 a new AI connector could show one customer's data to users of another. SAAS-AI-01 | One reported incident of a work-management product | https://upguard.com/blog/asana-discloses-data-exposure-bug-in-mcp-server |

## Sources
Public product documentation and help centres (the richest source for B2B), changelogs and release notes, pricing pages, public demos and interactive tours, recorded webinars, templates galleries, community forums, review sites for recurring complaints, trust and security pages, published accessibility conformance reports. Free trials may be used where the terms allow; do not misrepresent identity to obtain a demo.

## Extra profiling criteria
Time to first value in a trial; onboarding and sample data; information architecture and navigation model; tables, filters and saved views; bulk actions; roles and permissions; admin and audit; integrations and API; import and export; pricing model and what gates each plan; in-product upsell; notifications; AI features; accessibility and keyboard support; mobile companion.

## Technical constraints
Multi-tenancy and data isolation; permission model depth; real-time collaboration; performance with large data sets; SSO and provisioning; regional data hosting; API and webhook limits; browser support; white-labelling.

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
