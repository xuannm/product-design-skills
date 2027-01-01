---
name: xnm-form-design
description: "Design a form: which fields to ask, their order, grouping, labels, input types, defaults, validation and error messages. Use when designing or redesigning a form, a checkout step or a settings page. Not for checking a finished page (xnm-web-audit) or for the words alone (xnm-ux-writing)."
user-invocable: false
---

# Form Design

Use when people must give information to get something done. Every field is a cost to the user and a risk of error; a good form asks less, asks clearly and forgives.

## The brief first
Something new needs a brief, taken first from the request, the material and the conversation: who uses it, in what situation and product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, weightiest first, to click where possible, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-form-design.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Project limits
Use without asking what the project says about its technology and design system (conversation, instructions, workbook, engineering documents, library, tokens, guidelines). Keep a confirmed hard limit, or name it with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, only then something new, with the reason. Names and values come from the source; claim nothing unseen. Nothing there: go on, ask only where it changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

## In real use
After saving, deleting or sending, a person sees where it stands as far as that is confirmed: on its way, done, refused, not known. Accepted or sent is never shown as done; what is confirmed is said plainly, with no waiting state nobody needs. The earlier place is as it was, and there is a way on. What others must not learn is protected by the design itself (who sees or hears it, what stays on the device, who gets it), not by a note. Unasked, think through what this task can really meet: nothing there, loading, failed, too much, not allowed, broken off, no answer after a change. The three to seven that matter go into the result as a variant, a state or a short note, not as a screen each; a first idea gets two or three in a line. Name what a service would have to offer for it; invent nothing it does not. The whole list: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

## Inputs
- What the form is for and what happens with each answer.
- The fields the business asks for, and who asked for each.
- Who fills it in, on which device, how often, and what they must fetch to answer (a card, a document, a number).
- Existing form and its numbers, if any: completion, time, most common errors, most abandoned field, and why entries are refused or sent back.

## Process
1. **Question every field.** For each: who uses the answer, what happens if it is missing, can it be inferred, defaulted or asked later? Remove what has no user of the answer. Mark the rest required, or optional with the reason.
2. **Group and order.** Group fields by topic in the order a person would say them. Easy and expected first; sensitive or effortful later, with the reason for asking next to the field.
   **One exception goes before this order:** what decides whether the person can finish or be accepted at all, even if it is not easy to answer. Look for it in the conditions, the deadlines and the reasons for refusals: who may apply, an approval that takes time, a document that must cover an amount or a period. Ask it at the start, before the long part, an upload or a payment, and compare the answer with the rule at once. Not met: say so there, with what the person can do and by when; block only what is really excluded. Ask only what decides; the proof and other sensitive data keep their later place. What merely has to be fetched is announced at the start, not asked. No such condition: no extra question.
   **What cannot be known yet is not asked yet:** a reading, a number or a date that exists only later gets a reminder on the day, with one field. What is fetched from elsewhere may be skipped and added.
3. **Choose the layout.** One column, unless practised people copy from something with two. Labels above fields. Related short fields (day, month, year) may share a row. Field width hints at answer length. Many parts, or beside a record: `dense-screens.md` of `xnm-visual-hierarchy-design`.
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
12. **Draw the screens, in the order people meet them:** the main way, and every branch that has fields of its own, each as a plain frame (a code block is enough) with the real heading, labels, help and button and a believable answer filled in; then the check before sending, and the end. Messages that come later (a reminder, a change of status) with their words. The table of fields follows for the builder and holds only the fields that stay; what goes is one short list with reasons. Somebody who reads only the drawings can build it.
    Then say what could go live first and help at once, if the whole takes long or hangs on an answer.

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
| Fields | Title, middle name, fax, "How did you hear about us?" all required | Name, email, password; the survey after sign-up, optional |
| Order | Blood donation: name, address, place and time, then "Not possible after a recent tattoo" | The question about tattoos first; the answer gives the first possible day and offers a reminder |
| Label | Placeholder "Email" that vanishes | Label above; help "We send the receipt here" |
| Phone | Rejects "+44 20 7946 0958" for containing spaces | Accepts it, stores digits |
| Timing | "Invalid" after the first letter | On leaving the field |
| Message | "Error in field" in red | "Enter the 3-digit code on the back of the card", icon, at the field |
| Button | Grey "Submit" until all is valid | "Pay £24.00", enabled; pressing shows what is missing |
| Failure | Page reloads empty | All answers kept; focus on a summary linking to the errors |

## Output
```
# Form design – <form> – <date>
## What changes and why, in a few lines
## Screens, drawn: main way · branches with fields of their own · check before sending · end · later messages
## Field table: field · required? · who uses it · control · input type / autocomplete · default · help text · validation · error messages
## Removed or deferred fields, with the reason
## What is asked first because it decides, and what comes later
## Validation timing, errors, no answer after sending
## What can go live first · Open questions
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
