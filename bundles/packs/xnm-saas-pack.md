# xnm-saas-pack

> SaaS / B2B industry pack: what business software (tenancy, roles, administration, billing, integrations) adds to each general skill. Loaded on top of a general skill when the request says --saas or --b2b. Not a skill to run alone.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# SaaS / B2B pack

The general skills of this library are written for any industry. This pack holds what SaaS / B2B adds to them: business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). It is not a skill to run on its own. Scope is global: where law differs by market, the files name the regulators and laws of the US, EU, UK, China, India, Vietnam and the Gulf as starting points.

## How to use it
1. Run the general skill the task calls for.
2. Open the file in this pack named after that skill (table below); if there is none, open `references/domain-brief.md` and apply it on top of the skill: extra inputs to ask for, extra checks and codes, vocabulary, law. Where the skill and the pack differ, the stricter one applies. Codes: a bare skill code in a pack file (`ACT-01`) is that same check in this field's wording, and replaces the skill's wording and level. A code with this pack's tag (`SAAS-PAY-01`) is the pack's own check and adds to the skill. Report each problem once. When two packs, or a pack and the skill, describe the same problem under different codes, report it once, cite every code, and keep the strictest level.
3. Markets and law: `references/law-and-standards.md`. Published research behind the checks: `references/xnm-design-benchmark-research.md`. Open them only when the task touches them.
4. In the report, state that the SaaS / B2B pack was applied.

Legal points are risks for legal and compliance to confirm. Look up every law, date and threshold in the current source for the target market before it goes into a report.

## Files
| General skill | Pack file |
| --- | --- |
| `xnm-cognitive-walkthrough-goms` | `references/xnm-cognitive-walkthrough-goms.md` |
| `xnm-design-benchmark-research` | `references/xnm-design-benchmark-research.md` |
| `xnm-persona-jtbd` | `references/xnm-persona-jtbd.md` |
| `xnm-usability-test-plan` | `references/xnm-usability-test-plan.md` |
| `xnm-ux-metrics-heart` | `references/xnm-ux-metrics-heart.md` |
| `xnm-design-build-parity` | `references/xnm-design-build-parity.md` |
| `xnm-design-critique-session` | `references/xnm-design-critique-session.md` |
| `xnm-design-system-lint` | `references/xnm-design-system-lint.md` |
| `xnm-heuristic-evaluation` | `references/xnm-heuristic-evaluation.md` |
| `xnm-mobile-app-audit` | `references/xnm-mobile-app-audit.md` |
| `xnm-review-orchestrator` | `references/xnm-review-orchestrator.md` |
| `xnm-review-publisher` | `references/xnm-review-publisher.md` |
| `xnm-rtl-ltr-bidi-review` | `references/xnm-rtl-ltr-bidi-review.md` |
| `xnm-translation-check` of the plugin `xnm-globalization` | `references/xnm-translation-check.md` |
| `xnm-ui-pixel-qa` | `references/xnm-ui-pixel-qa.md` |
| `xnm-web-audit` | `references/xnm-web-audit.md` |
| `xnm-abnormal-case-finder` | `references/xnm-abnormal-case-finder.md` |
| `xnm-spec-traceability` | `references/xnm-spec-traceability.md` |
| `xnm-spec-writer` | `references/xnm-spec-writer.md` |
| `xnm-use-case-writer` | `references/xnm-use-case-writer.md` |
| `xnm-accessibility-review` | `references/xnm-accessibility-review.md` |
| `xnm-persuasive-design-review` | `references/xnm-persuasive-design-review.md` |
| any other general skill | `references/domain-brief.md` |
| `xnm-ux-writing`, `xnm-writing-review`, `xnm-figma-english-editor` | `references/xnm-ux-writing.md` |

---

## File: `references/domain-brief.md`

# Domain brief: SaaS / B2B pack

This file is the pack's fallback. A general skill that has no file of its own in this pack (for example an interview guide, a roadmap, an ideation session, an information architecture) reads this brief and applies it. Scope: business software: SaaS, B2B tools, admin consoles, intranets and internal tools.

