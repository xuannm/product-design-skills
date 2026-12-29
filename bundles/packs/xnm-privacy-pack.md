# xnm-privacy-pack

> Data privacy topic pack: what personal data (consent, permissions, cookies, sharing, tracking, children) adds to each general skill. Risks for privacy counsel, never findings of violation. Loaded when the request says --privacy. Not a skill to run alone.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Data privacy pack

The general skills of this library are written for any industry. This pack holds what data privacy adds to them, for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). It is not a skill to run on its own. Scope is global: where law differs by market, the files name the regulators and laws of the US, EU, UK, China, India and the Gulf as starting points.

## How to use it
1. Run the general skill the task calls for.
2. Open the file in this pack named after that skill (table below); if there is none, open `references/domain-brief.md` and apply it on top of the skill: extra inputs to ask for, extra checks and codes, vocabulary, law. Where the skill and the pack differ, the stricter one applies. Codes: a bare skill code in a pack file (`ACT-01`) is that same check in this field's wording, and replaces the skill's wording and level. A code with this pack's tag (`PRV-PAY-01`) is the pack's own check and adds to the skill. Report each problem once. When two packs, or a pack and the skill, describe the same problem under different codes, report it once, cite every code, and keep the strictest level.
3. In the report, state that the data privacy pack was applied.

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

# Domain brief: privacy pack

This file is the pack's fallback. A general skill that has no file of its own in this pack (for example an interview guide, a roadmap, an ideation session, an information architecture) reads this brief and applies it. Scope: data privacy, across industries.

## People and roles
Any person whose data is processed: user, non-user mentioned in someone's data, child, employee, person in a vulnerable situation; the organisation's privacy owner.

## Contexts and moments that matter
Moments of collection (sign-up, permission prompts, forms), moments of choice (consent, settings), moments of use that surprise (personalisation, sharing, advertising), and moments of control (access, export, deletion).

## Sensitive data
Special categories (health, biometrics, beliefs, sexual life, origin), precise location, children's data, financial data, contact lists, content of communications, inferred data.

## Doing research in this field
Research is itself data processing: collect the minimum, get informed consent, state retention, pseudonymise notes and recordings, restrict access, and delete on schedule. Do not bring real customer data into an AI tool without the privacy owner's approval. Screen-sharing exposes participants' data: use test accounts.

## Law and regulation (risks to confirm, never findings)
Data-protection laws differ by market in consent, legitimate use, children's ages, opt-out signals and transfer rules. Every legal point is a risk for the privacy owner to confirm.

## Vocabulary
Personal data, purpose, consent, legitimate use, opt-out, data subject rights, retention, processor and controller, privacy notice.

## Applying it by type of work
- Research: add a data plan to every study (what is collected, where it is kept, when it is deleted).
- Strategy and prioritisation: privacy obligations are constraints, not backlog items to rank.
- Design and IA: ask for data at the moment of need with the reason; privacy settings are findable in one place; refusing is as easy as accepting.
- Experiments and analytics: tracking for tests may itself need consent; never test a variant that makes refusal harder.

## What a specialist must still check
Lawful basis per purpose, transfer and retention rules, children's rules, impact assessment where required.

## In the report
Say that the privacy pack was applied through its domain brief and that the pack has no checks specific to the skill that was run.

---

## File: `references/xnm-abnormal-case-finder.md`

# Abnormal Case Finder: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Situation dimensions: privacy values
| Dimension | Examples of abnormal values |
|---|---|
| V4 Connected devices & OS | Permission denied, limited ("only this time", approximate location, selected photos) or revoked later in OS settings; tracking permission refused |
| V5 User / profile | A child or teen; a parent acting for a child; a user who refuses everything; a shared device; someone else's data entered by the user; a person at risk who must hide activity quickly |
| V6 Data | Sensitive data typed into a free-text field; another person's data in an upload; a photo with location metadata; data that the user says is wrong |
| V7 Time | Consent given under an old policy version; a consent that has expired; a deletion request during an open order or dispute; retention period reached |
| V10 Language & region | A user travelling to or from a region with different rights; a universal opt-out signal present; a market where the feature needs separate consent |
| V13 Safety & security | Account takeover followed by a data export; a rights request from someone who is not the user; a data breach that must be communicated in the product; a legal hold preventing deletion |
| V15 Choices | Consent refused; consent withdrawn mid-flow; partial consent (analytics yes, advertising no); "ask me later"; user changes their mind after sharing; objection to profiling; opt-out of sale or sharing |

---

## File: `references/xnm-accessibility-review.md`

# Accessibility review: privacy pack

