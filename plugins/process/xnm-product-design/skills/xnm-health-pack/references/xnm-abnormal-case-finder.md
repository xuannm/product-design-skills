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

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