## People and roles
Buyer who is not the user, administrator, daily expert user, occasional user, new joiner, approver, external guest, IT and security reviewer, the vendor's support and success staff.

## Contexts and moments that matter
Long sessions on large screens with keyboard; dense data; work spread over roles and approvals; use is mandated, not chosen; integrations with other systems; change is costly for trained users.

## Sensitive data
Customer business data, employee data, audit logs; tenant separation; data residency demanded by contract.

## Doing research in this field
Recruit by role and by level of experience, not by company; access goes through the customer organisation, so agree what may be recorded. Observe real work with real data where permitted, since made-up tasks miss the workflow. Usage analytics by role are a strong source.

## Law and regulation (risks to confirm, never findings)
Security and privacy terms of the contract, accessibility in procurement, switching and export, AI at work, monitoring of employees, retention. The rows by market, with dates and sources: `references/law-and-standards.md`.

## Vocabulary
Workspace or tenant, role and permission, seat, single sign-on, audit log, bulk action, integration, plan and entitlement.

## Applying it by type of work
- Research: map who buys, who administers and who uses; their goals conflict.
- Strategy and roadmap: weigh expert efficiency against learnability; announce change early to trained users.
- Design and IA: structure by object and task; tables, filters, search and bulk actions are the core; every screen is designed per role and for the permission-denied case.
- Experiments: samples are small and clustered by customer account; analyse by account, and prefer staged rollout with qualitative follow-up.

## What a specialist must still check
Security and permission model, accessibility conformance report for procurement, data migration and integration behaviour.

## In the report
Say that the SaaS / B2B pack was applied through its domain brief and that the pack has no checks specific to the skill that was run.

---

## File: `references/law-and-standards.md`

# Law and standards for business software

Starting points for searching. Every row is a risk for legal and the security owner to confirm, never a finding of violation. Read only the rows for the target market. State of 30 December 2026.

**Contracts drive more than law here.** The customer's security questionnaire, data processing agreement, service levels and accessibility requirements are design constraints. Ask for them first.

"Official" means a page of the regulator or lawmaker was read. "Secondary" means a law firm or the press: confirm it in the text of the law first.

## What touches the interface
| Market | Rule and state | What it means for the design | Source |
|---|---|---|---|
| EU | Data Act, switching between providers; covers SaaS, with partial exceptions such as custom-built services. Changes to it were proposed and not adopted when checked | Leaving is a flow, not a support ticket: notice of at most two months, change-over as a rule within 30 days, at least 30 days to fetch the data, then deletion; export in a structured, machine-readable form; no switching charges from 12 January 2027. SAAS-EXP-01, SAAS-EXP-02, SAAS-BILL-02 | Secondary: https://nordialaw.com/cloud-switching-data-act/ |
| EU | AI Act: people are told they deal with an AI since 2 August 2026; duties for high-risk uses, among them hiring and the assessment of employees, from 2 December 2027 | An AI function that ranks, scores or assigns people needs an early look by legal. Employees and their representatives are informed before use; recognising emotions at work is as a rule forbidden. SAAS-AI-01, SAAS-MON-01 | Secondary: https://www.freshfields.com/en/our-thinking/blogs/technology-quotient/ai-in-the-workplace-outlook-for-2026-102meia (older than the change of dates) · for the dates: https://www.cosmhq.com/resources-posts/eu-ai-act-digital-omnibus-new-timeline-medical-devices |
| EU | Accessibility in public purchasing: EN 301 549. Version 4.1.1 with WCAG 2.2 came out in September 2026; version 3.2.1 was still the one cited in law | Buyers will ask for either. State which version the conformance report uses. SAAS-A11Y-14 | Official: https://accessible-eu-centre.ec.europa.eu/content-corner/news/european-accessibility-standard-en-301-549-has-been-updated-2026-09-07_en |
| US | ADA Title II, states and municipalities: WCAG 2.1 AA by 26 April 2027 (50,000 inhabitants or more) and 26 April 2028 (smaller) | Customers in the public sector pass the duty on to their suppliers. SAAS-A11Y-14 | Official: https://www.federalregister.gov/documents/2026/04/20/2026-07663/extension-of-compliance-dates-for-nondiscrimination-on-the-basis-of-disability-accessibility-of-web |
| Vietnam | Personal Data Protection Law 91/2025/QH15, since 1 January 2026 | Technology that watches employees only within the law and with their knowledge; employee data is deleted when the contract ends, unless agreed or required otherwise. SAAS-MON-01, SAAS-ADM-01 | Text: https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Law-91-2025-QH15-Personal-Data-Protection-665440.aspx |
| India | DPDP Act: most duties from May 2027 | The customer must be able to answer requests for access, correction and erasure in the product. SAAS-EXP-01 | Secondary: https://www.mondaq.com/india/data-protection/1708434/operationalising-indias-data-protection-regime-analysing-the-newly-notified-dpdp-rules-2025 |

