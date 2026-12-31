# xnm-onboarding-design

> Design how people get to value and stay: the first run, the shortest path to first value, what to ask and when, guidance in context, trial and guest, coming back after a long time; and find out why a feature is not used. Use when new users leave early, few use something, people ask for a tour, or a product or feature launches. Not for the sign-up form alone (xnm-form-design), a page whose visitors do not buy (xnm-conversion-review) or messages that bring people back (xnm-notification-design).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Onboarding Design

Use when new users must get from "I have just arrived" to "this is useful" before they lose interest. Onboarding is not a tour of features; it is the removal of everything between a new user and the first result they came for.

## The brief first
Something new needs a brief, taken first from the request, the material and this conversation, as far as it matters here: who uses it, in what situation, in what product; what they can do afterwards that they cannot now; which part, where it runs, what is fixed; what the result is. The name of a feature is none. **Thin brief:** first the desk research, planned and done, then findings with sources and a proposal with reasons; only then ask what is left and the user alone knows, never what a search or the trade answers, a later step needs, or no professional would choose. One to four questions a round, the weightiest first, as choices to click where a tool allows it, else by number and letter, your own choice first, "you choose for me" last. Stop and wait: no draft, no file. Several steps: name them, have them confirmed, stop where one rests on a choice. **No questions** when the user wants none (assumptions then stand first), the brief is settled, or the job is small and clear: one text, one state, a named change, a review.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-onboarding-design.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## Project limits
Use without asking what the project has said about its technology and design system (this conversation, instructions, workbook, engineering documents, library, tokens, guidelines). A confirmed hard limit is kept, or named with its source; an unknown one is a question, never a limit or a promise. From the system take a part, then a variant, then extend it, and only then something new, with the reason. Names and values come from the source; what was not seen is not claimed. Nothing there: go on, ask only where the answer changes the result, set up no system unasked. "Forget the limits" stays free and says what it would need. More: `xnm-technical-input-to-design`.

## In real use
After saving, deleting or sending, a person sees where it stands as far as that is confirmed: on its way, done, refused, not known. Accepted or sent is never shown as done; what is confirmed is said plainly, with no waiting state nobody needs. The earlier place is as it was, and there is a way on. What others must not learn is protected by the design itself (who sees or hears it, what stays on the device, who gets it), not by a note. Unasked, think through what this task can really meet: nothing there, loading, failed, too much, not allowed, broken off, no answer after a change. The three to seven that matter go into the result as a variant, a state or a short note, not as a screen each; a first idea gets two or three in a line. Name what a service would have to offer for it; invent nothing it does not. The whole list: `xnm-abnormal-case-finder`; how a state looks and reads: `xnm-states-and-feedback-design`.

## Inputs
- Who arrives, from where, with what intent and what expectation set by the page or person that sent them.
- The first valuable outcome for each kind of user, and how the team knows it happened (an event that can be measured).
- What the product truly needs before it can deliver that outcome (account, data, connection to another service, payment).
- Funnel numbers, if any: arrival, sign-up, each setup step, first value, return in the first week.

## Process
1. **Define first value** per user type as an observable event ("sent the first invoice"), and measure today's time and steps to reach it.
2. **Map everything between arrival and first value** and classify each step:
   | Step is | Do |
   |---|---|
   | Needed for first value | Keep; make it as light as possible |
   | Needed later | Defer to the moment it is needed |
   | Needed by the business, not the user | Defer or make optional; explain if kept |
   | Not needed | Remove |
3. **Choose how to get data in fast:** a sample project, a template, an import, or sensible defaults, so that the first screen is never empty.
4. **Let people try before they commit** where the product allows: use without an account, or create the account at the moment there is something to save.
5. **Ask a few questions only if the answers change what happens next** (role, goal), and show that they did.
6. **Teach in context, not in advance.**
   | Pattern | Use when | Avoid when |
   |---|---|---|
   | Empty state with one action | The area has no content yet | It lists every feature |
   | Inline hint at the point of use | A control is new or non-obvious | It covers the thing it explains |
   | Checklist of 3 to 5 setup tasks | Value needs several separate steps | Tasks serve the business, not the user |
   | Short guided action (do it for real) | One core action defines the product | It is a tour of buttons |
   | Carousel or video before use | Almost never | The product could be tried instead |
   Every piece of guidance can be skipped and found again.
7. **Mark first value** when it happens: confirm it, and point to the next step that builds a habit (invite, schedule, connect).
8. **Plan the return:** what brings the user back in the first week, tied to their own activity; see `xnm-notification-design`.
9. **Plan re-onboarding:** new features for existing users, users who return after months, users who joined an existing team and skipped setup. A feature nobody uses, or used once and then dropped, a trial, a guest: read `references/adoption.md`.
10. **Set the measures:** time to first value, completion of each step, first-week return; and a test plan with `xnm-usability-test-plan`.

