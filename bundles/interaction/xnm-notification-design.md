# xnm-notification-design

> Design a product's notifications and permission requests: what deserves a notification, which channel, when, how often, the wording, and the settings. Use when adding notifications, when people turn them off, or before asking for a system permission. Not for marketing email content (xnm-email-review).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Notification Design

Use when a product wants to interrupt people. Each notification spends attention the user did not offer; the ones worth sending are the ones the user would have asked for.

## The brief first
Something new needs a brief, taken first from the request, the material and the conversation: who uses it, in what situation and product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, weightiest first, to click where possible, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-notification-design.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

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
- The events the team wants to notify about, and who asked for each.
- Channels available: in-app, push, email, text message, badge, operating-system surfaces.
- Current numbers, if any: opt-in rate, open rate, opt-out and uninstall after notifications.
- Rules that apply to messaging in the markets served (consent, quiet hours, unsubscribe); these come from the legal or privacy pack and from counsel.

Whether it should be a message at all, or a line at the place: `where-it-opens.md` in the references of `xnm-interaction-flow-design`. Several at once: by what the person loses.

## Process
1. **Inventory the events.** For each: who it concerns, what they can do about it, how soon it matters, how often it occurs.
2. **Sort each event** by two questions: does the user need to act, and does it lose value with time?
   | | Time-sensitive | Not time-sensitive |
   |---|---|---|
   | **Action needed** | Interrupt: push or text | Persist: in-app inbox, email |
   | **No action needed** | Brief, quiet: in-app or silent push | Digest, or do not send |
   Events the user caused themselves a moment ago are confirmed in the interface, not by notification.
3. **Choose the channel** by urgency and by where the user is. One event, one channel by default; fall back to a second channel only when the first was not seen and the event still matters.
   **Several people, one event** (family, team, on call): one person is asked, not all told. Only an answer counts as taken ("I'm on it"), never sent, delivered or opened; no answer in a stated time: the next person, then a defined last step. The others see who has it. A yes without a result runs out and is asked again; it ends with an outcome.
   **Harm that comes faster than the chain:** add up what passes until somebody can act: time to answer, every wait before the next person, the way there. Longer than the time until harm: call several at once, or the one who can act first together with the one who can solve it; one takes over, the others see it and may stand down only then. Reckon it for the worst week too: first person silent, the nearest away. A gap that is left stands in the table of calls itself, not in a note beside it.
   **Where a missed message does harm,** push alone is not enough: it can be switched off, silenced or not arrive. Add a second channel (call, text) that is tested at set-up, show who cannot be reached now, and report the source's own silence, which else looks like "all is well". What may break through silent mode is the platform's and the person's decision (iOS critical alerts need Apple's approval; Android asks for permission from version 13 on, and the app cannot raise a channel's importance later): check, do not promise.
   Seen or dealt with in one place, it disappears in the others. What is over is taken back or marked as over, not left standing. Two messages never contradict each other: the newer state replaces the older message.
   **People busy with demanding work** (dispatch, support, clinics): when it may come, how they get back to the step they left, too many alarms: parts 4 and 5 of `demanding-work.md` in the references of `xnm-cognitive-walkthrough-goms`.
4. **Set frequency rules:** a maximum per day and per week for each category; group bursts into one ("5 new comments"); quiet hours in the user's local time; stop reminding after a set number of ignored reminders.
5. **Design the permission request.**
   - Ask when the user has just met the need ("Tell me when my order ships"), never at first launch.
   - Explain the value in the product's own screen first; show the system prompt only after the user agrees there, because a system refusal is hard to reverse.
   - The product works without the permission, and offers the request again later from a relevant place.
6. **Write each notification.** Title: what happened, specific. Body: the detail needed to decide. Action: lands on the exact item. It makes sense on a lock screen, hides private details there, and needs no previous message to be understood.
7. **Design the settings:** categories the user would recognise, each with channels; a global pause; the route to settings from every notification.
8. **Design the receiving end:** badge counts that clear when seen anywhere, an inbox with read state synchronised across devices, and what happens when the target no longer exists.
9. **Define measures:** opt-in by category, action rate, opt-out and mute after each type; review and remove types that people mute.

## Rules
| Code | Rule |
|---|---|
| NTFD-01 | Every notification type names the user need it serves; "re-engagement" alone is not a need |
| NTFD-02 | Interrupting channels are used only for events that are time-sensitive for the user |
| NTFD-03 | System permission is requested in context, after an explanation, and never on first launch |
| NTFD-04 | Declining permission leaves the product usable and the choice reversible |
| NTFD-05 | Each category has a frequency cap, and bursts are grouped |
| NTFD-06 | A notification leads to the exact item it is about |
| NTFD-07 | Lock-screen text reveals no sensitive detail by default |
| NTFD-08 | Users control notifications by category and channel, and can reach those settings from a notification |
| NTFD-09 | Seen on one device is seen on all; badges tell the truth |
| NTFD-11 | An event several people receive has one owner at a time, a visible taking-over and a next person after a stated time |
| NTFD-12 | Where a miss does harm: a second tested channel, a sign for silence of the source, and wording that says what is known ("possible"); false alarms are counted beside missed ones |
| NTFD-13 | Where harm has a time: the longest chain, with every wait and the way there, stays below that time whoever is on duty; else several are called at once |
| NTFD-10 | Promotional messages are separate from service messages and need their own consent where the law asks |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Reason | "We miss you! Come back" | "Your parcel arrives today between 2 and 4 pm" |
| Permission | System prompt on first launch | After placing an order: "Get delivery updates?" then the system prompt |
| Volume | One push per comment, 40 in an hour | "Sam and 12 others commented on Budget 2026" |
| Timing | 3 am in the user's time zone | Held until 8 am local unless urgent |
| Target | Opens the home screen | Opens the comment, scrolled to and highlighted |
| Settings | One switch: all or nothing | Categories: Orders, Messages, Offers; each with push and email |
| Privacy | "Your test result is positive" on the lock screen | "You have a new result. Open to view" |

## Output
```
# Notification design – <product> – <date>
## Event inventory: event · audience · action possible · urgency · frequency
## Decision per event: send? · channel · fallback · grouping · quiet hours
## Frequency caps per category
## Permission request: moment · pre-prompt copy · behaviour after refusal
## Chain per shared or critical event: who · how long · next · end
## Copy per notification: title · body · action · lock-screen version
## Settings design
## Receiving end: badge, inbox, missing target
## Measures and review date
## Questions for counsel (consent, promotional messages)
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
