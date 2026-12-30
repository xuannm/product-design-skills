# Working with other installed libraries

Read this when a part of the request belongs to another entry skill, when a handover arrives from one, or when results of several skills become one answer. It names no library: what is there is seen each time, and any library that keeps to this page fits in.

## 1. See what is there
- An **entry skill** is a skill that can be loaded in this session and whose description begins with "Start here". It speaks for the skills that came with it. Look at them once, at the start of a job with several parts.
- Its description says what it owns and what not. That decides, not its name, a list in a file, or what another chat had.
- **What cannot be seen is not spoken of.** Do not name, hint at, count or offer a library that is not there, unless the text of this skill names it. Say which knowledge stays open and who could check it: "the rules of this field were not checked; ask a specialist".
- Asked which libraries there are: name those that can be seen in this session, and nothing beyond.
- Nothing visible fits: do the whole job here as far as it honestly goes. No library needs another one.

## 2. Divide the work
| The part | Its owner |
| --- | --- |
| Knowledge of one field, and what is right or allowed there | the entry skill whose description covers that field |
| Languages, translation, markets | the entry skill whose description covers them |
| General method: research, flows, screens, review, specification | the entry skill for general design |
| No visible owner | whoever took the request does what it can and names the rest as open |

- **One lead.** The entry skill that took the request leads: it divides, collects and answers. When the whole request belongs to another one, pass all of it on once; that one leads from then on.
- **One owner for each part**, and each part is made once.
- **One step out and back.** Who receives a part does it, or gives it back as `blocked` or `left out` with the reason. It passes nothing on and sends nothing back to be routed again. If it finds work for a third owner, it says so under `open`, and the lead hands that out.
- Parts that need nothing from each other can run side by side. A part that needs another one's result waits for it.
- Handing over inside the conversation needs no question to the user. Writing, sending or publishing outside it does, as always.

## 3. Hand over
Give the receiver everything it would otherwise have to ask or guess. In one conversation keep this in mind and load the skill; make a file only when the work goes to another chat, person or tool.

```json
{"contract": "handoff/1", "id": "H1", "goal": "Guests can pay without an account",
 "parts": [{"id": "P1", "want": "The three error texts in German and French"}],
 "material": [{"id": "M1", "what": "Error texts", "version": "v2, 3 May", "where": "errors.csv"}],
 "facts": [{"text": "The payment is not booked when this appears", "kind": "given", "source": "M1, row 4"}],
 "limits": ["The button label stays"], "language": "en", "depth": "standard"}
```

- `kind` of a fact: `given`, `observed`, `assumed` or `open`. An assumption never becomes a fact on the way.
- `limits`: what the user ruled out or fixed. They hold for every receiver.
- A part whose owner has a file format of its own, such as a request for translation, uses that format. The file then stands under `material`.
- Only what the part needs goes along. Personal data, passwords and confidential names stay where they are.

## 4. Give back
```json
{"contract": "handoff-result/1", "for": "H1",
 "parts": [{"id": "P1", "outcome": "partial", "reason": "French has no approved terms", "result": "errors-de.csv"}],
 "findings": [{"id": "P1-1", "code": "", "level": "Major", "where": "PAY-030, message", "problem": "Says 'booked'",
   "evidence": "errors.csv, row 4", "fix": "Say 'not booked'", "confidence": "Measured", "verification": "Confirmed"}],
 "open": [{"question": "Which French term for 'guest'?", "who": "market lead"}],
 "not_checked": ["Whether the texts fit the button"]}
```

- `outcome`: `done`, `partial`, `blocked` or `left out`. All but `done` need a reason. Every part asked for gets one.
- The ID of a finding begins with the ID of its part, so that no two are alike. `level` is Critical, Major, Minor or Best practice.
- `decisions` hold only what a person decided: `text`, `by`, `when`, `where_said`.

## 5. Make one answer
1. **Nothing gets lost.** Each part asked for is answered, or named as not done with its reason. Each finding is in the answer, alone or joined with its twin.
2. **The same problem stands once,** with all codes, evidence and sources, and the highest level. If two owners judged different conditions (another state, market or group), both stay, each with its condition.
3. **A contradiction is shown.** For the rules of a field its owner's word counts; for the wording of a language that owner's. What both may judge and see differently goes to a person, with both reasons.
4. **Nothing gets better by joining.** The whole is as far as its weakest needed part. A check of one owner says nothing about the subject of another. An approval comes only from a person.
5. **One voice:** the user's language and form, the result first, one list of what is open with who can answer, one next step.
6. **No names in what goes out.** Files, pages, designs, tickets and commit messages that other people read name no skill and no library, except when the user asks for it.

Where Python can be run: `python scripts/together.py check <file>` tests a handover or a result, and `python scripts/together.py join <handover> <result> ...` joins results, counts that nothing was lost, and lists what does not fit. Two findings are joined when one names the other under `same_as`; that they are the same is your judgement, not the script's.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
