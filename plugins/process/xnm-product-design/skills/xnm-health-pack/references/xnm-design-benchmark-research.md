# Design Benchmark Research: health pack

Additions for health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Targets
National or regional patient portals; the patient apps of large provider groups; telehealth services; pharmacy apps; condition-management apps with regulatory clearance; leading wellness apps for interaction patterns. Health systems differ by country (single payer, insurance-based, out-of-pocket), so compare within a market before comparing across.

## Sources
Store listings and release notes; public help pages; regulator databases of cleared or certified digital health products; published usability and clinical evaluation papers; national design systems for health services (for example the NHS service manual); pattern libraries. Most screens sit behind patient identity: say what could not be seen, and never use real patient accounts to capture screens.

## Extra profiling criteria
Identity proofing and sign-in; proxy and carer access; booking and rebooking; presentation of results and records; medication and reminders; messaging with clinicians and expected reply times; telehealth set-up; consent and data-sharing controls; accessibility and reading level; language support; how urgent situations are handled.

## Technical constraints
Integration with the record system and its data model (FHIR resources, coding systems); identity services; latency of results; device and sensor accuracy; offline use in clinics; audit logging; medical device change control if applicable.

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