Additions for data privacy, across industries. Apply them on top of the skill; where the two differ, the stricter one applies. Every code here carries this pack's tag (`PRV-`) and is the pack's own check: it adds to the skill's checks and never replaces one. Legal points are risks to confirm, never findings of violation.

## Added checks
| Code | Check | Level |
|---|---|---|
| PRV-AX-01 | Consent dialogs and permission pre-prompts are reachable and operable with keyboard and screen reader, and do not trap focus. | M |
| PRV-AX-02 | Accept and refuse are equally perceivable: same size, contrast and position in the focus order. | M |
| PRV-AX-03 | Privacy notices are in plain language with real headings, and readable at 200% zoom. | M |
| PRV-AX-04 | Rights requests can be made without a visual puzzle or a telephone call only. | M |

Levels are a starting point: raise to C where the problem blocks a task for some users.

---

## File: `references/xnm-cognitive-walkthrough-goms.md`

# Cognitive Walkthrough & GOMS: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Walk the refusal path as carefully as the acceptance path, and compare steps, time and effort; they should be equal.
- Question 3 for each choice: does the label say what will happen to the data, or only "Continue" and "OK"?
- Question 1 for settings: would a user know that this control exists and where to find it after the first run?
- Count how many screens a user must pass to withdraw consent or delete the account, and compare with sign-up.

---

## File: `references/xnm-design-benchmark-research.md`

# Design Benchmark Research: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Targets
Products praised or penalised for their privacy design in the same category; a privacy-first challenger; the platform's own apps as a reference for permission and consent patterns.

## Sources
The live consent, permission, settings and deletion flows; privacy policies and their change history; App Store privacy labels and Google Play Data safety sections; published enforcement decisions and fines by data protection authorities (a strong source of what regulators consider wrong); regulator guidance with design examples; academic and NGO audits of dark patterns. Record the date and the country version: consent flows differ by region.

## Extra profiling criteria
Sign-up data asked for; timing and wording of permission requests; consent banner layers and symmetry of choices; defaults for sharing and visibility; where privacy settings live and how many steps they take; rights requests and deletion; handling of children; transparency of AI and personalisation; what the product says it does with data against what its labels declare.

## Technical constraints
What consent management, tag management and SDKs allow; regional configuration; data residency; identity and age assurance options; platform rules on tracking and deletion.

## Law by market (starting points; privacy counsel or the data protection officer to confirm)
- EU and EEA: GDPR (lawful basis, consent conditions, transparency, data subject rights, data protection by design and by default, impact assessments, automated decisions); ePrivacy Directive for cookies and similar technologies. A reform of the cookie and consent rules (the "Digital Omnibus" on data) was still in negotiation in late 2026 and is not law: the existing rules apply. EU AI Act transparency duties apply to AI features (see the legal pack).
- UK: UK GDPR, Data Protection Act 2018, Data (Use and Access) Act 2025, PECR for cookies and marketing, the Age Appropriate Design Code.
- US: no federal comprehensive law. Twenty states had comprehensive privacy laws in effect in 2026 (more follow in 2027), and twelve of them require honouring a universal opt-out signal such as Global Privacy Control. California's CCPA/CPRA adds rules on opt-out, sensitive data, dark patterns and automated decision-making. Sector laws: HIPAA (health), GLBA (finance), FERPA (education), VPPA (video), state biometric laws such as Illinois BIPA, state consumer health data laws. Children: COPPA, whose amended rule has required compliance since 22 April 2026 (separate parental consent for disclosure to third parties, retention limits).
- India: DPDP Act 2023 with the DPDP Rules 2025, phased in: consent manager provisions from November 2026, the main obligations (notice, consent, security, breach reporting, children) from May 2027.
- China: PIPL (separate consent for sensitive data, sharing and cross-border transfer), Data Security Law, rules on minors and on app permissions.
- Brazil: LGPD. Canada: PIPEDA and Quebec's Law 25. Japan: APPI. South Korea: PIPA. Gulf: the Saudi PDPL, the UAE federal data protection law and the free-zone regimes. Check each target market; this list is not complete.
- Platform rules that act like law for apps: Apple's App Tracking Transparency, privacy nutrition labels and account deletion requirement; Google Play's Data safety form and account deletion requirement.
- Standards and guidance: ISO/IEC 27701, ISO 31700 (privacy by design for consumer goods and services), EDPB guidelines on consent, on dark patterns and on data protection by design, the NIST Privacy Framework.

Sources checked December 2026 for the dated items: https://www.europarl.europa.eu/legislative-train/spotlight-JD26/file-digital-package · https://www.enzuzo.com/blog/us-state-privacy-laws · https://www.hunton.com/privacy-and-cybersecurity-law-blog/coppa-rule-amendment-compliance-deadline-approaches · https://chambers.com/articles/s-r-data-india-s-digital-personal-data-protection-regime-takes-effect