## Named only: look up before use
- Privacy: GDPR and UK GDPR (the vendor is usually a processor; the product lets the customer meet access, erasure and export requests), CCPA/CPRA and other US state laws, PIPL and data localisation in China, the data protection laws of the Gulf states; ePrivacy for cookies.
- EU: NIS2, and DORA for suppliers of financial firms: both reach the vendor mostly through the contract (incident notice, audit, exit).
- Accessibility: Section 508 (US federal buyers), the European Accessibility Act where the service is for consumers, ADA. Buyers ask for a conformance report (VPAT / ACR).
- Assurance that buyers ask for: SOC 2, ISO/IEC 27001 and 27701, CSA STAR; HIPAA, PCI DSS, FedRAMP by sector.
- Subscriptions sold online to consumers or very small firms: rules on renewal and cancelling. The rows are in `xnm-ecommerce-pack`.

## Not checked, ask the specialist
Works council rights, retention periods, export control, electronic signatures and invoices, sector rules of the customer, and every market not named here.

---

## File: `references/xnm-abnormal-case-finder.md`

# Abnormal Case Finder: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Situation dimensions: SaaS / B2B values
| Dimension | Examples of abnormal values |
|---|---|
| V1 Product state | Trial expired; subscription past due; workspace suspended; feature flag off; plan downgraded with data over the new limit; sandbox versus production |
| V5 User / profile | Member, guest, admin, billing owner; user in several workspaces; deactivated user who owns records; last admin leaves; role changed mid-session; SSO-only user without access to the identity provider |
| V6 Data | 0, 1, and 1,000,000 rows; a 30-column table; very long names; deeply nested hierarchy; duplicate records; import with wrong encoding, wrong delimiter or 10% bad rows; a custom field deleted while in use |
| V7 Time | Users in different time zones; scheduled job at a daylight-saving change; long-running export; token or session expiry mid-task; end of billing period |
| V8 Concurrency | Two users edit one record; one deletes what another is editing; bulk action while data changes; the same user in two tabs; an automation and a person act at once |
| V9 System | Integration disconnected or its token revoked; webhook failing; rate limit hit; partial outage of one module; a migration in progress |
| V13 Safety & security | Permission revoked while the page is open; a shared link opened by an outsider; API key leaked; mass export by a departing user; SSO misconfiguration locking everyone out |
| V14 Scale and commerce | Seat limit reached on invite; usage quota exceeded; payment failed; plan change in the middle of a period; a bulk action that would exceed a limit |

## Hard cases
Walk these through when the product has the function. Write what administrator, user, guest and the vendor's support each see at that minute.

