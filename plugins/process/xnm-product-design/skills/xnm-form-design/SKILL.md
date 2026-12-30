---
name: xnm-form-design
description: "Design a form: which fields to ask, their order, grouping, labels, input types, defaults, validation and error messages. Use when designing or redesigning a form, a checkout step or a settings page. Not for checking a finished page (use xnm-web-audit) or for the words alone (use xnm-ux-writing)."
user-invocable: false
---

# Form Design

Use when people must give information to get something done. Every field is a cost to the user and a risk of error; a good form asks less, asks clearly and forgives.

## The brief first
Something new starts with its brief. Known from the request, the material or this conversation, as far as it matters for this job: who uses it, in what situation and what kind of product; what they can do afterwards that they cannot do now; which part, where it runs and what is fixed; what the result is. The name of a feature is no brief. A thin brief gets research first, not questions about the feature: plan and do the desk research, show the findings with sources and a proposal with reasons. Then ask only what is left and what the user alone knows; never what a search or the trade answers, and no choice a professional would not take: ask in short rounds of one to four, what turns the work most first, as choices to click where the session has a tool for that, otherwise by number and letter; the choice you would take first, "you choose for me" last. What follows from practice or belongs to a later step is not asked now. Then stop and wait: no draft, nothing in a file. Work of several steps: name the steps you advise and have them confirmed; stop again where the next one rests on a choice of the user. No questions when the user wants none (the assumptions then stand first in the answer), when the brief was settled before or came with the task, or when the job is small and clear, such as one text, one state, a named change or a review.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-form-design.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Project limits
If the project has said what it is built with (this conversation, its instructions, a technical workbook, engineering documents), use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

## In real use
After saving, deleting or sending, a person sees where it stands as far as that is confirmed: on its way, done, refused, not known. Accepted or sent is never shown as done; what is confirmed is said plainly, without a waiting state nobody needs. The earlier place is as it was, and there is a way on. What others must not learn about a person is protected by the design itself (who sees or hears it, what stays on the device, who gets it), not by a note at the end. Unasked, think through what this task can really meet: nothing there, still loading, failed, too much, not allowed, broken off, no answer after a change. Take the three to seven that matter into the result as a variant, a working state or a short note, not as a screen each; a first idea gets two or three in one line. Say what a service would have to offer for it, and invent nothing it does not. The whole list, or what a finished design lacks: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

## Inputs
- What the form is for and what happens with each answer.
- The fields the business asks for, and who asked for each.
- Who fills it in, on which device, how often, and what they must fetch to answer (a card, a document, a number).
- Existing form and its numbers, if any: completion, time, most common errors, most abandoned field, and why entries are refused or sent back.

## Process
1. **Question every field.** For each: who uses the answer, what happens if it is missing, can it be inferred, defaulted or asked later? Remove what has no user of the answer. Mark the rest required, or optional with the reason.
2. **Group and order.** Group fields by topic in the order a person would say them. Easy and expected first; sensitive or effortful later, with the reason for asking next to the field.
   **One exception goes before this order:** what decides whether the person can finish or be accepted at all, even if it is not easy to answer. Look for it in the conditions, the deadlines and the reasons for refusals: who may apply, an approval that takes time, a document that must cover an amount or a period. Ask it at the start, before the long part, an upload or a payment, and compare the answer with the rule at once. Not met: say so there, with what the person can do and by when; block only what is really excluded. Ask only what decides; the proof and other sensitive data keep their later place. What merely has to be fetched is announced at the start, not asked. No such condition: no extra question.
3. **Choose the layout.** One column, unless practised people copy from something with two. Labels above fields. Related short fields (day, month, year) may share a row. Field width hints at answer length.
4. **Choose the control for each field:**
   | Answer | Control |
   |---|---|
   | One of 2 to 5 options | Radio buttons, all visible |
   | One of 6 to 15 | Select; radio list if there is room and comparing matters |
   | One of many | Search field with suggestions |
   | Several of a few | Checkboxes |
   | Yes or no, takes effect at once | Switch |
   | Yes or no, sent with the form | Checkbox |
   | A number the user knows | Text field with numeric keyboard, not a stepper |
   | A date the user knows (birth) | Three text fields or one with format help |
   | A date to choose (booking) | Calendar |
   | Free text | Text area sized to the expected answer |

   Two would do, a value set beforehand, not changeable, typed twice, two columns, long names, keys: `references/controls.md`. The numbers in this table are judgement: comparing, knowing the word and room decide.
