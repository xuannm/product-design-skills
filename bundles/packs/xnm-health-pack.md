# xnm-health-pack

> Health industry pack: what patient apps, telehealth, records, medication and wellness products add to each general skill. Design checks only, no medical advice. Loaded on top of a general skill when the request says --health. Not a skill to run alone.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Health pack

The general skills of this library are written for any industry. This pack holds what health adds to them: health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). It is not a skill to run on its own. Scope is global: where law differs by market, the files name the regulators and laws of the US, EU, UK, China, India, Vietnam and the Gulf as starting points.

## How to use it
1. Run the general skill the task calls for.
2. Open the file in this pack named after that skill (table below); if there is none, open `references/domain-brief.md` and apply it on top of the skill: extra inputs to ask for, extra checks and codes, vocabulary, law. Where the skill and the pack differ, the stricter one applies. Codes: a bare skill code in a pack file (`ACT-01`) is that same check in this field's wording, and replaces the skill's wording and level. A code with this pack's tag (`HLTH-PAY-01`) is the pack's own check and adds to the skill. Report each problem once. When two packs, or a pack and the skill, describe the same problem under different codes, report it once, cite every code, and keep the strictest level.
3. Markets and law: `references/law-and-standards.md`. Published research behind the checks: `references/xnm-design-benchmark-research.md`. Open them only when the task touches them.
4. In the report, state that the health pack was applied.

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

# Domain brief: health pack

This file is the pack's fallback. A general skill that has no file of its own in this pack (for example an interview guide, a roadmap, an ideation session, an information architecture) reads this brief and applies it. Scope: health and care products: patient apps, telehealth, wellness, clinical tools.

## People and roles
Patient with a new diagnosis, person with a long-term condition, carer or parent acting for someone, older adult, person in distress, clinician, administrative staff, pharmacist.

## Contexts and moments that matter
Use when unwell, anxious, in pain or tired; in a clinic under time pressure; shared devices; low health literacy; decisions with consequences for health.

## Sensitive data
Health data is a special category almost everywhere: conditions, medication, results, mental and reproductive health, genetic data. A notification or an email subject can disclose a condition.

## Doing research in this field
Ethics review may be required before research with patients; check first. Informed consent, the right to stop, and a plan for distress are mandatory. Never ask for real records on a recording; never give or imply medical advice in a session. Recruit through appropriate channels, and include carers and people with low literacy.

## Law and regulation (risks to confirm, never findings)
Health-data protection, software that counts as a medical device, clinical safety processes, health claims, accessibility duties of providers. The rows by market, with dates and sources: `references/law-and-standards.md`.

## Vocabulary
Patient or person receiving care, carer, clinician, dose, reference range, triage, appointment, prescription, consent, record.

## Applying it by type of work
- Research: separate what people say they do from what they do with treatment; diary methods suit long-term conditions.
- Strategy and prioritisation: clinical safety items are never traded against convenience; a clinical owner signs off. An AI feature is judged by what people do with it, not by how the model scores alone.
- Design and IA: plain language, one decision at a time, units and dates always shown, an urgent-help route always reachable.
- Experiments and persuasion: never test a variant that changes clinical content or nudges a health decision without clinical and ethical approval.

## What a specialist must still check
Clinical safety review, medical-device classification, health-data protection, readability for the target population. This pack gives design checks only and no medical advice.

## In the report
Say that the health pack was applied through its domain brief and that the pack has no checks specific to the skill that was run.

---

## File: `references/law-and-standards.md`

# Law and standards for health products

Starting points for searching. Every row is a risk for the regulatory, privacy and clinical safety owners to confirm, never a finding of violation. Read only the rows for the target market. State of 30 December 2026.

"Official" means a page of the regulator or lawmaker was read. "Secondary" means a law firm, a journal or the press: confirm it in the text of the law first.

**First question for every product:** is the software a medical device in the target market? If it diagnoses, treats, monitors or drives clinical decisions it may be, and then the device rules govern design, usability evidence and every later change. The stated purpose and what the function really does decide, not the word "wellness" in the store listing.