---

## File: `references/xnm-design-build-parity.md`

# Design–Build Parity: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Compare what the build does, not only how it looks: with a network inspector, confirm that nothing is sent to third parties before the choice the design promises, and that a refusal is respected.
- PAR-01: a missing refuse option, a pre-set toggle or an absent deletion flow in the build is C.
- Check each regional variant of the consent flow; they often drift apart.
- Use synthetic accounts; never capture real users' personal data in comparison images.

---

## File: `references/xnm-design-critique-session.md`

# Design Critique Session: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Bring the data inventory for the flow and the privacy owner, or record that neither was available.
- For every piece of data the design asks for, the designer says what it is for and what happens if the user refuses.
- A growth goal that depends on more data or weaker defaults is named as such and weighed openly.
- Ranking: exposure of personal data and unreal choices first, then clarity, then convenience.

---

## File: `references/xnm-design-system-lint.md`

# Design System Lint: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| PRV-DS-07 | The system has one consent component, one permission pre-prompt, one "your data" settings pattern and one masked-field component, each with all states | M |
| PRV-DS-18 | In the consent and choice components, accept and refuse use the same button hierarchy; no variant makes refusal a text link next to a primary button | C |
| PRV-DS-19 | Toggles show their state unambiguously in every mode and theme; a toggle is never used for a choice phrased in the negative | M |
| PRV-DS-17 | Masked and revealed variants exist for personal data shown on screen | m |

---

## File: `references/xnm-heuristic-evaluation.md`

# Heuristic Evaluation: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Set A: check questions for privacy
| # | Check question |
|---|---|
| N1 | Can the user see what the product knows about them, what is shared and with whom, and whether a setting has taken effect? |
| N2 | Are data practices explained in the user's words, not in legal or technical terms? |
| N3 | Can every consent and every sharing be undone as easily as it was given? Can data be deleted? |
| N5 | Are accidental disclosures prevented: public by mistake, wrong recipient, a preview on a lock screen? |
| N6 | Are privacy controls where the user expects them, at the moment the data is used, not only deep in settings? |

## Set D: privacy heuristics
| # | Heuristic |
|---|---|
| D1 | Ask for less: collect only what the task needs, at the precision it needs |
| D2 | Private by default: the user shares by choice, never by oversight |
| D3 | Honest choice: accepting and refusing are equally easy, and refusing costs nothing that is not needed |
| D4 | Explain at the moment: say what and why where the data is taken, in one or two sentences |
| D5 | No surprises: data is used only in ways the person would expect from what they were told |
| D6 | Control that lasts: every choice can be seen, changed and withdrawn later |
| D7 | Protect the vulnerable: children and people in sensitive situations get the safest setting without asking |

## Severity
A problem that exposes personal data to others, takes sensitive data without a real choice, or makes withdrawal or deletion impossible is level 4.

---

## File: `references/xnm-mobile-app-audit.md`

# Mobile App Audit: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Any app that collects, infers, stores or shares personal data: accounts, profiles, location, contacts, photos, sensors, identifiers, analytics, advertising, personalisation, AI features. Combine with an industry pack where one applies.

## Inputs to ask for
- The data inventory for the flow: what is collected, for which purpose, on which legal basis, kept how long, shared with whom, sent to which countries.
- Target markets and whether children or other vulnerable groups are likely users.
- Third-party SDKs in the app and what each collects.
- Whether a data protection impact assessment exists, and who the privacy owner is.

