# xnm-privacy-pack

> Data privacy topic pack: what personal data (consent, permissions, cookies, sharing, tracking, children) adds to each general skill. Risks for privacy counsel, never findings of violation. Loaded when the request says --privacy. Not a skill to run alone.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Data privacy pack

The general skills of this library are written for any industry. This pack holds what data privacy adds to them, for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). It is not a skill to run on its own. Scope is global: where law differs by market, the files name the regulators and laws of the US, EU, UK, Vietnam, China, India and others as starting points.

## How to use it
1. Run the general skill the task calls for.
2. Open the file in this pack named after that skill (list below); if there is none, open `references/domain-brief.md` and apply it on top of the skill: extra inputs to ask for, extra checks and codes, vocabulary, law. Where the skill and the pack differ, the stricter one applies. Codes: a bare skill code in a pack file (`ACT-01`) is that same check in this field's wording, and replaces the skill's wording and level. A code with this pack's tag (`PRV-PAY-01`) is the pack's own check and adds to the skill. Report each problem once. When two packs, or a pack and the skill, describe the same problem under different codes, report it once, cite every code, and keep the strictest level.
3. Designing, writing or specifying, not only reviewing: also `references/design-by-market.md` (what to settle first, one base with few variants, the moments and their states). Markets, laws, dates and sources: `references/law-and-standards.md`, the rows of the target market only. Open them when the task touches them. No market named: work with the strict base, say so, and ask for the markets once if they change the result.
4. In the report, state that the data privacy pack was applied.

Legal points are risks for legal and compliance to confirm. Look up every law, date and threshold in the current source for the target market before it goes into a report.

## Files
Named after the skill they add to: `references/xnm-cognitive-walkthrough-goms.md`, `references/xnm-design-benchmark-research.md`, `references/xnm-persona-jtbd.md`, `references/xnm-usability-test-plan.md`, `references/xnm-ux-metrics-heart.md`, `references/xnm-design-build-parity.md`, `references/xnm-design-critique-session.md`, `references/xnm-design-system-lint.md`, `references/xnm-heuristic-evaluation.md`, `references/xnm-mobile-app-audit.md`, `references/xnm-review-orchestrator.md`, `references/xnm-review-publisher.md`, `references/xnm-rtl-ltr-bidi-review.md`, `references/xnm-translation-check.md` (plugin `xnm-globalization`), `references/xnm-ui-pixel-qa.md`, `references/xnm-web-audit.md`, `references/xnm-abnormal-case-finder.md`, `references/xnm-spec-traceability.md`, `references/xnm-spec-writer.md`, `references/xnm-use-case-writer.md`, `references/xnm-accessibility-review.md`, `references/xnm-persuasive-design-review.md`.

| Other skills | Pack file |
| --- | --- |
| any other general skill | `references/domain-brief.md` |
| `xnm-ux-writing`, `xnm-writing-review`, `xnm-figma-english-editor` | `references/xnm-ux-writing.md` |

---

## File: `references/design-by-market.md`

# Designing for several markets: privacy

For any skill that designs, writes or specifies a flow with personal data. Legal details and sources: `law-and-standards.md`. This page helps to prepare a design and the questions for counsel; it does not say that a design is lawful.

## 1. Settle before the first screen
Where the people are (not the company) · their ages, and whether children are likely · which data, and which of it is sensitive · each purpose in one plain sentence · who receives it · whether a system decides or a model learns from it. What is unknown is written down as an assumption with an owner. An item without a purpose today is left out.

## 2. One base, few variants
Build one strict base for all markets. Make a variant only where a law fixes the words, the age, the default or a deadline, or where the strict form would harm the task. Each variant records: market, what differs, the row in the law page, the text ID, who confirmed it.

- **Base:** one choice per purpose, nothing chosen beforehand, yes and no alike, the reason at the place, protective defaults, everything changeable in one place, evidence kept.
- **Usually differs:** age limits and who agrees for a child · whether statistics need a yes or only a way to object · the opt-out signal · the deadlines shown for a request · the notice before an automated decision · how fast people are told of a leak.
- **Which market applies** is decided by stated rules (residence in the account, shop, place), not by language. Unknown or contradictory: the base. A traveller does not lose a choice already made.

