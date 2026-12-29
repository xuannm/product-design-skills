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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
