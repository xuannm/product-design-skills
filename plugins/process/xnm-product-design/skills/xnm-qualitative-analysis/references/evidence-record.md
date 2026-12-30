# Evidence: how it is recorded, quoted and counted

The one form for evidence in this library. `xnm-research-synthesis`, `xnm-research-review` and `xnm-research-repository` use the same fields. Take the fields the job needs; a chat answer needs only the words, the person and the place.

## The record
| Field | Holds |
|---|---|
| Evidence ID | `EV-001`, never used again for something else |
| Source ID, location | the file or study, and where in it: line, time, question number, row |
| Participant | a code, never a name; "unknown" if it is not known |
| Source type, session | interview, survey, usability test, diary, observation, analytics, ticket, report; which session, which date |
| Segment, context | only as stated in the material; device, place, product version, situation |
| Kind | one of the kinds below |
| Words or observation | the original, in its own language |
| Translation | marked as translation, with who made it: "translated by the assistant" |
| Interpretation | in a field of its own |
| Codes, themes | IDs |
| Why it can be relied on, and limits | first hand or heard, led or free, remembered or seen, clear or ambiguous |
| Contradicted by | evidence IDs |

A field that the material does not fill stays empty or says "not stated". Names of people, segments, dates, places and session numbers are never filled in from what seems likely.

## Kinds of statement
| Kind | Is | Looks like |
|---|---|---|
| Verbatim | the person's words | "I never know if it is the latest one." (P3) |
| Paraphrase | their content in your words, no quotation marks | P3 is unsure whether the list is current |
| Observation | what somebody saw happen, or a system recorded | P3 scrolled up twice and opened the older list |
| Interpretation | what it probably means | P3 has no sign that tells old from new |
| Inference | a step beyond, from several pieces | A mark for the newest version would remove the search |
| Hypothesis | could be wrong, with what would show it | If the newest is marked, nobody opens an old one in a test |
| Recommendation | what to do | Mark the newest list |

In the study book of `xnm-discovery-plan`: "said" with quotation marks is verbatim, without them a paraphrase; "seen" is an observation; "reading" is an interpretation.

In an answer the kinds can stand in one paragraph as long as the wording shows which is which: "said", "did", "this suggests", "we have not tested". A participant's idea for a feature is a verbatim statement about a wish, not a requirement.

## Quoting
- Copy, do not retype from memory. Leaving words out: […]. Adding for understanding: [the shop]. Neither may change the meaning; "I'd use it, if it were free" is not quoted as "I'd use it".
- Hesitations may go only where nothing hangs on them. "Yeah… I guess" is not "Yes".
- An automatic transcript with an evident error: quote it as it stands with [sic] or the probable word in brackets, or paraphrase. Unclear who is speaking: say so, and give the sentence to nobody.
- Quote with the question when the question shaped the answer.
- Notes that hold a summary give paraphrases, never quotations.
- Another language: original first, then the translation in brackets. If the language of the answer differs, both stay. A word with two meanings is named.

## Counting
| Unit | Is | It answers | Written |
|---|---|---|---|
| **Participant** | one human being, with one code, however often they appear | How many support this? **The unit for every theme and finding** | "5 of 8 participants" |
| **Source** | one file, study or set of data that evidence comes from | Where does it stand, and do independent sources agree? | "in 3 of 4 sources" |
| **Session** | one meeting, visit or test round. One participant can have several; two participants can share one | Over what time, and in which session did a code first appear? | "new in session 6 of 9" |
| **Event** | one thing that happened: an attempt, an order, an error, a diary entry, a ticket | How often does it happen? | "14 of 40 attempts, by 8 participants" |

A **passage** or mention is a place in the text, no unit: twelve passages by two participants are two participants. Beside a count of events stands how many participants they come from, since one person can cause most of them.

1. Say which unit is counted, and never change it within a comparison or a table column. Interviews with one person each: 8 sessions are 8 participants; say "participants" all the same.
2. **One participant counts once** for a statement, however often they say it and in however many sources they appear. Same e-mail, same shop, same story in the same words: probably one; say that it is an assumption.
3. The base is the people who could have said it: in the group, and asked. "3 of 5 shops that count themselves; the sixth person leads a chain and is set apart."
4. "n of N participants", with the IDs. No person is known (anonymous tickets, reviews, logs): count events, say "22 tickets, number of people unknown", and never add them to participants. Of small groups no percentage and no "most users". The share in the sample says nothing about the share in the market.
5. A reported figure is recalculated when the parts are there. If the sum does not fit, show both.

## Checking by script
`scripts/evidence_check.py`, Python alone, changes nothing:

| Call | Finds |
|---|---|
| `evidence_check.py answer.md --sources notes/` | quotations that stand in no source; nearest passage; codes such as P7 that no source holds |
| `evidence_check.py register.csv --sources notes/` | the same for a register, and doubled IDs, doubled words, missing source, links to evidence that does not exist, and for each theme the participants, the sources, the sessions (if there is a column for them) and the records |

It compares letters. It cannot see that a true quotation is used for something its speaker did not mean. Say "checked by script" only when it ran.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