## 3. The moments and their states
| Moment | Base design | States that are often missing | Market changes it |
|---|---|---|---|
| Collecting | What, why, who receives it: one or two sentences beside the field or before the button | Optional left empty · another person's data entered · purpose changed later | India: the notice stands by itself. Vietnam: sensitive data is named as such |
| Consent | One switch or question per purpose, off; "Allow" and "Don't allow" alike | Partly agreed · closed without a choice (counts as no) · withdrawn in the middle of a task · old text version | Vietnam, EU, California: no default, silence or closing is not a yes |
| Cookies and trackers | Accept and refuse on the first layer; nothing optional loads before | Signal from the browser present · refused, and the page still works · choice changed later | UK: statistics may start with a way to object. US states: opt-out, signal honoured and shown |
| System permission | Asked when the feature is used, after one sentence on the benefit | Refused · only this time · approximate place · taken back in the system settings | Hardly; the platform decides |
| AI on people's data | What goes to the model, whether it trains, a switch for training apart from using the feature | Training refused, feature still works · deleted from the history but already learned: say so | China: separate consent for sensitive content |
| Decision by a system | Before: that a system takes part, what for, what it looks at. After: the result, the main reasons, correct data, ask a human | Refused with a reason · data disputed · under review by a human · opted out: the other way and its duration | California and Colorado from January 2027, Vietnam, UK, EU: who may refuse and who may appeal differs |
| Children | Age only as exact as needed; the most protective defaults; words for the youngest likely reader | Bracket received from the store · parent refuses or withdraws · child turns the limit age · adult taken for a child, with a way to contest | Limits of 13, 14, 15, 16 or 18; Vietnam: from 7 the child agrees too |
| One place for all choices | Every consent, permission, recipient and request with its state; a change works at once | Request received, in work, extended with a reason, done, refused with a way to complain | Deadlines, see the law page |
| Deleting | What goes, what stays, why, until when; no harder than signing up | Open order, balance or dispute · shared content · taken back within the grace period | Deadlines; duties to keep |
| Leak of data | What happened, which of your data, what we did, what you do now | Person cannot be reached · account locked · no evidence of misuse yet | Vietnam: 72 hours for location, biometric, bank and credit data |

## 4. Weigh it like a designer, not only like a lawyer
- **Does it fit the context?** People judge a flow of data by the setting it came from (Nissenbaum, contextual integrity). Data given to a doctor and shown in an advertisement surprises, whatever the notice says.
- **Notice at the right time, in the right channel, with a real choice** beats a complete text at sign-up (Schaub and others, "A Design Space for Effective Privacy Notices", 2015).
- **Fewer questions, better answers.** A second request for the same thing wears people down. Before adding a dialog, ask whether the data can go.
- **Measure understanding, not agreement.** Ask people afterwards what they allowed and how to undo it. A higher rate of yes is not a success by itself.

## 5. Hand over
A table: moment, market, what is shown (text ID), default, choices, what is stored as evidence, row in the law page, open question, who answers it. No row says "compliant".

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
Data-protection laws differ by market in consent, legitimate use, children's ages, opt-out signals and transfer rules. Every legal point is a risk for the privacy owner to confirm. The rows by market, with dates and sources: `references/law-and-standards.md`.

## Vocabulary
Personal data, purpose, consent, legitimate use, opt-out, data subject rights, retention, processor and controller, privacy notice.

## Applying it by type of work
- Research: add a data plan to every study (what is collected, where it is kept, when it is deleted).
- Strategy and prioritisation: privacy obligations are constraints, not backlog items to rank.
- Design of flows and screens: start with `references/design-by-market.md`.
- Design and IA: ask for data at the moment of need with the reason; privacy settings are findable in one place; refusing is as easy as accepting.
- Experiments and analytics: tracking for tests may itself need consent; never test a variant that makes refusal harder.

## What a specialist must still check
Lawful basis per purpose, transfer and retention rules, children's rules, impact assessment where required.

## In the report
Say that the privacy pack was applied through its domain brief and that the pack has no checks specific to the skill that was run.

---

## File: `references/law-and-standards.md`

# Law and standards: privacy

Starting points for searching. Every row is a risk for the privacy owner or counsel to confirm, never a finding of violation. Read only the rows for the target market: where the people are whose data is used, not where the company is. State of 31 December 2026. How to turn the rows into screens: `design-by-market.md`.

"Official" means a page of the regulator or lawmaker was read. "Text" means the text of the law on a law portal. "Secondary" means a law firm, a vendor or the press: confirm it in the text of the law first.