## What touches the interface
| Market | Rule and state | What it means for the design | Source |
|---|---|---|---|
| EU | AI Act after the change of July 2026: people are told they deal with an AI since 2 August 2026; duties for AI inside medical devices from 2 August 2028 | The label is due now. HLTH-AI-01 | Secondary: https://www.cosmhq.com/resources-posts/eu-ai-act-digital-omnibus-new-timeline-medical-devices |
| EU | European Health Data Space, Regulation (EU) 2025/327, applies in stages: implementing acts by March 2027, patient summaries and prescriptions March 2029, images, laboratory results and discharge reports March 2031 | People can read their data at once and free of charge, add to it, ask for corrections, restrict which professionals see it, see who looked, and opt out of further use. When a person hides something, decide with the clinical safety owner what the clinician is told. HLTH-PHI-02, HLTH-PHI-05 | Official: https://health.ec.europa.eu/ehealth-digital-health-and-care/european-health-data-space-regulation-ehds_en |
| US | FDA guidance of January 2026 on decision support and general wellness | The exemption for decision support is about tools for clinicians; functions for patients are judged by other device policies. A wellness product may suggest seeing a professional, without naming a disease, calling a value abnormal or advising treatment. Alert texts and colours can turn a wellness function into a device: show them to the regulatory owner. HLTH-SAFE-02 | Secondary: https://www.dlapiper.com/en/insights/publications/2026/01/fda-updates-its-clinical-decision-support-and-general-wellness-guidances-key-points |
| US | FDA safety notice of February 2025 on phone alerts of diabetes devices | Alerts were missed through phone settings, focus modes, headphones and system updates. HLTH-DEV-02 | Official: https://www.fda.gov/medical-devices/safety-communications/fda-alerts-patients-regularly-check-diabetes-related-smartphone-device-alert-settings-especially |
| US | Section 504 rule of HHS: WCAG 2.1 AA for web and apps of recipients of HHS funding, by 11 May 2027 (15 or more employees) and 10 May 2028 (smaller) | HLTH-A11Y-12 | Official: https://www.federalregister.gov/documents/2026/05/11/2026-09266/extension-of-compliance-dates-for-nondiscrimination-on-the-basis-of-disability-accessibility-of-web |
| US | Information blocking (21st Century Cures Act): changes proposed in 2026 stayed open when a first part became final in October 2026 | Delaying results on purpose needs a legal ground. Look up the present exceptions before designing a hold. HLTH-RES-01, HLTH-RES-03 | Official: https://www.hhs.gov/press-room/hhs-finalizes-hti-5-deregulatory-rule.html |
| UK | NHS clinical risk standards DCB0129 (maker) and DCB0160 (user organisation): under review, consultation closed 11 September 2026, result not seen | Ask for the hazard log and link findings to it | Official: https://www.engage.england.nhs.uk/patient-safety/national-review-of-clinical-risk-management-standa/ |
| UK | MHRA guidance on digital mental health technology, updated 29 July 2026 | Purpose and function together decide whether it is a device. HLTH-SAFE-02, HLTH-BEH-02 | Official: https://www.gov.uk/government/publications/digital-mental-health-technology-qualification-and-classification |
| Vietnam | Law on Medical Examination and Treatment 15/2023/QH15 | People may read and copy their record and ask for a summary; an electronic record counts like a paper one; care at a distance is defined in the law. HLTH-PHI-02, HLTH-TELE-01 | Official text: https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/12/214-vbhn-vpqh.signed.pdf |
| Vietnam | Personal Data Protection Law 91/2025/QH15, since 1 January 2026 | Consent for health data; passing it to an insurer or another provider needs the person's written request; from the age of 7 the child agrees together with the representative. HLTH-PHI-01, HLTH-PHI-04 | Secondary: https://luatvietan.vn/bao-ve-du-lieu-benh-nhan-tai-phong-kham-va-co-so-y-te.html |
| India | DPDP Act: most duties from May 2027; exceptions exist for care of children | Consent in plain words, as easy to withdraw as to give. HLTH-PHI-01 | Secondary: https://www.mondaq.com/india/data-protection/1708434/operationalising-indias-data-protection-regime-analysing-the-newly-notified-dpdp-rules-2025 |