5. **Help the device help.** Set the input type, keyboard, autocomplete purpose and capitalisation for every field, so that browsers and password managers can fill it. Accept input as people type it (spaces in card numbers, any case, with or without country code) and clean it afterwards.
6. **Write labels and help.** A label is a noun phrase that stays visible. Help text sits under the label before the user types, and says format or reason. Placeholder text is not a label and is not help.
7. **Design validation:**
   | When | What |
   |---|---|
   | While typing | Only positive or progressive feedback: password rules being met, characters left |
   | On leaving a field | Format errors for that field, once the user has typed something |
   | On submit | Everything else: missing required fields, rules across fields, server-side refusals |
   After a failed submit: keep every answer, move focus to a summary at the top that links to each field in error, and show each message next to its field.
8. **Write each error message** as what is wrong and how to fix it, in the field's own terms. Never blame; never only "Invalid".
9. **Design the action.** One primary button, labelled with what it does (`Create account`). The button stays enabled; pressing it with errors shows them. Show progress on submit and prevent a second submit.
10. **Only if the form has them:**
   | Part | Decide |
   |---|---|
   | Several steps | what is checked at each step and what at the end; a summary with ways back; what is saved when, and how one returns |
   | A field that appears | under the answer that caused it; its content is kept when the answer changes back, and is not sent while it is hidden |
   | A group that repeats | add, take away with undo, number them, a limit that is said beforehand |
   | Changing many at once, or in place | how many are touched; those that failed stay selected with their reason; Escape gives the old value back |
   | A file | what is allowed before choosing; progress, stop, try again for each file; the rest of the form stays usable |
   | Dates, names, addresses, money | the form of the project's country and language; ask for one that is not given |

    Drafts, autofill, checks by the server, pressed twice, broken off, two people, errors from the server: `references/form-cases.md`.
11. **Design the end:** what was received, what happens next, how to change it.

## Rules
| Code | Rule |
|---|---|
| FMD-01 | Every field has a named user of its answer; optional fields are marked `(optional)` and are few |
| FMD-02 | Every field has a visible label above it that stays when the field is filled |
| FMD-03 | Input type, keyboard and autocomplete purpose are set for every field that has one |
| FMD-04 | Input is accepted in the forms people naturally type and is normalised by the system |
| FMD-05 | No error is shown for a field the user has not yet left |
| FMD-06 | An error message names the problem and the fix, sits next to its field, and is announced to assistive technology |
| FMD-07 | A failed submit keeps every answer, including file uploads where technically possible |
| FMD-08 | Errors are shown by text and icon, never by colour alone |
| FMD-09 | The primary button says what it does and stays enabled |
| FMD-10 | Paste is allowed in every field, including passwords and codes |
| FMD-12 | Sending without an answer is not called failed, and does not invite to send again before looking |
| FMD-13 | A value is set beforehand only where it is likely, seen and harmless when overlooked; else "Choose …" is no answer |
| FMD-14 | Nothing is typed twice without a risk that needs it |
| FMD-15 | A condition that would make the rest of the form useless is asked and checked before that effort and before any payment, with a way on for those who do not meet it |
| FMD-11 | A long form saves progress, and says so |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Fields | Title, middle name, fax, "How did you hear about us?" all required | Name, email, password; the survey question after sign-up, optional |
| Order | Blood donation: name, address, place and time, then "Not possible after a recent tattoo" | The question about tattoos first; the answer gives the first possible day and offers a reminder |
| Label | Placeholder "Email" that vanishes on typing | Label "Email" above the field; help "We send the receipt here" |
| Phone | Rejects "+44 20 7946 0958" for containing spaces | Accepts it, stores digits |
| Timing | "Invalid email" after the first letter | Checks on leaving the field |
| Message | "Error in field" in red | "Enter the 3-digit code on the back of the card" with an icon, beside the field |
| Button | Grey "Submit" that does nothing until all is valid | "Pay £24.00", enabled; pressing shows what is missing |
| Failure | Page reloads empty | All answers kept; focus on a summary linking to the two fields to fix |

## Output
```
# Form design – <form> – <date>
## Purpose and what happens with the answers
## Field table: field · required? · who uses it · control · input type / autocomplete · default · help text · validation · error messages
## Removed or deferred fields, with the reason
## Groups and order, and what is asked first because it decides
## Validation timing and summary behaviour
## Primary action, progress and end state
## Open questions
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
