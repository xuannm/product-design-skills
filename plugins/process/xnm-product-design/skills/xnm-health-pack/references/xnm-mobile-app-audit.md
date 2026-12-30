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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