| Case | Why it is hard | What the design must answer |
|---|---|---|
| The last administrator has left the firm | Nobody can invite, pay or export | How the firm proves that it owns the workspace, who decides, how long it takes |
| Single sign-on is down or set up wrongly | Everybody is locked out, the one who can repair it too | A way in for emergencies, set up beforehand, watched and logged |
| Two firms merge, one is split | Same addresses, double records, different rights | What is joined, what stays apart, who wins on a conflict, a trial run |
| A bulk action stops half way | 1,800 of 4,300 are changed, e-mails have gone out | Which ones, go on or go back, what cannot be taken back |
| Downgrade with more data or seats than allowed | Somebody must decide what becomes read-only | Who chooses, until when, what the people concerned see |
| A person leaves and owned everything | Automations, keys and shared links run in that name | What stops, what is handed over, before the account is closed |
| An agent acted for a person | The person had rights to more than was meant | What was read and changed, on whose behalf, how to undo it |
| Rights are withdrawn while the page is open | Unsaved work, a page that still shows data | What happens to the draft, what disappears at once |
| Support works in the customer's workspace | Help is wanted, trust is at stake | Who asked, for how long, what is visible, where it is recorded |
| Leaving the product | The export lacks history, comments, links between records | What comes along, in which form, how long there is still access, proof of deletion |
| An import was wrong and is noticed after a week | People have worked on with the data since | What undo would destroy, a list of records changed since |
| Payment failed in accounting, not at the user | Users see "suspended" and can do nothing | A neutral text for users, the action only for the billing role, time before data is closed |

## Pairs that are often forgotten
Invite and withdraw the invitation · give a role and take it away · connect and disconnect · import and undo · share a link and end it · archive and restore · create a key and replace it · switch a function on for all and off again · move in and move out.

---

## File: `references/xnm-accessibility-review.md`

# Accessibility review: SaaS / B2B pack

Additions for business software: SaaS, B2B tools, admin consoles, intranets and internal tools. Apply them on top of the skill; where the two differ, the stricter one applies. Every code here carries this pack's tag (`SAAS-`) and is the pack's own check: it adds to the skill's checks and never replaces one. Legal points are risks to confirm, never findings of violation.

## Added checks
| Code | Check | Level |
|---|---|---|
| SAAS-AX-01 | Data grids, tree views, drag-and-drop boards and rich-text editors have full keyboard support and correct roles and states. | M |
| SAAS-AX-02 | Keyboard shortcuts can be discovered, changed or turned off. | M |
| SAAS-AX-03 | Long sessions: focus is never lost after an in-page update; status messages are announced. | M |
| SAAS-AX-04 | A conformance report in the format procurement asks for is planned (which format: to confirm with the buyer). | M |

Levels are a starting point: raise to C where the problem blocks a task for some users.

---

## File: `references/xnm-cognitive-walkthrough-goms.md`

# Cognitive Walkthrough & GOMS: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Run it twice: for a first-time user and for an expert. For the expert, KLM time for the repeated core task matters most; count keystrokes and pointer travel, and look for a keyboard path.
- Hick's law on navigation and filters: many peer menu items, many filter fields; propose grouping, search or recents.
- Fitts's law on dense tables: row actions that are small or appear only on hover are a risk on touch and for motor impairment.
- Question 1 for admins: would they know this setting exists and where to look for it?

---

## File: `references/xnm-design-benchmark-research.md`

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

## File: `references/xnm-design-build-parity.md`

# Design–Build Parity: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Compare with a seeded tenant holding realistic volumes and every role; check each role's view.
- Check keyboard operation and focus in the build against the specified order.
- SAAS-PAR-01: a missing permission-denied, empty, loading or partial-failure state in the build is M; a missing confirmation on a destructive or bulk action is C.
- Performance with large data is a parity question here: note any view that the design assumed instant and the build does not deliver.

---

## File: `references/xnm-design-critique-session.md`

# Design Critique Session: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Name the role and the buyer separately: the person who uses the screen is often not the person who pays. State whose goal the design serves.
- Bring usage data by role and plan, the top support tickets, and the largest customers' constraints.
- Ask of every new pattern: does the design system already have one for this job?
- Ranking: data safety and access control, then the core job of the primary role, then efficiency for frequent users, then growth goals.