## Named only: look up before use
- US: HIPAA and HITECH for covered entities and their associates; the FTC Health Breach Notification Rule and state laws (for example Washington's My Health My Data Act) for consumer apps outside HIPAA; ADA; COPPA.
- EU: GDPR, Article 9; Medical Device Regulation (EU) 2017/745, with a revision under negotiation; European Accessibility Act; ePrivacy. UK: UK GDPR; MHRA rules for software; the NHS service manual.
- China: PIPL; rules on internet diagnosis and treatment and on medical data. India: Ayushman Bharat Digital Mission standards; Telemedicine Practice Guidelines. Gulf: health data and telehealth rules of each state.
- Standards: IEC 62366-1 (usability engineering), ISO 14971 (risk management), IEC 62304 (software life cycle), HL7 FHIR, WCAG.

## Not checked, ask the specialist
Age of consent and what a parent may see (differs by country, state and kind of care), licences for care across borders, advertising of medicines, electronic prescriptions, and every market not named here.

---

## File: `references/xnm-abnormal-case-finder.md`

# Abnormal Case Finder: health pack

Additions for health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Situation dimensions: health values
| Dimension | Examples of abnormal values |
|---|---|
| V1 Product state | Record system or lab feed down; result preliminary then amended; appointment cancelled by the clinic; prescription expired; device or sensor disconnected or uncalibrated |
| V5 User / profile | Carer acting for a patient; child turning the age of consent; shared family device; patient lacking capacity; deceased patient; two patients with the same name; clinician covering for another |
| V6 Data | Missing unit; value out of plausible range; duplicate entries; conflicting data from two sources; a result with no reference range; very long medication list; free text containing an urgent message |
| V7 Time | Missed dose; reminder across time zones or daylight saving; appointment in another time zone; result arriving at night or before the clinician has seen it; session timeout mid-form |
| V8 Concurrency | Patient and carer editing at once; clinician updates the record while the patient reads it; double booking |
| V10 Language & region | Units differ by country; care rights and consent age differ; interpreter needed; service not available in the user's region |
| V11 Display environment | Largest text size; screen reader; high contrast; a bright clinic or a dark bedroom; a cracked or small phone |
| V12 Input | Tremor, pain, one hand, gloves; voice input in a shared room |
| V13 Safety & security | User reports chest pain, self-harm or abuse in a free-text field; someone else has the user's phone; coerced access; lost device with records cached |
| V14 Care | No slots available; referral rejected; medicine out of stock; cost not covered; test not done; follow-up never booked |

## Hard cases
Walk these through when the product has the function. What the person is told about health in each case comes from the clinical owner; the design makes sure that there is an answer.

| Case | Why it is hard | What the design must answer |
|---|---|---|
| A serious result arrives on Friday night | The person sees it alone, the clinic is closed | Was a choice offered beforehand; has anybody reviewed it; whom to reach now, and when somebody will call |
| A value just outside the range | Red and "abnormal" cause alarm; "fine" may be wrong | Distance from the range, the last values, a next step approved by a clinician, not only a colour |
| A result is corrected later | The person has already acted on the first one | What changed, since when, who has been told; the old value stays visible as replaced |
| The alarm did not sound | Focus mode, headphones, an update, an empty battery; person and carer each believe the other knows | Who is told next, how a lost connection differs from "all is well" |
| Two clinicians changed one medicine | List, pharmacy and reminder say different things | Which entry counts, since when, whom to ask before the next dose |
| Unit differs from the device or the country | mg/dL and mmol/L look plausible in the wrong field | Unit beside every value, a question about the implausible one, no silent conversion |
| A child reaches the age of consent | Parents lose sight of bookings; earlier entries may be private | What changes on which day for each, what moves over, what stays hidden |
| The carer is the one to be afraid of | Shared phone, shared password, messages read by another | Quiet ways to limit access, neutral notices, a safe contact |
| Free text says "I do not want to live" | The form is read on Monday | What appears at once, which number for this place, who reads it and when, and that this is said before writing |
| Two people with the same name or birth date | A search result looks right | A second feature to tell them apart, again before an order or a message |
| The AI answers with confidence, in another language or for another country | Wrong number, medicine unknown here | Place asked for, limits stated, a person reachable |
| A person dies | Reminders and invitations go on to the family | One place to report it, what stops at once, who may still see the record |

## Pairs that are often forgotten
Start and stop a medicine · give access and withdraw it · book and cancel · consent and withdraw · result and correction · alarm and all-clear · referral sent and referral refused · connect a device and replace it.

---

## File: `references/xnm-accessibility-review.md`

# Accessibility review: health pack

Additions for health and care products: patient apps, telehealth, wellness, clinical tools. Apply them on top of the skill; where the two differ, the stricter one applies. Every code here carries this pack's tag (`HLTH-`) and is the pack's own check: it adds to the skill's checks and never replaces one. Legal points are risks to confirm, never findings of violation.

## Added checks
| Code | Check | Level |
|---|---|---|
| HLTH-AX-01 | The target may be higher than level AA where the population includes many older or disabled people; set it with the provider. | M |
| HLTH-AX-02 | Results, doses and units are read in a meaningful order and never conveyed by colour alone. | M |
| HLTH-AX-03 | Reading level suits the general public; medical terms are explained on first use. | M |
| HLTH-AX-04 | Session timeouts protect privacy but warn, extend, and keep entered data. | M |
| HLTH-AX-05 | Video visits have captions and a route for people who cannot use audio or video. | M |

Levels are a starting point: raise to C where the problem blocks a task for some users.

---

## File: `references/xnm-cognitive-walkthrough-goms.md`

# Cognitive Walkthrough & GOMS: health pack

Additions for health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Personas for the walkthrough: a person who is unwell, anxious or in pain; an older person with low vision; a carer in a hurry; a clinician interrupted mid-task.
- Speed is not the first goal: mark the steps that prevent a wrong-patient or wrong-dose error and do not propose removing them.
- Question 2 and 3 with the text enlarged and with a screen reader: can the control still be found and understood?
- Memory load: the user should never have to remember a value, a date or an instruction from one screen to act on another.

---

## File: `references/xnm-design-benchmark-research.md`

# Design Benchmark Research: health pack

Additions for health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Targets
National or regional patient portals; the patient apps of large provider groups; telehealth services; pharmacy apps; condition-management apps with regulatory clearance; leading wellness apps for interaction patterns. Health systems differ by country (single payer, insurance-based, out-of-pocket), so compare within a market before comparing across.

## What published research supports
Use these as reasons to look, not as rules, and say how far they reach.

| Finding | Reach | Source |
|---|---|---|
| 95.7% wanted to see their results at once, even before the clinician. More worry was reported by 16.5% of those with an abnormal result, 5.0% with a normal one: offer choice and context, not a general delay. HLTH-RES-03 | 8,139 portal users at four US centres; 18.8% answered | https://pmc.ncbi.nlm.nih.gov/articles/PMC10028486/ |
| A second mark on the scale, "many doctors are not concerned until here", lowered the wish for urgent care for values just outside the range (35% against 48 to 58% for a liver value), but not for every test. HLTH-RES-02 | 1,618 US adults, invented results. The mark needs a clinical owner | https://www.jmir.org/2018/3/e98/ |
| A language model alone named the condition in 94.9% of cases; people using it did so in fewer than 34.5%, no better than those without it. Test the person with the AI, never the model alone. HLTH-AI-01 | 1,298 UK adults, invented cases | https://pmc.ncbi.nlm.nih.gov/articles/PMC12920132/ |
| Symptom checkers put the right diagnosis first in 19 to 38% and gave the right urgency in 49 to 90%. HLTH-INFO-02 | Review of 10 studies, 2022 | https://pmc.ncbi.nlm.nih.gov/articles/PMC9385087 |
| Of 46 insulin calculators, 91% did not check the input, 59% calculated with values missing, 67% could give a wrong dose. HLTH-SAFE-08 | App stores in 2015; the apps have changed, the errors to look for have not | https://pmc.ncbi.nlm.nih.gov/articles/PMC4433091 |
| 68% of hospitals offered a carer's account for adults, but in 45% of those asked, staff advised sharing the password; 19% let the patient limit what the carer sees. HLTH-PHI-05 | 102 US hospitals, 2018 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7199170 |
| Orders for the wrong patient were fewer where the record showed a photo: 133 against 186 per 100,000. HLTH-SAFE-05 | 2.56 million orders in one US emergency setting; a link, not proof of cause | https://pmc.ncbi.nlm.nih.gov/articles/PMC7658731 |
| 98.6% of US hospital home pages sent data to third parties. HLTH-TRK-01 | About 3,750 home pages, 2021 | https://www.healthcaredive.com/news/study-finds-ubiquitous-third-party-tracking-on-hospital-websites-comprom/646744/ |

## Sources
Store listings and release notes; public help pages; regulator databases of cleared or certified digital health products; published usability and clinical evaluation papers; national design systems for health services (for example the NHS service manual); pattern libraries. Most screens sit behind patient identity: say what could not be seen, and never use real patient accounts to capture screens.

## Extra profiling criteria
Identity proofing and sign-in; proxy and carer access; booking and rebooking; presentation of results and records; medication and reminders; messaging with clinicians and expected reply times; telehealth set-up; consent and data-sharing controls; accessibility and reading level; language support; how urgent situations are handled.

## Technical constraints
Integration with the record system and its data model (FHIR resources, coding systems); identity services; latency of results; device and sensor accuracy; offline use in clinics; audit logging; medical device change control if applicable.

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only.

---

## File: `references/xnm-design-build-parity.md`

# Design–Build Parity: health pack

Additions for health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Use synthetic patient data only; never capture or share a real record.
- PAR-02: a wrong unit, value format, drug name or safety text in the build is C and goes to the clinical safety owner.
- Compare at the largest text size and with a screen reader on the key flows.
- If the product is a medical device, a difference from the approved design may need change control; flag it rather than accept it.

---

## File: `references/xnm-design-critique-session.md`

# Design Critique Session: health pack

Additions for health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Have a clinician or clinical safety officer in the session, or record that none was present.
- Goals name the patient group, their condition and state of mind, the care setting, and the clinical risk of the flow.
- A hazard raised in the session is logged for the clinical safety process, not left in the critique notes.
- Ranking: patient safety, then privacy and dignity, then access for all, then efficiency.

---

## File: `references/xnm-design-system-lint.md`

# Design System Lint: health pack

Additions for health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| DS-06 | Contrast and text size targets are set above the minimum for patient-facing text; critical values are legible at arm's length | M |
| HLTH-DS-02 | Components exist for value-with-unit, result with range, medication row, appointment card, alert by clinical severity, and patient banner | M |
| HLTH-DS-01 | Severity colours for clinical alerts are tokens, paired with icon and text, and never reuse marketing accent colours | M |
| DS-11 | Clinical symbols and abbreviations follow the organisation's approved list; error-prone abbreviations are not used | M |

---

## File: `references/xnm-heuristic-evaluation.md`

# Heuristic Evaluation: health pack

Additions for health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Set A: check questions for health
| # | Check question |
|---|---|
| N1 | Is it clear whether a booking, a prescription request or a message has been received and by whom? Is a result final or preliminary? |
| N2 | Are clinical terms, units and ranges explained in words a patient uses? |
| N5 | Are wrong-patient, wrong-dose and wrong-unit errors designed out? Is a dangerous value challenged before it is saved? |
| N9 | Does an error say what to do about the user's care now, not only about the software? |
| N10 | Is help available from a person, and is the urgent route always visible? |

## Set D: health-specific heuristics
| # | Heuristic |
|---|---|
| D1 | Safety before convenience: a step that prevents harm is never removed to save time |
| D2 | Right patient, right data: identity and context are visible wherever data is read or entered |
| D3 | Calm and plain: language does not alarm, blame or talk down |
| D4 | Dignity and privacy: nothing reveals a condition to a bystander |
| D5 | Works on a bad day: usable when the person is ill, tired, in pain or frightened |
| D6 | Knows its limits: the product says when to stop using it and call a professional |
| D7 | Carers count: someone helping the patient can act without pretending to be them |

## Severity
Any problem that could lead to a wrong clinical action, a missed urgent need or exposure of health data is level 4. Report it to the clinical safety owner as well as the design team.

---

## File: `references/xnm-mobile-app-audit.md`

# Mobile App Audit: health pack

Additions for health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Patient apps (booking, records, results, prescriptions, telehealth), condition and medication management, wellness and fitness, insurer and pharmacy apps, clinician-facing mobile tools. The pack gives design checks only: it does not give medical advice and does not judge clinical content.

## Inputs to ask for
- Whether the product is, or contains, a medical device in the target markets, and its risk class.
- Who uses it: patient, carer, clinician, administrator; whether a clinician reviews what the patient sees.
- Which data is health data, where it comes from, who it is shared with.
- The clinical safety owner and the hazard log, if there is one.

## Checks
| Code | Check | Level |
|---|---|---|
| HLTH-SAFE-01 | An urgent-help route (emergency number, crisis line) is reachable from any screen where a user may report severe symptoms or distress | C |
| HLTH-SAFE-02 | The product states what it is not: no diagnosis or treatment claim beyond what it is cleared or intended for | C |
| HLTH-SAFE-03 | Any value that drives a health decision (dose, reading, result) shows its unit, date and time, source, and reference range where one exists | C |
| HLTH-SAFE-04 | Entry of clinical values blocks impossible values, warns on implausible ones and never converts units silently | C |
| HLTH-SAFE-05 | The patient whose data is shown is identified on every screen in a multi-profile or carer account | C |
| HLTH-SAFE-06 | Decimal values are written so they cannot be misread: a leading zero before a decimal point, no trailing zero, the unit written out where an abbreviation is easily confused (micrograms, units), and a different unit system (mmol/L and mg/dL) never mixed on one screen | C |
| HLTH-SAFE-07 | Free-text allergies, conditions and medicines entered by the user are shown back for confirmation, and the product never silently maps them to a coded term the user did not choose | M |
| HLTH-SAFE-08 | A calculator that leads to a dose or a risk does not calculate with a missing or impossible value, shows the inputs it used beside the result, and names the formula and its source | C |
| HLTH-SAFE-09 | Emergency numbers and crisis lines fit the place where the person is now, not the language of the app; if the place is not known, the product says so and lets the person choose | C |
| HLTH-MED-01 | Medication shows name, strength, form, dose, route, frequency and duration as separate, unabbreviated items | C |
| HLTH-MED-02 | Reminders say what happens to a missed dose only if a clinician-approved rule exists; otherwise they refer to the prescriber | C |
| HLTH-MED-03 | A changed medicine or dose shows what changed, since when and who changed it; the old entry is marked as stopped, and its reminders end | C |
| HLTH-RES-01 | A test result has plain-language context and a next step, and the product follows the organisation's policy on releasing sensitive results | M |
| HLTH-RES-02 | A result shows its reference range and whether the range fits the person (age, sex, pregnancy) where the source system provides that; a trend chart marks the range, uses a consistent scale and does not join points across a change of method or unit | M |
| HLTH-RES-03 | Where results can arrive before a clinician has seen them, the person chooses beforehand whether and when to be told, sees whether somebody has reviewed the result, and finds whom to ask; a corrected result says that it replaces an earlier one and what changed | M |
| HLTH-DEV-01 | Readings from a connected device show the time of the reading, the device it came from and whether it was measured or typed in; a gap in data, a failed sync and a low sensor battery are shown as such, never as a normal value | C |
| HLTH-DEV-02 | Where a missed alert can do harm, the app checks the phone's settings (notifications, focus mode, volume, headphones, battery saving), offers a test alarm, and warns in plain words when alerts will not come through, again after a system update | C |
| HLTH-APPT-01 | Booking shows location or video, clinician, duration, cost or coverage, and how to cancel or rebook; reminders work without opening the app | M |
| HLTH-APPT-02 | Preparation that affects safety or the validity of a test (fasting, stopping a medicine, bringing someone) is part of the confirmation and the reminder, not a link to a document | M |
| HLTH-OFF-01 | What a person may need with no connection is available offline once loaded: the medication list, the care or emergency plan, appointment details and the clinic contact | M |
| HLTH-TELE-01 | A video visit has a device check, a waiting state with expected time, a fallback to phone, and privacy guidance | M |
| HLTH-PHI-01 | Health data is collected only with a stated purpose; each sharing (clinician, insurer, research, advertising) has its own explicit choice, off by default for anything beyond care | C |
| HLTH-PHI-02 | The user can see, download and correct their record, and see who accessed it where the system records that | M |
| HLTH-PHI-03 | Notifications and lock-screen text never reveal a condition, medication or clinic name by default | C |
| HLTH-PHI-04 | Shared-device and carer access: quick lock, timeout, delegated access with scope and revocation | M |
| HLTH-PHI-05 | A carer has an own access, never the patient's password. The patient, where able, chooses what the carer sees; sensitive areas can be left out; the change at the age of consent is announced to both before it happens | C |
| HLTH-ACC-01 | Text scaling, contrast, screen reader labels and large targets are treated as core: users include older, ill, stressed and low-vision people | C |
| HLTH-ACC-02 | Reading level suits the general public; medical terms are explained on first use | M |
| HLTH-BEH-01 | Tracking and goal features avoid harmful comparison, shaming and streak pressure, above all for weight, eating, mood and reproductive health | M |
| HLTH-BEH-02 | Content and tracking for eating, weight, mood and self-harm follow a clinical content policy: no calorie or weight targets by default for those at risk, crisis wording reviewed by clinicians, and a route to a person at every point | C |
| HLTH-AI-01 | Output generated by AI is labelled, states its limits, cites its basis where possible and routes to a clinician for anything clinical | C |
| CONS-01 | Units, reference ranges and terminology match the clinician-facing system that holds the record | M |

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only.

---

## File: `references/xnm-persona-jtbd.md`

# Persona & JTBD: health pack

Additions for health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Starting personas (provisional; verify with research in the care setting)
| Code | Group | Points to watch |
|---|---|---|
| P1 | Person with a long-term condition | Daily routines, fatigue with tracking, wants control and trends |
| P2 | Person newly diagnosed or awaiting results | Anxiety, information overload, needs plain language and a next step |
| P3 | Occasional patient | Rare use, forgets sign-in, wants booking and results quickly |
| P4 | Carer of a child, a parent or a partner | Acts for another person, juggles several profiles and appointments |
| P5 | Older adult with several conditions | Many medicines and appointments, low vision or dexterity, may share a device |
| P6 | Person with low health literacy or a different first language | Needs simple words, pictures, translation |
| P7 | Person with a disability | Assistive technology is the default, not the exception |
| P8 | Person seeking sensitive care | Mental, sexual or reproductive health; privacy is the first need |
| P9 | Clinician | Time pressure, interruptions, alert fatigue, accountability |
| P10 | Administrative staff | Scheduling, billing, high volume, error recovery |

## Job story example
"When my test result arrives before I can speak to my doctor, I want to understand what it means and what happens next, so that I am not left frightened and guessing."

## Journey map
Stages: notice a need / find care and book / prepare / the visit / results and treatment / manage at home / follow-up. Mark the handovers between app, clinic, pharmacy and insurer.

---

## File: `references/xnm-persuasive-design-review.md`

# Persuasive design review: health pack

Additions for health and care products: patient apps, telehealth, wellness, clinical tools. Apply them on top of the skill; where the two differ, the stricter one applies. Every code here carries this pack's tag (`HLTH-`) and is the pack's own check: it adds to the skill's checks and never replaces one. Legal points are risks to confirm, never findings of violation.

## Added checks
| Code | Check | Level |
|---|---|---|
| HLTH-PD-01 | No fear-based messaging, and no streak pressure, around treatment, symptoms or body measures. | M |
| HLTH-PD-02 | Health claims are within what the product is cleared or intended for. | M |
| HLTH-PD-03 | Nudges on a health decision have clinical and ethical approval. | M |
| HLTH-PD-04 | Sharing data with insurers, employers or advertisers is never a default and never a condition of care. | M |
| HLTH-PD-05 | Paid upgrades are not offered at a moment of distress. | M |

Levels are a starting point: raise to C where the claim is false, the exit is blocked, or the person is in a vulnerable situation.

---

## File: `references/xnm-review-orchestrator.md`

# Review Orchestrator: health pack

Additions for health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Channels
Patient app · patient portal on the web · clinician-facing tools · kiosks and check-in screens · messages and letters.

## Chains
- Every chain starts by asking whether the product is a medical device; if so, findings feed the usability engineering file.
- Fixing the flow: `xnm-abnormal-case-finder` and `xnm-use-case-writer` with this pack before any audit.
- Finishing the UI: accessibility checks are mandatory, not optional.

## Topics triggered by what the inventory finds
| Seen in the design | Add |
|---|---|
| Values, doses, results | groups SAFE, MED, RES · `xnm-ui-pixel-qa` · `xnm-translation-check` |
| Booking and telehealth | groups APPT, TELE |
| Records, sharing, consent | group PHI · `xnm-writing-review` for consent text |
| Symptom checker, AI assistant | groups SAFE, AI, INFO |
| Carer or family access | HLTH-SAFE-05, HLTH-PHI-04 · `xnm-persona-jtbd` |

## Merge order
Patient safety, then privacy of health data, then accessibility and legal, then task blockers.

---

## File: `references/xnm-review-publisher.md`

# Review Publisher: health pack

Additions for health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Jira labels: `clinical-safety`, `privacy`, `accessibility`. A finding with clinical risk also goes to the hazard log through its owner.
- Stakeholder summary: patient safety first, then health-data privacy, then accessibility and legal, then the rest.
- Captures contain synthetic data only; check before publishing.

---

## File: `references/xnm-rtl-ltr-bidi-review.md`

# RTL / LTR / Bidi Review: health pack

Additions for health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Must not mirror
- Anatomical diagrams, body maps, left/right markers on images and scans: left and right refer to the patient's body.
- Clinical charts and timelines with a time axis: confirm direction with clinical staff.
- Doses, readings and units ("5 mg", "120/80"): the number and its unit stay together and LTR.

## Checks
| Code | Addition | Level |
|---|---|---|
| BIDI-02 | A body diagram or a left/right clinical label is mirrored | C |
| BIDI-04 | A dose or reading is split across lines or reordered in a mixed-direction string | C |

---

## File: `references/xnm-spec-traceability.md`

# Spec Traceability: health pack

Additions for health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Add a column for the hazard ID and the risk control: every risk control in the hazard log traces to a requirement and to a screen; one with no screen is C.
- Trace each consent and each data-sharing purpose to its screen and its stored evidence.
- TRACE-06: the state list adds record unavailable, value out of range, urgent symptoms, identity not verified, proxy access, consent withdrawn.
- Keep the matrix as evidence for the usability engineering file if the product is a medical device.

---

## File: `references/xnm-spec-writer.md`

# Spec Writer: health pack

Additions for health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Sections to add
- Intended use and whether the function is part of a medical device; link to the hazard log and the risk controls each requirement implements.
- Clinical data: for each value, the unit, precision, valid and plausible ranges, coding system, source system, and how staleness is shown.
- Identity and access: patient, proxy, clinician and admin roles; what each sees; break-glass access if any.
- Consent and sharing: each purpose, its default, the evidence stored, and withdrawal.
- Audit: who viewed and changed what, and what the patient can see of it.
- Downtime: what the user sees when the record system is unavailable, and what must still work.
- Accessibility requirements as acceptance criteria, with the conformance level the market's law sets.

## Rules
- No requirement leaves a clinical rule (a threshold, a dose advice, a triage outcome) to the designer or developer: it cites the approved clinical source.
- A change to a requirement that is a risk control goes through clinical safety review.

---

## File: `references/xnm-translation-check.md`

# Translation Check: health pack

Additions for health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| L10N-05 | Units differ by market (mg/dL vs mmol/L, lb vs kg, °F vs °C); the unit shown is the one the record holds, and any conversion is specified, never done in translation | C |
| HLTH-L10N-06 | Clinical terms, drug names and instructions are translated by qualified medical translators and reviewed by a clinician who speaks the language; machine output is never released unreviewed | C |
| HLTH-L10N-11 | Date formats on appointments and prescriptions are unambiguous (month written as a word) | M |
| HLTH-L10N-12 | No shortened translation is proposed for a safety instruction or a consent text | C |

---

## File: `references/xnm-ui-pixel-qa.md`

# UI Pixel QA: health pack

Additions for health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| PX-08 | A drug name, dose, unit or result value is never truncated, wrapped mid-value or hidden behind an ellipsis | C |
| PX-07 | No element overlaps the patient identity banner or a clinical alert | C |
| HLTH-PX-01 | Break test at the largest text size and 200% zoom: values and units stay together | M |

---

## File: `references/xnm-usability-test-plan.md`

# Usability Test Plan: health pack

Additions for health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Ethics first: check whether the study needs ethics or research governance approval; get informed consent in plain language; let participants stop at any time; have a plan for distress.
- Use synthetic data and scenarios. Do not ask participants to use or reveal their own records unless the protocol and approvals cover it.
- Recruit by condition, age, health literacy, disability and carers; include users of assistive technology.
- If the product is a medical device, plan formative and summative evaluations to IEC 62366-1: critical tasks come from the risk analysis, use errors and close calls are recorded, and the pass criteria concern safety, not preference.
- For a submission to the US FDA, its human factors guidance (Applying Human Factors and Usability Engineering to Medical Devices, 2016) adds: critical tasks are those where a use error could cause serious harm, and they come from a use-related risk analysis; the validation test uses the final design, the intended users, realistic conditions and the real instructions and training, with at least 15 participants for each distinct user group; every use error, close call and difficulty on a critical task is traced to its root cause and judged for residual risk. Earlier formative tests can be small. Regulatory affairs confirms what applies. Source checked December 2026: https://www.fda.gov/media/80481/download
- Tasks to cover: read and act on a result, enter a clinical value, set up a medicine and reminder, book and join a video visit, grant and revoke carer access, find urgent help.
- Measures: use errors with clinical consequence, comprehension (teach-back: the participant explains what they would do), time on critical tasks, accessibility barriers.

---

## File: `references/xnm-use-case-writer.md`

# Use Case Writer: health pack

Additions for health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Template fields
```
Primary actor: Patient | Carer / proxy | Clinician | Pharmacist | Administrative staff | System
Secondary actors: record system, lab, pharmacy, insurer, identity provider, device or sensor
Subject of care: whose data and care the UC concerns (may differ from the actor)
States allowed: identity verified or not · proxy rights · care status (referred, booked, admitted, discharged) · record available or not   ← state how behaviour differs
Clinical risk: none | low | significant (linked hazard ID)
```

## Writing rules
- Every UC that shows or records clinical data names the subject of care and how the actor's right to act for them is established.
- Exception flows cover: urgent symptoms reported, value out of range, record system down, identity not verified, consent withdrawn, minor or person lacking capacity.

## Review
| Code | Addition | Level |
|---|---|---|
| HLTH-UC-01 | Subject of care or proxy rights not stated | C |
| UC-02 | A UC with clinical risk and no flow for the urgent or out-of-range case | C |

---

## File: `references/xnm-ux-metrics-heart.md`

# UX Metrics (HEART): health pack

Additions for health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## HEART signals
| Dimension | Suggested signals |
|---|---|
| Happiness | Patient-reported experience after a booking, a visit or a result; complaints |
| Engagement | Meaningful use (results viewed, messages read), not time in app |
| Adoption | Share of eligible patients activated; share of carers with delegated access; activation by age and language group |
| Retention | Continued use among people with long-term conditions; drop-off after the first month |
| Task success | Booking completion, missed appointments, results viewed within a set time, telehealth visits that connect first time |

## Measures the industry requires
- Safety: reported use errors, near misses, wrong-patient events, values entered outside plausible range.
- Equity: every key measure split by age, disability, language and deprivation where the data allows; a gain that widens a gap is not a success.
- Access: time to the next available appointment, calls avoided, tasks completed without staff help.
- Outcome measures are owned by clinicians; design reports on experience and task measures and does not claim clinical benefit.
Health analytics is health data: no third-party trackers on authenticated or condition-specific pages, and a lawful basis for every event.

---

## File: `references/xnm-ux-writing.md`

# UX Writer: health pack

Additions for health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). Apply them on top of the references of every `xnm-ux-writing` skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Channels
App, web, messages, letters, voice. Messages and notifications: assume someone else may see the screen; name no condition, medicine, test or clinic unless the user chose that. Voice: do not speak health details aloud without the user's request.

