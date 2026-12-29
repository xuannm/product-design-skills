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

## Law and standards by market (starting points; legal, privacy and clinical safety to confirm)
- First question for every product: is the software a medical device in the target market? If it diagnoses, treats, monitors or drives clinical decisions it may be, and then the device rules below govern design, usability evidence and change control.
- US: HIPAA and HITECH for covered entities and their business associates; the FTC Health Breach Notification Rule and state laws (for example Washington's My Health My Data Act) for consumer health apps outside HIPAA; 21st Century Cures Act rules on patient access and information blocking; FDA policy on software as a medical device and clinical decision support; Section 504 rule of HHS, which sets WCAG 2.1 AA for web and mobile apps of recipients of HHS funding, with compliance dates extended in May 2026 to 11 May 2027 (15 or more employees) and 10 May 2028 (smaller recipients); ADA; COPPA for children.
- EU: GDPR, with health data as a special category (Article 9); Medical Device Regulation (EU) 2017/745 for software that qualifies; the AI Act for AI in medical devices; the European Health Data Space Regulation (EU) 2025/327, in force since March 2025 and applying in stages from 26 March 2027; European Accessibility Act; ePrivacy.
- UK: UK GDPR; NHS clinical safety standards DCB0129 and DCB0160; MHRA rules for software as a medical device; the NHS service manual for patient-facing services.
- India: DPDP Act; Ayushman Bharat Digital Mission standards; Telemedicine Practice Guidelines.
- China: PIPL; rules on internet diagnosis and treatment and on medical data.
- Gulf: each state's health data and telehealth rules (for example the UAE health data law, the Saudi PDPL).
- Standards: IEC 62366-1 (usability engineering for medical devices), ISO 14971 (risk management), IEC 62304 (software life cycle), HL7 FHIR for data exchange, WCAG.

Sources checked December 2026 for the two dated items: https://www.federalregister.gov/documents/2026/05/11/2026-09266/extension-of-compliance-dates-for-nondiscrimination-on-the-basis-of-disability-accessibility-of-web · https://health.ec.europa.eu/ehealth-digital-health-and-care/european-health-data-space-regulation-ehds_en
---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