---

## File: `references/xnm-design-system-lint.md`

# Design System Lint: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| DS-07 | Core components exist with all states: data table (loading, empty, error, selected, bulk), filter bar, form field with validation, modal and drawer, toast, permission-denied state, plan-locked state | M |
| SAAS-DS-03 | Density tokens (compact, default, comfortable) are defined once and applied through components, not per screen | m |
| DS-08 | Focus order and visible focus are specified for every interactive component, including grid cells and menus | M |
| DS-16 | One pattern per job across modules: one table, one filter model, one way to confirm deletion | M |
| SAAS-DS-17 | Theming or white-label tokens are separated from structural tokens | m |

---

## File: `references/xnm-heuristic-evaluation.md`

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

## File: `references/xnm-mobile-app-audit.md`

# Mobile App Audit: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Mobile companions to business software: approvals, notifications, field work, lookups, capture, light editing. The full product usually lives on the web; the app serves moments away from the desk.

## Inputs to ask for
- The roles that use mobile and their top tasks; what is intentionally web-only.
- Tenancy model (one user in several workspaces?), sign-in method (SSO, device management), offline needs.

## Checks
| Code | Check | Level |
|---|---|---|
| SAAS-TEN-01 | A notification or link opens in the workspace it belongs to, never in another one | C |
| SAAS-TEN-09 | The current workspace or organisation is always visible, and can be switched where the account has more than one and the role allows it | M |
| SAAS-AUTH-01 | SSO and enforced multi-factor work on mobile; a managed-device or expired-session block explains what to do | M |
| SAAS-APR-01 | An approval shows enough context to decide (who, what, amount, change), and approve / reject need a deliberate act | C |
| SAAS-OFF-01 | Offline capture queues changes, shows what is not yet synced, and resolves conflicts without silent loss | C |
| SAAS-NOTIF-01 | Notifications are grouped by workspace and type, controllable per type, and respect working hours | M |
| SAAS-LINK-01 | Deep links from email and chat open the item in the app, or on the web with a clear hand-off if the app cannot show it | M |
| SAAS-PAR-01 | What mobile cannot do is stated with a route to the web, not left as a dead end | m |

Administration is checked once, with the web checks. Where the app offers user management, billing and plan limits, the audit log, API keys, environments, shared editing or incident messages, apply the matching rows of `references/xnm-web-audit.md` (`SAAS-ADM`, `SAAS-BILL`, `SAAS-INT`, `SAAS-ROLE`, `SAAS-TEN-02`, `SAAS-COL-01`, `SAAS-INC-01`, `SAAS-MFA-01`, `SAAS-AI-01`, `SAAS-MON-01`) and cite those codes; the same problem is never reported under two codes.

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only.

---

## File: `references/xnm-persona-jtbd.md`

# Persona & JTBD: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Starting personas (provisional; verify with customer research)
| Code | Group | Points to watch |
|---|---|---|
| P1 | Daily end user | Uses it for hours; wants speed, keyboard, saved views; resents change |
| P2 | Occasional user | Forgets how it works; needs guidance and forgiving flows |
| P3 | Team lead or manager | Needs overview, reports, approvals, and to see the team's work |
| P4 | Workspace admin | Sets up users, roles, integrations; accountable when something breaks |
| P5 | IT and security admin | SSO, provisioning, audit, compliance; rarely uses the product itself |
| P6 | Economic buyer | Pays; wants proof of value, usage and control of cost; may never sign in |
| P7 | Evaluator in a trial | Limited time, comparing vendors, needs first value fast |
| P8 | External collaborator or guest | Limited access, no training, must not see too much |
| P9 | Developer or integrator | API, webhooks, sandbox, documentation |

Buyer and user differ: write jobs for each and note where they conflict.

## Job story example
"When a new person joins my team, I want to give them exactly the access they need in one step, so that they can start working today and I do not have to fix permissions later."

## Journey map
Stages: evaluate / trial and first value / buy / roll out and invite / daily use / expand to other teams / renew or leave. Mark hand-offs between evaluator, admin, users and buyer.