## Checks
| Code | Check | Level |
|---|---|---|
| PRIV-01 | Viewing and exporting personal data is a legal right in many markets (in the EU, the rights of access and of portability under the GDPR): where one applies, a missing route is at least Major, the export is in a format a person can open, and counsel confirms what the market requires | M |
| PRIV-03 | Each OS permission is requested in context, at the moment of need, after a short explanation of the benefit; the feature degrades gracefully when it is refused, and the app does not ask again on every launch | M |
| PRIV-04 | Account and data deletion can be started inside the app, states what is deleted, what is kept and why, and how long it takes | C |
| PRV-MIN-01 | Every field and permission asked for is needed for a stated purpose; optional data is marked optional and can be skipped | M |
| PRV-MIN-02 | Precision matches the need: approximate location, a year instead of a birth date, a nickname instead of a legal name, where the purpose allows | M |
| PRV-NTC-01 | A short, layered notice at the point of collection says what, why and who receives it, with a link to the full policy; the policy alone is not the notice | M |
| PRV-NTC-02 | The privacy policy is reachable in two steps from anywhere in the app, in the app's language, without signing in | M |
| PRV-CNS-01 | Consent is a clear, separate, affirmative act: no pre-ticked boxes, no consent bundled with terms, one choice per purpose | C |
| PRV-CNS-02 | Refusing is as easy and as visible as accepting, and refusal does not block features that do not need the data | C |
| PRV-CNS-03 | Consent can be withdrawn as easily as it was given, from a settings screen the user can find, with immediate effect | C |
| PRV-CNS-04 | Sensitive data (health, biometrics, precise location, beliefs, sexuality, children's data, financial details) has its own explicit choice and its own explanation | C |
| PRV-TRK-01 | Tracking for advertising or cross-app profiling starts only after the choice the platform and the law require, and the pre-prompt does not mislead | C |
| PRV-TRK-02 | Analytics and crash reporting are disclosed, limited to what is needed, and can be turned off where the law gives that right | M |
| PRV-TRK-03 | Session recording, heatmaps and screen capture tools mask typed input, payment and identity fields and any screen with sensitive content by default; masking is checked in the recording, not assumed from configuration | C |
| PRV-RGT-01 | Access, correction, export, deletion and objection are available from one "your data" area, with status and expected time for each request | M |
| PRV-RGT-02 | Opt-out of sale, sharing and targeted advertising is offered where state law requires it, and a universal opt-out signal is honoured and shown as honoured | C (US) |
| PRV-RGT-03 | A request about personal data shows its status and the date by which it will be answered; the export arrives in a format a person can open, with an explanation of each part | M |
| PRV-HUB-01 | One privacy area shows every choice the user has made with its current state (permissions, consents, sharing, marketing), and a change takes effect at once and is confirmed | M |
| PRV-SHR-01 | Each sharing with another person, app or company shows who receives what before it happens, and can be reviewed and revoked later | C |
| PRV-SHR-02 | Defaults are private: profiles, activity, location and contact discovery are off or limited until the user chooses | C |
| PRV-VIS-01 | Personal data is not exposed to bystanders or other apps: notification previews, lock screen, app switcher, clipboard, screenshots of sensitive screens | M |
| PRV-VIS-02 | Location, camera, microphone and contact access is indicated while in use; background or "always" access is asked for only when a feature the user turned on needs it, and says why | M |
| PRV-INC-01 | A notice about a security incident says in plain words what happened, which of the person's data was involved, what the organisation has done and what the person should do, with a route to help; the template exists before it is needed | M |
| PRV-CHD-01 | Where children are likely users: age is established in a way that fits the risk, parental consent is obtained where required, defaults are the most protective, and there is no profiling or nudging for more data | C |
| PRV-ADM-01 | A decision made by an algorithm about the person (eligibility, price, ranking, moderation) is disclosed, with the main factors and a way to contest or reach a human | M |
| PRV-AI-02 | For AI features: the user is told what content is sent to a model, whether it is used for training, and how to opt out or delete it | C |
| PRV-RET-03 | Retention is stated in plain terms, and inactive accounts and old data are deleted as stated | m |
| PRV-DP-01 | No privacy dark patterns: confirm-shaming, hidden refusal, repeated nagging after a no, misleading toggles, a longer path to protect privacy than to give it up | C |

## Law by market (starting points; privacy counsel or the data protection officer to confirm)
- EU and EEA: GDPR (lawful basis, consent conditions, transparency, data subject rights, data protection by design and by default, impact assessments, automated decisions); ePrivacy Directive for cookies and similar technologies. A reform of the cookie and consent rules (the "Digital Omnibus" on data) was still in negotiation in late 2026 and is not law: the existing rules apply. EU AI Act transparency duties apply to AI features (see the legal pack).
- UK: UK GDPR, Data Protection Act 2018, Data (Use and Access) Act 2025, PECR for cookies and marketing, the Age Appropriate Design Code.
- US: no federal comprehensive law. Twenty states had comprehensive privacy laws in effect in 2026 (more follow in 2027), and twelve of them require honouring a universal opt-out signal such as Global Privacy Control. California's CCPA/CPRA adds rules on opt-out, sensitive data, dark patterns and automated decision-making. Sector laws: HIPAA (health), GLBA (finance), FERPA (education), VPPA (video), state biometric laws such as Illinois BIPA, state consumer health data laws. Children: COPPA, whose amended rule has required compliance since 22 April 2026 (separate parental consent for disclosure to third parties, retention limits).
- India: DPDP Act 2023 with the DPDP Rules 2025, phased in: consent manager provisions from November 2026, the main obligations (notice, consent, security, breach reporting, children) from May 2027.
- China: PIPL (separate consent for sensitive data, sharing and cross-border transfer), Data Security Law, rules on minors and on app permissions.
- Brazil: LGPD. Canada: PIPEDA and Quebec's Law 25. Japan: APPI. South Korea: PIPA. Gulf: the Saudi PDPL, the UAE federal data protection law and the free-zone regimes. Check each target market; this list is not complete.
- Platform rules that act like law for apps: Apple's App Tracking Transparency, privacy nutrition labels and account deletion requirement; Google Play's Data safety form and account deletion requirement.
- Standards and guidance: ISO/IEC 27701, ISO 31700 (privacy by design for consumer goods and services), EDPB guidelines on consent, on dark patterns and on data protection by design, the NIST Privacy Framework.

Sources checked December 2026 for the dated items: https://www.europarl.europa.eu/legislative-train/spotlight-JD26/file-digital-package · https://www.enzuzo.com/blog/us-state-privacy-laws · https://www.hunton.com/privacy-and-cybersecurity-law-blog/coppa-rule-amendment-compliance-deadline-approaches · https://chambers.com/articles/s-r-data-india-s-digital-personal-data-protection-regime-takes-effect

---

## File: `references/xnm-persona-jtbd.md`

# Persona & JTBD: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Privacy attitudes to add to any persona set (provisional; verify with research)
| Code | Attitude | Points to watch |
|---|---|---|
| A1 | Unconcerned | Accepts everything to get on; needs protective defaults because they will not change them |
| A2 | Pragmatist | Shares when the benefit is clear; wants a short reason at the moment of asking |
| A3 | Guarded | Refuses by default; needs the product to work without optional data |
| A4 | At-risk person | Someone for whom exposure is dangerous: a person fleeing abuse, an activist, a minority; needs strong defaults, quick hiding and deletion |
| A5 | Child or teen | Does not weigh long-term consequences; needs the most protective settings and no pressure |
| A6 | Parent or guardian | Decides for someone else; needs clear, honest information and oversight tools that respect the child |
| A7 | Person managing shared devices or accounts | Privacy from the people nearby matters more than from companies |

Privacy is rarely the job the person came to do: write it as a constraint on their real jobs.

## Job story example
"When an app asks for my location, I want to know what I get for it and whether I can say no, so that I can decide without feeling tricked."

## Journey map
Add a row for data: at each stage, what is collected, what the person is told, and what they can control.

---

## File: `references/xnm-persuasive-design-review.md`

# Persuasive design review: privacy pack

Additions for data privacy, across industries. Apply them on top of the skill; where the two differ, the stricter one applies. Every code here carries this pack's tag (`PRV-`) and is the pack's own check: it adds to the skill's checks and never replaces one. Legal points are risks to confirm, never findings of violation.

## Added checks
| Code | Check | Level |
|---|---|---|
| PRV-PD-01 | Refusing consent takes the same number of steps as accepting, at the same level. | M |
| PRV-PD-02 | No pre-ticked boxes, no confirm-shaming, no repeated prompting after a refusal. | M |
| PRV-PD-03 | Data-sharing choices are separate from each other and from the terms. | M |
| PRV-PD-04 | The more protective setting is the default, above all for children. | M |
| PRV-PD-05 | Deleting an account is not harder than creating one. | M |

Levels are a starting point: raise to C where the claim is false, the exit is blocked, or the person is in a vulnerable situation.

---

## File: `references/xnm-review-orchestrator.md`

# Review Orchestrator: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## When to add this pack
Whenever the design collects personal data, asks for a permission, shows a consent or cookie choice, shares data with people or companies, or personalises with data. It combines with an industry pack: apply both.

## Chains
- Fixing the flow: `xnm-abnormal-case-finder` with this pack (refusals, withdrawals and deletion are the cases usually missing).
- Finishing the UI: `xnm-ui-pixel-qa` on every consent and permission dialog; `xnm-translation-check` on consent text.

## Topics triggered by what the inventory finds
| Seen in the design | Add |
|---|---|
| Sign-up, profile, forms | groups MIN, NTC, FORM |
| Permission prompts | PRIV-03 · `xnm-writing-review` |
| Consent, cookies, tracking | groups CNS, COOK, TRK, GPC, DP |
| Sharing, social features, visibility | groups SHR, VIS |
| Settings, account deletion | groups RGT, RET, PRIV-04 |
| Children or teens | group CHD |
| AI, recommendations, scoring | groups ADM, AI |

## Merge order
Exposure of personal data and choices that are not real choices come first.

---

## File: `references/xnm-review-publisher.md`

# Review Publisher: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Jira labels: `privacy`, plus `consent`, `tracking`, `data-rights` or `children` as fits.
- Findings at level C go to the privacy owner or data protection officer as well as the design team.
- Stakeholder summary: order risks as exposure of personal data, unlawful collection or tracking, blocked rights, then the rest.
- No real personal data in any published capture.

---

## File: `references/xnm-rtl-ltr-bidi-review.md`

# RTL / LTR / Bidi Review: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Consent banners and permission explanations mirror like any dialog; the order of accept and refuse must not change their relative prominence when mirrored.
- Legal names, email addresses, identifiers and URLs in a privacy notice stay LTR inside RTL text.
- BIDI-03: a mirrored toggle whose on and off sides are unclear is C for a consent or sharing setting.

---

## File: `references/xnm-spec-traceability.md`

# Spec Traceability: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Add columns for personal data items and for the consent or notice text ID: every data item in the inventory traces to the screen where the person is told about it; an item with no notice is C.
- Every consent in the spec traces to a withdrawal path and to stored evidence.
- TRACE-06: the state list adds permission denied, permission limited, consent refused, consent withdrawn, deletion requested.
- A screen that collects data absent from the inventory is a finding for the privacy owner.

---

## File: `references/xnm-spec-writer.md`

# Spec Writer: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Sections to add for every screen that collects, shows or shares personal data
- Data table: item, purpose, legal basis, required or optional, source, retention, recipients, countries.
- Consent and choices: the exact text ID and version shown, what is stored as evidence (who, when, which version, which choice), and how withdrawal works.
- Permissions: when each is requested, the explanation shown first, behaviour when refused or later revoked.
- Defaults: the initial state of every sharing and visibility setting, with the reason.
- Rights: how access, correction, export, deletion and objection are reached from this feature.
- Third parties: SDKs and embedded services involved, and what loads before a choice.
- Regional variants: which markets see which version of the flow.

## Rules
- A requirement that adds a data item or a recipient is marked for privacy review, and may need an impact assessment.
- "Collect for future use" is not a purpose: every item has one now.

---

## File: `references/xnm-translation-check.md`

# Translation Check: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| PRV-L10N-06 | Consent, notice and rights texts are available in every language the product is offered in; a consent given on an untranslated text is at risk | C |
| PRV-L10N-11 | Legal terms (consent, legitimate interest, sale, sharing, profiling) use the wording the law of that market uses; no shortened translation is proposed for consent text | C |
| PRV-L10N-12 | The translated accept and refuse labels are equally clear and equally short; a translation must not make one choice vaguer than the other | C |

---

## File: `references/xnm-ui-pixel-qa.md`

# UI Pixel QA: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| PRV-PX-04 | Accept and refuse buttons in a consent or permission dialog have the same size, weight and contrast, measured, not judged by eye. Report the measured values of both; Critical where the difference makes refusing visibly harder (a text link beside a filled button, a lower-contrast or smaller refuse), Minor for a difference within the design system's tolerance | C |
| PX-08 | A privacy notice, a purpose description or a toggle label is never truncated | C |
| PRV-PX-09 | A consent banner does not cover the controls needed to refuse, or the page's primary content on small screens | M |
| PX-15 | Break test in the longest language: both choices stay visible without scrolling | M |

---

## File: `references/xnm-usability-test-plan.md`

# Usability Test Plan: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- The study itself processes personal data: get informed consent, record only what is needed, set a retention period, store recordings securely, and let participants withdraw.
- Use synthetic accounts and data; never ask participants to expose their own messages, contacts, health or finances unless the protocol covers it.
- Test comprehension, not only completion: after a consent or permission step, ask what the participant agreed to and how they would undo it.
- Tasks to cover: refuse a permission and continue, refuse cookies, find and change a sharing setting, withdraw a consent, export data, delete the account.
- Measures: share of participants who can state what was collected and why; time and steps to refuse compared with to accept; success in withdrawing and deleting.
- Do not A/B test consent designs to maximise acceptance; a design that raises acceptance by confusing people fails the legal test for consent.

---

## File: `references/xnm-use-case-writer.md`

# Use Case Writer: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Template fields
```
Personal data used: <items> · Purpose · Legal basis · Recipients
Consent state: not asked | given | refused | withdrawn   ← state how behaviour differs
Permission state: not asked | granted | denied | limited | revoked in OS settings
Data subject: the actor, or another person whose data the actor handles (a contact, a child, a customer)
```

## Writing rules
- Every UC that needs optional data or a permission has a flow for refusal that still reaches the user's goal where possible.
- Withdrawal of consent, export and deletion are written as use cases of their own.
- When the actor handles another person's data, say how that person is informed or protected.

## Review
| Code | Addition | Level |
|---|---|---|
| UC-01 | Consent or permission state missing from the allowed states | M |
| UC-02 | No refusal flow for an optional data request | C |

---

## File: `references/xnm-ux-metrics-heart.md`

# UX Metrics (HEART): data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Measures for privacy
- Symmetry: steps and time to refuse against to accept, for each consent and permission.
- Comprehension: share of users who can say what they agreed to (from research, not analytics).
- Permission grant rate together with later revocation in OS settings (a high grant followed by revocation signals a misleading request).
- Rights requests: number, completion rate, time to fulfil; account deletions started and completed.
- Opt-outs and universal signals received and honoured.
- Complaints and regulator contacts about data.

## Rules for measuring anything
- Analytics is processing of personal data: each event needs a purpose and a lawful basis, and it stops when the user refuses.
- No personal content, free text, precise location or sensitive categories in event properties.
- Do not report a rising consent rate as success on its own; pair it with comprehension and withdrawal.
- Session replay and heatmaps mask all inputs and are disclosed.

---

## File: `references/xnm-ux-writing.md`

# UX Writer: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the references of every `xnm-ux-writing` skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Checks against real conditions
- "We do not sell your data" is a legal claim: write it only when legal has confirmed it under the definitions of the market.
- Anonymous is not pseudonymous or aggregated; deleted is not deactivated or hidden; "never shared" must be true of every SDK.
- A purpose is specific: "to show nearby stores", not "to improve your experience".
- Do not promise security or privacy in absolute terms.

## Risk level 1 strings
Besides the general kinds: consent requests, permission explanations, cookie banners, privacy notices at the point of collection, sharing and visibility settings, deletion and export text, texts about children's data, breach notifications. Text approved by legal is not rewritten or shortened without going back to legal.

## Copy guide additions
- A request for data says what, why and what the person gets, in one or two sentences, before the button.
- The two choices are parallel and neutral: "Allow" / "Don't allow", "Accept" / "Refuse". Never "Yes, improve my experience" against "No, I don't care about my privacy".
- Name the action on the toggle in the positive: "Share my activity with friends", not "Don't hide my activity".
- Say who: name the recipient or the category of recipients, not "partners".
- Deletion text says what is deleted, what is kept, for how long and why.
- Plain words for legal ideas, with the legal term available in the full notice.

## Vocabulary
| Term | Plain wording |
|---|---|
| Processing | Using your data |
| Legitimate interest | A reason the law allows without asking, which you can object to |
| Third parties | Other companies (name them or their type) |
| Profiling | Using your data to predict things about you |
| Data controller | The company that decides how your data is used |
| Withdraw consent | Change your mind |

## Law by market (starting points; privacy counsel or the data protection officer to confirm)
- EU and EEA: GDPR (lawful basis, consent conditions, transparency, data subject rights, data protection by design and by default, impact assessments, automated decisions); ePrivacy Directive for cookies and similar technologies. A reform of the cookie and consent rules (the "Digital Omnibus" on data) was still in negotiation in late 2026 and is not law: the existing rules apply. EU AI Act transparency duties apply to AI features (see the legal pack).
- UK: UK GDPR, Data Protection Act 2018, Data (Use and Access) Act 2025, PECR for cookies and marketing, the Age Appropriate Design Code.
- US: no federal comprehensive law. Twenty states had comprehensive privacy laws in effect in 2026 (more follow in 2027), and twelve of them require honouring a universal opt-out signal such as Global Privacy Control. California's CCPA/CPRA adds rules on opt-out, sensitive data, dark patterns and automated decision-making. Sector laws: HIPAA (health), GLBA (finance), FERPA (education), VPPA (video), state biometric laws such as Illinois BIPA, state consumer health data laws. Children: COPPA, whose amended rule has required compliance since 22 April 2026 (separate parental consent for disclosure to third parties, retention limits).
- India: DPDP Act 2023 with the DPDP Rules 2025, phased in: consent manager provisions from November 2026, the main obligations (notice, consent, security, breach reporting, children) from May 2027.
- China: PIPL (separate consent for sensitive data, sharing and cross-border transfer), Data Security Law, rules on minors and on app permissions.
- Brazil: LGPD. Canada: PIPEDA and Quebec's Law 25. Japan: APPI. South Korea: PIPA. Gulf: the Saudi PDPL, the UAE federal data protection law and the free-zone regimes. Check each target market; this list is not complete.
- Platform rules that act like law for apps: Apple's App Tracking Transparency, privacy nutrition labels and account deletion requirement; Google Play's Data safety form and account deletion requirement.
- Standards and guidance: ISO/IEC 27701, ISO 31700 (privacy by design for consumer goods and services), EDPB guidelines on consent, on dark patterns and on data protection by design, the NIST Privacy Framework.

Sources checked December 2026 for the dated items: https://www.europarl.europa.eu/legislative-train/spotlight-JD26/file-digital-package · https://www.enzuzo.com/blog/us-state-privacy-laws · https://www.hunton.com/privacy-and-cybersecurity-law-blog/coppa-rule-amendment-compliance-deadline-approaches · https://chambers.com/articles/s-r-data-india-s-digital-personal-data-protection-regime-takes-effect

---

## File: `references/xnm-web-audit.md`

# Web Audit: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Any website or web app that sets cookies or similar technologies, collects personal data through forms and accounts, or embeds third-party content.

## Checks
The app pack's groups MIN, NTC, CNS, RGT, SHR, CHD, ADM, AI, RET and DP apply to web with the same codes. Web adds:

| Code | Check | Level |
|---|---|---|
| PRV-COOK-01 | No non-essential cookie, pixel or script loads before the choice the law of the market requires; the design shows the page working before consent | C |
| PRV-COOK-02 | The consent banner offers accept and refuse at the same level, in the same style, on the first layer; no colour or size trick favours accept | C |
| PRV-COOK-03 | Choices by purpose are available without a maze; "legitimate interest" toggles are not pre-set on in a hidden layer | M |
| PRV-COOK-04 | The choice can be changed at any time from a persistent link; the banner does not return on every visit after a refusal | M |
| PRV-COOK-05 | The banner does not block reading legal notices or reaching the content with a keyboard and a screen reader | M |
| PRV-GPC-01 | A universal opt-out signal from the browser is recognised and the result is shown to the user where state law requires it | C (US) |
| PRV-FORM-02 | Each form states why data is asked for, marks optional fields, and does not ask for more than the task needs; marketing consent is separate and unticked | M |
| PRV-FORM-03 | Personal data never travels in URLs or page titles, and form values are not sent to analytics or session-replay tools | C |
| PRV-EMB-01 | Embedded maps, videos, fonts and social widgets do not contact third parties before the user chooses, or use a privacy-preserving mode with a click to load | M |
| PRV-ACC-04 | Rights requests can be made without creating an account and without proving more identity than the risk requires | M |
| PRV-SRCH-02 | Site search terms and pages viewed about sensitive topics are not shared with advertisers | C |

## Law by market (starting points; privacy counsel or the data protection officer to confirm)
- EU and EEA: GDPR (lawful basis, consent conditions, transparency, data subject rights, data protection by design and by default, impact assessments, automated decisions); ePrivacy Directive for cookies and similar technologies. A reform of the cookie and consent rules (the "Digital Omnibus" on data) was still in negotiation in late 2026 and is not law: the existing rules apply. EU AI Act transparency duties apply to AI features (see the legal pack).
- UK: UK GDPR, Data Protection Act 2018, Data (Use and Access) Act 2025, PECR for cookies and marketing, the Age Appropriate Design Code.
- US: no federal comprehensive law. Twenty states had comprehensive privacy laws in effect in 2026 (more follow in 2027), and twelve of them require honouring a universal opt-out signal such as Global Privacy Control. California's CCPA/CPRA adds rules on opt-out, sensitive data, dark patterns and automated decision-making. Sector laws: HIPAA (health), GLBA (finance), FERPA (education), VPPA (video), state biometric laws such as Illinois BIPA, state consumer health data laws. Children: COPPA, whose amended rule has required compliance since 22 April 2026 (separate parental consent for disclosure to third parties, retention limits).
- India: DPDP Act 2023 with the DPDP Rules 2025, phased in: consent manager provisions from November 2026, the main obligations (notice, consent, security, breach reporting, children) from May 2027.
- China: PIPL (separate consent for sensitive data, sharing and cross-border transfer), Data Security Law, rules on minors and on app permissions.
- Brazil: LGPD. Canada: PIPEDA and Quebec's Law 25. Japan: APPI. South Korea: PIPA. Gulf: the Saudi PDPL, the UAE federal data protection law and the free-zone regimes. Check each target market; this list is not complete.
- Platform rules that act like law for apps: Apple's App Tracking Transparency, privacy nutrition labels and account deletion requirement; Google Play's Data safety form and account deletion requirement.
- Standards and guidance: ISO/IEC 27701, ISO 31700 (privacy by design for consumer goods and services), EDPB guidelines on consent, on dark patterns and on data protection by design, the NIST Privacy Framework.

Sources checked December 2026 for the dated items: https://www.europarl.europa.eu/legislative-train/spotlight-JD26/file-digital-package · https://www.enzuzo.com/blog/us-state-privacy-laws · https://www.hunton.com/privacy-and-cybersecurity-law-blog/coppa-rule-amendment-compliance-deadline-approaches · https://chambers.com/articles/s-r-data-india-s-digital-personal-data-protection-regime-takes-effect

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
