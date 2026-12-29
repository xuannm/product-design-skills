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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
