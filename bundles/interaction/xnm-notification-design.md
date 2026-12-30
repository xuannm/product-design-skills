# xnm-notification-design

> Design a product's notifications and permission requests: what deserves a notification, which channel, when, how often, the wording, and the settings. Use when adding notifications, when people turn them off, or before asking for a system permission. Not for marketing email content (use xnm-email-review).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Notification Design

Use when a product wants to interrupt people. Each notification spends attention the user did not offer; the ones worth sending are the ones the user would have asked for.

## Industry
This skill carries no industry knowledge. Read the industry or topic from the request (`--fintech`, `--privacy`, `Industry: health`, or the product described; several may be named). For each, find the pack skill `xnm-<industry>-pack`, or a pack file the user attached, and read its `references/xnm-notification-design.md`; if the pack has no such file, read its `references/domain-brief.md`. Apply the pack on top of this skill: the stricter rule wins and each problem is reported once. Name the packs applied in the report. With no pack, run as written, say so, and list what a specialist should still check. Ask once if the industry is unclear and would change the result.

## The answer
- The reader wants the result, not the method. Start with the result and what to do first, in the user's language and in the form they asked for: a list, a message, a slide, a file.
- The template of this skill is for a full report. Use it as it is when a report is asked for or several people will work from it. Otherwise give its content and leave out parts that are empty, repeat the request or only show the work done.
- When nothing is wrong, say so plainly. A check that would be good to have is optional and does not hold up a yes.
- Never leave out the evidence of a finding, a risk to safety, privacy or money, a contradiction in the material, or what could not be judged.
- Close with one next step in one line, as a sentence the user can send back ("Which cases are missing in this flow?"). None when they asked for the bare result or nothing sensible is left, never a list, and never a skill name they would have to learn.

## Project limits
Look whether the project has said what it is built with: in this conversation, its instructions, an attached or connected technical workbook, engineering documents. If so, use it without asking again: a confirmed hard limit is kept or named, with its source; an unknown one becomes a question, never a limit and never a promise. If not, go on, and ask one question only where the answer would change the result. An exploration ("forget the limits") stays free and says what it would need. How to read, set up or judge it: `xnm-technical-input-to-design`. The same for its design system (library, tokens, component list, guidelines, configuration workbook): use what is there, then its variants, then extend, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. No system: work without one and do not set one up unasked.

## In real use
After saving, deleting or sending a person lands somewhere and sees there how it stands, as far as that is confirmed: on its way, done, refused, not known. The earlier place is as it was, and there is a way on. That a request was accepted or sent is never shown as done; what is confirmed is said plainly, without a waiting state nobody needs. Nobody has to ask for this, nor for the unusual cases. If what is entered or recorded tells something about a person that others must not learn, the design itself answers it (who can see or hear it, what stays on the device, who gets it), not only a note at the end. Before the result goes out, think through what this task can really meet: nothing there, still loading, failed, too much, not allowed, broken off, no answer after a change. Take the few that matter here, usually three to seven, into the result: as a variant, a working state or a short note, not as another screen for each. Say what a service would have to offer for it, and invent nothing it does not. A first idea gets the most important two or three in one line. The whole list, or what a finished design lacks: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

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
