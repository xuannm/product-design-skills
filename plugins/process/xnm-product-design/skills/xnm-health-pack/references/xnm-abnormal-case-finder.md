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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