## Checks against real conditions
- A reading is not a diagnosis; a risk estimate is not a result; "normal range" is not "you are healthy".
- Preliminary is not final; requested is not booked; sent to the pharmacy is not ready to collect.
- Instructions about medicines and symptoms come from approved clinical content. Do not write, soften, shorten or reorder them on your own.
- Never write copy that claims to diagnose, treat or cure beyond the product's intended use.
- When to seek urgent help is stated in concrete terms and never buried.

## Risk level 1 strings
Besides the general kinds: doses and medication instructions, results and their interpretation, triage and symptom advice, consent and data-sharing text, emergency instructions, anything a regulator or the clinical safety owner has approved word for word. Translation of these needs a qualified medical translator and clinical review.

## Copy guide additions
- Plain language, short sentences, a reading level for the general public; explain a medical term the first time.
- Numbers with units, always: "5 mg", never "5". Avoid error-prone abbreviations; write "daily", "micrograms", "units" in full.
- Dates with the month as a word: "3 March 2027".
- Calm and honest tone for results and bad news; no alarm, no false reassurance, no exclamation marks.
- Person-first, non-judging wording about weight, mental health, substance use and sexual health.
- No streak pressure or guilt in reminders.
- AI-generated text is labelled as such and points to a clinician.

## Vocabulary
| Term | Plain wording |
|---|---|
| Reference range | The usual range for most people |
| Preliminary result | An early result that may change |
| Proxy access | Permission to act for someone else |
| Triage | Deciding how soon you need to be seen |
| Referral | Your doctor asking another service to see you |

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only.