---

## File: `references/xnm-persuasive-design-review.md`

# Persuasive design review: SaaS / B2B pack

Additions for business software: SaaS, B2B tools, admin consoles, intranets and internal tools. Apply them on top of the skill; where the two differ, the stricter one applies. Every code here carries this pack's tag (`SAAS-`) and is the pack's own check: it adds to the skill's checks and never replaces one. Legal points are risks to confirm, never findings of violation.

## Added checks
| Code | Check | Level |
|---|---|---|
| SAAS-PD-01 | Upgrade prompts do not block work the plan already includes. | M |
| SAAS-PD-02 | Seat and usage overages are shown before they are incurred. | M |
| SAAS-PD-03 | Trial-to-paid conversion is announced in advance and cancelling is self-service. | M |
| SAAS-PD-04 | Admin-enforced settings are shown to members as such, not disguised as their own choice. | M |
| SAAS-PD-05 | Downgrade and export paths are as findable as upgrade. | M |

Levels are a starting point: raise to C where the claim is false, the exit is blocked, or the person is in a vulnerable situation.

---

## File: `references/xnm-review-orchestrator.md`

# Review Orchestrator: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Channels
Web application · mobile companion · email and chat notifications · admin console · public API documentation where design owns it.

## Chains
- Fixing the flow: run `xnm-use-case-writer` per role before the audit; most gaps are a role nobody drew.
- Finishing the UI: `xnm-design-system-lint` first; consistency across modules is the main quality risk.
- Before handover: `xnm-web-audit` groups ROLE, DEST and BULK are mandatory.

## Topics triggered by what the inventory finds
| Seen in the design | Add |
|---|---|
| Tables, filters, bulk actions | groups TBL, BULK · `xnm-ui-pixel-qa` |
| Settings, users, security | groups ROLE, ADM, INT |
| Records, approvals, exceptions, daily work | `xnm-web-audit` with its `work-applications.md` |
| Sign-up, trial, first run | group ONB · `xnm-cognitive-walkthrough-goms` · `xnm-ux-metrics-heart` |
| Pricing, plans, limits | group BILL · `xnm-writing-review` |
| Import, export, integrations | groups IMP, EXP, INT · `xnm-abnormal-case-finder` |

## Merge order
Data safety and access control, then enterprise blockers, then task blockers, then efficiency.

---

## File: `references/xnm-review-publisher.md`

# Review Publisher: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Jira labels: `permissions`, `admin`, `billing`, `data-table`, `onboarding`, and `enterprise-blocker` for a finding that would fail a customer's security or accessibility review.
- Stakeholder summary: order risks as data loss or exposure and organisation lock-out first, then enterprise blockers, then core-task problems.
- Note which plans and roles each finding affects.

---

## File: `references/xnm-rtl-ltr-bidi-review.md`

# RTL / LTR / Bidi Review: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Must not mirror
- Code, API keys, IDs, file paths, formulas, email addresses and URLs: always LTR.
- Charts: confirm axis direction with the brand; many keep time left to right.

## Checks
| Code | Addition | Level |
|---|---|---|
| BIDI-03 | Tables mirror column order, sort arrows and row actions; a pinned column pins to the reading-start side | M |
| BIDI-04 | User-generated content in another direction than the interface is isolated so punctuation and numbers do not jump | M |
| BIDI-08 | Keyboard navigation in grids follows the visual direction | M |

---

## File: `references/xnm-spec-traceability.md`

# Spec Traceability: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Add a dimension for role: a requirement is covered only when the screen exists for each role it applies to. A role with no design is M.
- TRACE-06: the state list adds no permission, plan locked, limit reached, partial failure, background job running, empty with and without filters.
- Trace customer-contract requirements (audit log, data export, SSO, accessibility conformance) to screens; an unmet contractual requirement is C.

---

## File: `references/xnm-spec-writer.md`