## What touches the interface
| Market | Rule and state | What it means for the design | Source |
|---|---|---|---|
| EU | GDPR and the ePrivacy rules on cookies apply unchanged. The "Digital Omnibus" on data is a proposal: the Council took its position on 21 October 2026, Parliament had not | Keep today's consent design. Do not design to the proposed browser signals or to fewer banners. PRV-COOK-01 to PRV-COOK-04, PRV-CNS-01 | Secondary: https://grc.radiatus.com/blog/gdpr-digital-omnibus-changes |
| EU | Deceptive design: guidelines 03/2022 of the data protection board, written for social media and useful for any interface | Six families to look for: overloading, skipping, stirring, obstructing, fickle, left in the dark. PRV-DP-01 | Official, title page only: https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-032022-deceptive-design-patterns-social-media_en |
| UK | Data (Use and Access) Act 2025, in force in steps; since 5 February 2026 cookies for statistics or for the look of a site need no consent when that is their only purpose | Tell people, and give a simple, free way to object that works at any time. Advertising cookies still need consent. PRV-COOK-01, PRV-COOK-04 | Secondary: https://cms.law/en/gbr/legal-updates/uk-data-protection-what-s-changed-what-s-next · https://www.womblebonddickinson.com/uk/insights/articles-and-briefings/new-exceptions-non-intrusive-cookies-icos-updated-guidance-has |
| UK | The same Act: complaints about data since 19 June 2026; services that children are likely to use consider their needs in the design | A way to complain, for example a form; acknowledged within 30 days; the outcome is told. PRV-RGT-03, PRV-CHD-01 | Official, without the dates: https://www.gov.uk/guidance/data-use-and-access-act-2025-data-protection-and-privacy-changes · Secondary, on the dates: the CMS page above |
| UK | The same Act: significant decisions made by a machine | The person is told, can make their case, contest it and reach a human. PRV-ADM-01, PRV-ADM-02 | Official: the gov.uk page above |
| US, states | No general federal law. About twenty states have one; Louisiana and Oklahoma start on 1 January 2027, Alabama on 1 May 2027. Louisiana and Alabama require the browser's opt-out signal to be honoured, Oklahoma does not | Decide per state or take the strictest for all: opt-in for sensitive data, opt-out of sale and targeted advertising, the signal recognised. PRV-RGT-02, PRV-GPC-01 | Secondary: https://www.hklaw.com/en/insights/publications/2026/12/time-for-a-tune-up-2027-privacy-and-ai-law-changes · https://www.afslaw.com/perspectives/privacy-counsel/new-year-new-rules-state-privacy-changes-taking-effect-2027 |
| US, California | CCPA regulations since 1 January 2026 | The two choices weigh the same in size, colour and steps. Closing the banner is not consent. The page shows that an opt-out, also one sent by the browser, was honoured. PRV-COOK-02, PRV-CNS-05, PRV-GPC-01 | Secondary: https://www.gtlaw.com/en/insights/2025/9/revised-and-new-ccpa-regulations-set-to-take-effect-on-jan-1-2026-summary-of-near-term-action-items |
| US, California | Automated technology that decides on lending, housing, education, work or health care: from 1 January 2027 | Before use, a notice with the specific purpose, how it works, how to opt out and what happens then, how to get access, and that nobody is punished for it. Opt-out through a form linked from the notice, without an account; or, as an exception, an appeal to a human who can overturn the result. No new request for consent for 12 months. PRV-ADM-02 | Secondary: https://docs.modulos.ai/frameworks/ccpa-admt/notice-opt-out-and-access · https://www.mayerbrown.com/en/insights/publications/2026/01/updates-to-the-ccpa-regulations-what-businesses-need-to-know-now-about-automated-decision-making-cybersecurity-audits-and-risk-assessments |
| US, California | From 1 January 2027: browsers carry an opt-out setting (AB 566); an update may not reset privacy settings without consent (AB 2561) | Expect many more opt-out signals. Settings survive an update and a new version of the app. PRV-GPC-01, PRV-SET-01 | Secondary: the two pages for the states above |
| US, Colorado | Automated decisions, a new law in place of the AI Act of 2024, from 1 January 2027 | Notice before use; after a refusal a plain account of the decision and of the part the system had, correction of wrong data, and review by a human as far as reasonable. PRV-ADM-02 | Secondary: https://www.hklaw.com/en/insights/publications/2026/05/colorado-governor-signs-sb-189 |
| US | Children: the amended COPPA rule has had to be met since 22 April 2026 | Consent of a parent for passing data to third parties is a choice of its own; limits on keeping data. PRV-CHD-01 | Secondary: https://www.hunton.com/privacy-and-cybersecurity-law-blog/coppa-rule-amendment-compliance-deadline-approaches |
| US, states | Age signals from the app store or the system: Texas in force while an appeal runs; California from 1 January 2027; Utah 6 May 2027; Louisiana 1 July 2027. Alabama's start on 1 January 2027 was reported as not enforced for now | The app asks for the signal at download and launch, does not ask for the birth date again, and has a state for each bracket (under 13, 13 to 15, 16 to 17, adult), for consent refused or withdrawn by a parent, and for no signal. PRV-AGE-01 | Secondary: https://www.wiley.law/alert-Key-Developments-With-State-App-Store-Accountability-Acts-as-Texas-Act-Takes-Effect · https://www.kelleydrye.com/viewpoints/blogs/ad-law-access/faq-digital-age-assurance-act-california-youth-safety-on-the-internet |
| Vietnam | Personal Data Protection Law 91/2025/QH15 and Decree 356/2025/ND-CP, since 1 January 2026: consent | One consent per purpose; never a condition for something it is not needed for; silence is not consent; no default "agree" and no wording that blurs yes and no. Sensitive data is named as sensitive when consent is asked. Who agreed, when and to what is stored. PRV-CNS-01, PRV-CNS-04, PRV-CNS-05 | Text: https://thuvienphapluat.vn/van-ban/EN/Bo-may-hanh-chinh/Law-91-2025-QH15-Personal-Data-Protection/665440/tieng-anh.aspx (Article 9) · https://hethongphapluat.com/nghi-dinh-356-2025-nd-cp-huong-dan-luat-bao-ve-du-lieu-ca-nhan.html (Articles 4 and 6) |
| Vietnam | The same Decree, Article 5: requests of the person | Acknowledged within 2 working days; then 10 days for access and correction, 15 to withdraw, restrict or object, 20 to delete; longer where a processor must act, one extension with a reason. The status of a request shows these dates. PRV-RGT-03 | Text: the Decree above |
| Vietnam | The same Law, Articles 28, 29 and 31: advertising, social networks, location | Tracking for advertising only with consent, and a way to refuse and to stop ads. Social networks: say at first use what is collected, offer to refuse cookies and "do not track", and never ask for a photo or video of an identity paper to verify an account. Location: tell people and give choices. PRV-TRK-01, PRV-COOK-02, PRV-ID-01, PRV-VIS-02 | Text: the Law above |
| Vietnam | The same Decree, Article 10: automated processing | Tell people that it is automated, how it works and what it does to them, and offer not to take part. PRV-ADM-02 | Text: the Decree above |
| Vietnam | Children: Article 24 of the Law; Decree 330/2026/ND-CP on fines, since 19 August 2026. The two are read differently | From the age of 7 the child agrees as well as the legal representative: by the Law for disclosing private life, in the Decree on fines perhaps for more. Design both steps and ask counsel where they are needed. PRV-CHD-01 | Text: the Law above · Secondary: https://www.ey.com/content/dam/ey-unified-site/ey-com/en-vn/technical/tax/documents/ey-en-decree-330-providing-sanctions-for-personal-data-protection.pdf |
| Vietnam | Leaks of location, biometric, bank or credit data | The people concerned are told within 72 hours; where they cannot be reached one by one, a notice in the app or on the site. The template exists beforehand. PRV-INC-01 | Text: the Decree above (Articles 8 and 29) |
| India | DPDP Act 2023 and Rules 2025: consent managers since November 2026, most duties from May 2027 | A notice that stands by itself and not behind a link; withdrawing as easy as agreeing; for children, consent of a parent that can be checked, no tracking and no targeted ads. PRV-NTC-01, PRV-CNS-03, PRV-CHD-01 | Secondary: https://chambers.com/articles/s-r-data-india-s-digital-personal-data-protection-regime-takes-effect |
| China | Companion and emotional AI services, since 15 July 2026 (see the legal pack for the notices) | Sensitive content of a conversation trains a model only with a separate consent. PRV-AI-02 | Secondary: https://www.lw.com/en/insights/2026/07/china-introduces-rules-for-ai-companion-and-emotional-interaction-services |
| China | Rules on the collection of personal data by apps: a draft of January 2026 | Not in force when checked; look up the state | Press: https://govt.chinadaily.com.cn/s/202601/12/WS6964aa0b498e368550339d24/draft-proposes-apps-get-clear-consent-for-data-usage.html |
| Australia | Automated decisions, since 10 December 2026 | The privacy policy says where systems, AI included, decide or help to decide on matters that affect people significantly. PRV-ADM-01 | Official: https://www.oaic.gov.au/news/media-centre/new-ai-transparency-rule-gives-australians-greater-control-over-their-data |
| Australia | Children's Online Privacy Code, registered 10 December 2026, applies from 10 December 2027 | Off by default what the service does not strictly need; consent of a parent under 15; the child is told when others see the location or a parent is watching; texts a child of 10 to 12 understands. PRV-CHD-01, PRV-SHR-02 | Secondary: https://captaincompliance.com/news/australia-childrens-online-privacy-code-registered-admt-transparency-commences/ |
| Japan | APPI as amended, published 17 July 2026; the main part starts by 17 July 2028 at the latest | Under 16, consent and notices go to the legal representative; notice before faces are captured unseen. Plan for it, no duty yet. PRV-CHD-01 | Secondary: https://www.aoshearman.com/en/insights/ao-shearman-on-data/amendments-to-the-act-on-the-protection-of-personal-information-promulgated |
| Indonesia | Personal Data Protection Law | After consent is withdrawn, processing stops within 72 hours: the switch has to reach every system. PRV-CNS-03 | Secondary: https://fpf.org/wp-content/uploads/2025/07/APAC-Consent-Issue-Brief-Comprehensive-Update.pdf |
| Saudi Arabia | PDPL; changes to its regulations were in consultation until 5 November 2026 | Marketing to people without an earlier relation needs consent; the sender is named and leaving is possible. PRV-CNS-03 | Secondary: https://www.clydeco.com/en/insights/2026/10/sdaia-publishes-draft-amendments-to-the-pdpl |
| UAE | Child Digital Safety Law, since 1 January 2026, with a year to comply | Under 13 only with the documented consent of a parent, who can withdraw it easily; high privacy by default; parental controls. PRV-CHD-01 | Secondary: https://www.lw.com/en/insights/uaes-child-digital-safety-law-what-every-digital-platform-and-isp-should-know |