## Rules
| Code | Rule |
|---|---|
| ONBD-01 | First value is defined as a measurable event for each user type |
| ONBD-02 | Every step before first value is needed for it; all else is deferred or removed |
| ONBD-03 | The first screen after sign-up is not empty: it holds a sample, a template, an import or one clear action |
| ONBD-04 | Guidance appears where and when it applies, is skippable, and can be found again |
| ONBD-05 | Permissions, payment and invitations are asked at the moment of need, with the reason |
| ONBD-06 | Questions asked during onboarding visibly change the experience |
| ONBD-07 | Progress through setup is saved; leaving and returning resumes it |
| ONBD-09 | Use is counted among those the feature is meant for, step by step; the reason for leaving is asked, not guessed |
| ONBD-10 | Leaving, pausing and turning off are as easy as beginning |
| ONBD-08 | People who join an existing workspace get an onboarding of their own |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| First value | "User completes onboarding" | "User sends a first invoice to a real client" |
| Before value | Five-screen carousel, account, email verification, profile, team invites, then an empty dashboard | Template invoice open and editable in the first minute; account created on Send |
| Questions | "Company size? Industry? Phone?" with no visible effect | "What do you want to do first?" opens the matching template |
| Teaching | Tour that points at twelve buttons | One hint on Send the first time an invoice is ready |
| Checklist | "Follow us, rate the app, upgrade" | "Add your logo · Connect your bank · Send your first invoice" |
| Later | Nothing after day one | New feature introduced at the moment it becomes relevant; a lighter path for invited team members |

## Output
```
# Onboarding design – <product> – <date>
## User types, where they come from, what they expect
## First value per type (event) · current time and steps
## Step map: step · needed for first value? · keep / defer / remove · reason
## First-screen content: sample, template, import or action
## Guidance plan: moment · pattern · copy · how to find it again
## Moment of first value and the next step offered
## Return plan for the first week
## Re-onboarding: new features, returning users, invited members
## Measures and test plan
```

---

## File: `references/adoption.md`

# Not used, used once, gone quiet

For: why does nobody use this feature, how do more people get into it, returning after a long gap, trial, guest. The first run itself: the skill.

## Where does it stop?
Count people, not events, and only **those it is meant for**. A share of everybody says little when many have no use for it.

| Step | Lost here means | Look at | Do |
|---|---|---|---|
| has the need | not for them | who is left | take them out of the count |
| knows it | not seen, or name says nothing | place, word | show it **where the need arises**, once |
| believes it is worth it | value unclear, seems like work | what is said beside it | show the result, an example with their own things |
| begins | effort or fear at the start | first step | less at first, try without consequence |
| gets the result | breaks in the middle | errors, waiting | repair; before any promotion |
| comes again | value once, or the need is rare | how often the need itself comes | a rare need is no failure |

The weak step is the one that loses most **against the step before**. Why people stop is not in the numbers: talk to a few who stopped there (`xnm-user-interviews`). More people sent into a step that breaks brings more broken attempts.

**Then possible answers, also:** leave it, it serves the few well · take it away, it serves nobody · make something else simpler. More attention is the last idea, not the first.

## Ways of telling
| Way | Fits | Price |
|---|---|---|
| line or button in the moment of need | nearly always | has to be found in the flow |
| empty place that says what belongs there | first use | gone afterwards |
| mark "new" at the place | people pass by daily | goes away by itself |
| doing it once for real, guided | one act carries the product | only if skippable |
| tour, cards, video before use | seldom | interrupts, forgotten |
| window for everybody | something changes for everybody, or they must decide | wears out quickly |

In one study with 70 people and four phone apps, those who read the cards at the start did no better in the tasks than those who skipped them, and found them harder (Nielsen Norman Group, *Mobile Tutorials*; *Research*, small, four apps). So a tour is a guess to be tested, not a cure. A refusal holds; the same thing is not shown again next week.

## Before one has an account
**Guest:** what can be done without, what is kept, for how long; the account is offered when there is something to keep, and takes it over. **Trial:** ends after the task has come round once, not after a round number of days; says before the end what stays, what goes, what it will cost. No card, or say why and remind. **Invited:** comes into something that exists; own short way.

## Back after a long time
They know the product and come with a task. Take them to **the start of that task now**, with their old things as a base. Signed in again as easily as protection allows. What has changed stands where it matters, one line. What they had left open: still true? Not the whole onboarding, no wall of news, no reproach.

## Coming again, honestly
A message needs an event of theirs ("The book you waited for is back"), not our wish to see them. Leaving, pausing and turning off are as easy as beginning. Reasons people give when they leave are answered with what they name (pause, smaller, cheaper) **beside** the way out, not before it.

## Measure
First value and the time to it (from arrival to the event, middle and the slow quarter) · used again within the natural rhythm of the task · of those it is meant for. Beside it something that must not get worse: support, turned off, left. Definitions: `metric-record.md` in the references of `xnm-ux-metrics-heart`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