---

## File: `references/xnm-web-audit.md`

# Web Audit: health pack

Additions for health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Patient portals, provider and clinic websites, appointment booking, telehealth in the browser, pharmacy and insurer portals, public health information pages.

## Checks
The app pack's groups SAFE, MED, RES, APPT, TELE, PHI, ACC, BEH and AI apply to web with the same codes. Web adds:

| Code | Check | Level |
|---|---|---|
| HLTH-INFO-01 | Health information pages name the author or reviewing body, the date of last review and the sources | M |
| HLTH-INFO-02 | Symptom checkers and risk calculators state what they are for, what they cannot rule out, and when to seek urgent help, before and after use | C |
| HLTH-TRK-01 | No advertising or analytics tracker receives page addresses, search terms or form values that reveal a condition, appointment or medication | C |
| HLTH-FORM-01 | Intake forms ask only what is needed, explain why sensitive questions are asked, save progress and can be completed by a carer | M |
| HLTH-A11Y-12 | Conformance target is set from the law of the market (WCAG 2.1 AA at least); PDFs of results, letters and leaflets are accessible or have an HTML equivalent | C |
| HLTH-A11Y-13 | Session timeout warns, can be extended, and does not lose a long form | M |
| HLTH-SRCH-01 | Finding a clinician or service: filters for location, availability, language, accessibility of the site, and coverage | M |
| BOOK-02 | Slot selection shows the time zone for video visits and what to prepare | M |

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