# Spec Writer: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Sections to add
- Roles and permissions matrix: for each screen and action, who can see, do, and configure it; what each other role sees instead.
- Tenancy and scope: workspace, organisation, environment; what crosses the boundary and what never does.
- Plan and limits: which plan unlocks the feature, limits, behaviour at and over the limit.
- Data at scale: expected volumes, pagination or virtualisation, sort and filter behaviour on the server, performance targets.
- Bulk and background operations: selection scope, progress, partial failure, retry, result location.
- Destructive actions: confirmation, soft delete and retention period, restore, audit entry.
- Audit and notifications: what is logged, who is notified, through which channel.
- API parity: whether the feature is available by API and with which scopes.
- Admin controls: settings that turn the feature on or off for an organisation.

## Rules
- A requirement with no stated role is incomplete.
- Empty, loading, error, no-permission and plan-locked states are required for every screen.

---

## File: `references/xnm-translation-check.md`

# Translation Check: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| SAAS-L10N-04 | Plurals and counts in bulk messages ("3 of 120 items failed") use proper plural rules, not concatenation | M |
| L10N-05 | Dates, times and numbers follow the user's locale while stored values keep the workspace's time zone; the time zone is shown where it matters | M |
| SAAS-L10N-06 | Domain terms the customer can rename (custom fields, object names) are not hard-coded in sentences | M |
| SAAS-L10N-11 | Emails, exports, PDFs and system notifications are in the translation scope, not only the interface | m |

---

## File: `references/xnm-ui-pixel-qa.md`

# UI Pixel QA: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| PX-06 | Table rows, column alignment (numbers right, text start) and action columns are consistent across modules | M |
| PX-08 | Long names (workspace, user, record), long numbers and long status labels truncate with a way to read the full value | M |
| SAAS-PX-09 | Layout holds at the minimum supported viewport and with a side panel open | M |
| SAAS-PX-10 | Break test with realistic extremes: 30-column table, 200-character names, 5-level nesting | M |

---

## File: `references/xnm-usability-test-plan.md`

# Usability Test Plan: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Recruit by role and by experience with the product: new, occasional and expert users behave differently, and the admin and the end user are different people.
- Use a seeded test workspace with realistic data volumes; an empty demo hides the problems.
- Tasks to cover: reach first value from an empty account, find and filter records, a bulk change with a partial failure, invite a user with the right role, recover from a mistake, change plan, export data.
- For expert users add a longitudinal method (diary study, repeated sessions): first-use tests miss learnability over time and efficiency.
- Measures: task success and time by role, errors on bulk and destructive actions, whether the participant can say what scope an action had, and whether they can explain a role's permissions.
- Customers' confidential data never appears in recordings; test in a sandbox.

---

## File: `references/xnm-use-case-writer.md`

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

## File: `references/xnm-ux-metrics-heart.md`

# UX Metrics (HEART): SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## HEART signals
| Dimension | Suggested signals |
|---|---|
| Happiness | In-product CSAT after key tasks; NPS by role (user, admin, buyer); support tickets per active account |
| Engagement | Active users per account and their share of seats; frequency of the core action; depth of feature use |
| Adoption | Activation: share of new accounts reaching the first-value event; time to value; feature adoption by plan; teammates invited |
| Retention | Account retention and expansion; seat growth; usage in the weeks before renewal |
| Task success | Completion and time for core workflows; error rate on imports and bulk actions; search success |

## Measures the industry requires
- Measure at two levels: the user and the account. A healthy account needs several active roles, not one champion.
- Trial-to-paid conversion with the activation event that predicts it.
- Permission-denied events and "request access" events (a signal of a confusing permission model).
- Destructive-action reversals and support restores.
- Time for an admin to onboard a new user.
- Cancellation flow: started versus completed, with stated reasons.
Customer data in analytics: no content of customers' records in event properties; respect each customer's contract on telemetry.

---

## File: `references/xnm-ux-writing.md`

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

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only.

---

## File: `references/xnm-web-audit.md`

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