## Dates ahead
| Date | What |
|---|---|
| 1 January 2027 | California: automated decisions, browser opt-out setting, settings that survive updates, age signals. Colorado: automated decisions. Louisiana and Oklahoma: privacy laws. UAE: end of the year to comply, unless extended |
| 1 May 2027 | Alabama: privacy law |
| May 2027 | India: most duties of the DPDP Act. Utah (6 May): age signals |
| 1 July 2027 | Louisiana: age signals |
| 10 December 2027 | Australia: Children's Online Privacy Code |
| by July 2028 | Japan: main part of the amended APPI |

## Named only: look up before use
- US: HIPAA (health), GLBA (finance), FERPA (education), VPPA (video), state biometric laws such as Illinois BIPA, state laws on consumer health data.
- China: PIPL (separate consent for sensitive data, sharing and transfer abroad), Data Security Law, rules on minors and on app permissions. South Korea: PIPA, amended in 2026. Brazil: LGPD, and the law on children online (rows in the legal pack). Canada: PIPEDA and Quebec's Law 25; a new federal bill, C-36, was tabled in June 2026.
- Singapore, Thailand, Malaysia, the Philippines: a data protection law each. UAE: the federal data protection law and the free-zone regimes. Vietnam: Cybersecurity Law 116/2025/QH15.
- Platform rules that act like law for apps: Apple's App Tracking Transparency, privacy labels and account deletion; Google Play's Data safety form and account deletion.
- Standards and guidance: ISO/IEC 27701, ISO 31700 (privacy by design for consumer goods and services), the EDPB guidelines on consent and on data protection by design, the UK Age Appropriate Design Code, the NIST Privacy Framework.

