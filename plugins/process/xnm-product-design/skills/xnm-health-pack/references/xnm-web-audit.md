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
