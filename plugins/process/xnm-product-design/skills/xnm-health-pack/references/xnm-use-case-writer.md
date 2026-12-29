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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