## Not checked, ask the specialist
Lawful basis per purpose, transfer abroad and where data is stored, impact assessments and filings, appointment of officers and representatives, retention periods, sector rules, and every market not named here.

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

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only. Turning them into a design for several markets: `references/design-by-market.md`.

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
| PRV-CNS-05 | Silence, closing a dialog, scrolling on or a default setting is not taken as a yes; who agreed, when, to which text and to which purpose can be shown later | C |
| PRV-TRK-01 | Tracking for advertising or cross-app profiling starts only after the choice the platform and the law require, and the pre-prompt does not mislead | C |
| PRV-TRK-02 | Analytics and crash reporting are disclosed, limited to what is needed, and can be turned off where the law gives that right | M |
| PRV-TRK-03 | Session recording, heatmaps and screen capture tools mask typed input, payment and identity fields and any screen with sensitive content by default; masking is checked in the recording, not assumed from configuration | C |
| PRV-RGT-01 | Access, correction, export, deletion and objection are available from one "your data" area, with status and expected time for each request | M |
| PRV-RGT-02 | Opt-out of sale, sharing and targeted advertising is offered where state law requires it, and a universal opt-out signal is honoured and shown as honoured | C (US) |
| PRV-RGT-03 | A request about personal data shows its status and the date by which it will be answered; the export arrives in a format a person can open, with an explanation of each part | M |
| PRV-HUB-01 | One privacy area shows every choice the user has made with its current state (permissions, consents, sharing, marketing), and a change takes effect at once and is confirmed | M |
| PRV-SET-01 | Privacy choices survive an update, a new sign-in and a new device; a changed default does not overwrite a choice already made | C |
| PRV-SHR-01 | Each sharing with another person, app or company shows who receives what before it happens, and can be reviewed and revoked later | C |
| PRV-SHR-02 | Defaults are private: profiles, activity, location and contact discovery are off or limited until the user chooses | C |
| PRV-VIS-01 | Personal data is not exposed to bystanders or other apps: notification previews, lock screen, app switcher, clipboard, screenshots of sensitive screens | M |
| PRV-VIS-02 | Location, camera, microphone and contact access is indicated while in use; background or "always" access is asked for only when a feature the user turned on needs it, and says why | M |
| PRV-INC-01 | A notice about a security incident says in plain words what happened, which of the person's data was involved, what the organisation has done and what the person should do, with a route to help; the template exists before it is needed | M |
| PRV-CHD-01 | Where children are likely users: age is established in a way that fits the risk, parental consent is obtained where required, defaults are the most protective, and there is no profiling or nudging for more data | C |
| PRV-AGE-01 | Where the store or the system gives an age signal, the app uses it, does not ask for the birth date again, keeps no more of it than needed, and has a state for each bracket, for a parent's refusal and for no signal | M |
| PRV-ID-01 | A photo or video of an identity document is asked for only where a law or the risk requires it, with the reason and a less revealing alternative; never to verify a social network account in Vietnam | M (C in Vietnam) |
| PRV-ADM-01 | A decision made by an algorithm about the person (eligibility, price, ranking, moderation) is disclosed, with the main factors and a way to contest or reach a human | M |
| PRV-ADM-02 | Before a system decides, or helps to decide, on money, work, housing, education or health, the person is told the specific purpose and how it works; there is a way to opt out or to have a human review the result; a refusal gives the main reasons and a way to correct wrong data | C |
| PRV-AI-02 | For AI features: the user is told what content is sent to a model, whether it is used for training, and how to opt out or delete it | C |
| PRV-RET-03 | Retention is stated in plain terms, and inactive accounts and old data are deleted as stated | m |
| PRV-DP-01 | No privacy dark patterns: confirm-shaming, hidden refusal, repeated nagging after a no, misleading toggles, a longer path to protect privacy than to give it up | C |

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only. Turning them into a design for several markets: `references/design-by-market.md`.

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
| Settings, account deletion | groups RGT, SET, RET, PRIV-04 |
| Identity check | group ID |
| Children or teens, age signals | groups CHD, AGE |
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
- Regional variants: which markets see which version of the flow; for each variant the row in `law-and-standards.md`, the date from which it holds, and who confirmed it. The form is in part 5 of `design-by-market.md`.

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
- Before a decision by a system: what it decides, what it looks at, and how to refuse or reach a human. "To improve our service" is not a purpose.
- An opt-out that was honoured is confirmed in words: "Opt-out request honored" in California, also when the browser sent it.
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

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only. Turning them into a design for several markets: `references/design-by-market.md`.

---

## File: `references/xnm-web-audit.md`

# Web Audit: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Any website or web app that sets cookies or similar technologies, collects personal data through forms and accounts, or embeds third-party content.

## Checks
The app pack's groups MIN, NTC, CNS, RGT, SET, SHR, CHD, AGE, ID, ADM, AI, RET and DP apply to web with the same codes. Web adds:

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

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only. Turning them into a design for several markets: `references/design-by-market.md`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
