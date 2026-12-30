# xnm-notification-design

> Design a product's notifications and permission requests: what deserves a notification, which channel, when, how often, the wording, and the settings. Use when adding notifications, when people turn them off, or before asking for a system permission. Not for marketing email content (use xnm-email-review).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Notification Design

Use when a product wants to interrupt people. Each notification spends attention the user did not offer; the ones worth sending are the ones the user would have asked for.

## The brief first
Something new starts with its brief. Known from the request, the material or this conversation, as far as it matters for this job: who uses it, in what situation and what kind of product; what they can do afterwards that they cannot do now; which part, where it runs and what is fixed; what the result is. The name of a feature is no brief. A thin brief gets research first, not questions about the feature: plan and do the desk research, show the findings with sources and a proposal with reasons. Then ask only what is left and what the user alone knows; never what a search or the trade answers, and no choice a professional would not take: ask in short rounds of one to four, what turns the work most first, as choices to click where the session has a tool for that, otherwise by number and letter; the choice you would take first, "you choose for me" last. What follows from practice or belongs to a later step is not asked now. Then stop and wait: no draft, nothing in a file. Work of several steps: name the steps you advise and have them confirmed; stop again where the next one rests on a choice of the user. No questions when the user wants none (the assumptions then stand first in the answer), when the brief was settled before or came with the task, or when the job is small and clear, such as one text, one state, a named change or a review.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-notification-design.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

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
   Seen or dealt with in one place, it disappears in the others. What is over is taken back or marked as over, not left standing. Two messages never contradict each other: the newer state replaces the older message.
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
## Copy per notification: title · body · action · lock-screen version
## Settings design
## Receiving end: badge, inbox, missing target
## Measures and review date
## Questions for counsel (consent, promotional messages)
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
