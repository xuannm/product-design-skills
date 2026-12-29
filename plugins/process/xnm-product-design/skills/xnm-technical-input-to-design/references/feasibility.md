# Can it be built, what instead, what does a change touch?

Read with `xnm-technical-input-to-design`.

## Three ways to design with limits
| Way | When | How |
|---|---|---|
| **For now** | "for this release", handover, nothing said and the work goes to development | Only what is confirmed. Hard limits hold. Unknown things get a question and a design that does not depend on them |
| **A step further** | "what if we improve it", nothing said and it is early | Conditional things and sensible engineering work, each with what it depends on |
| **Vision** | "forget the limits", "in three years" | Free. Then say what would have to change: technology, devices, data, research. Never dressed as ready to build, and no limits pushed in unasked beyond one honest list |

Say which one you took if it was not said. Often three proposals help: works today · better with this change by engineering · where it could go. Limits are no reason for a dull design: look first at what the need is, then for the strongest form that the platform carries.

## Checking a design
For each part that asks something of the technology, and only these:

| # | Part (screen, element) | Needs | Status | How we know | Depends on | If not | Instead | To ask or measure |
|---|---|---|---|---|---|---|---|---|

- **Status:** Supported, Conditional, Blocked, Unknown, Requires engineering.
- **How we know**, one of four, never more than there is: documented · seen in our product · measured on our device · approved by engineering.
- Blocked needs a source that says so. No source: Unknown.
- From a picture or a Figma file one sees what a design wants, not what the product can do.
- No number for the whole. One blocker is named in the first line, however good the rest is.
- Say what is fine and should stay. If everything is supported: "Yes. Nothing here goes beyond …", and stop.
- A specification does not make something ready for production. Frames a second, memory and battery are measured, not judged from the name of a chip.

Take designs of competitors the same way: that they have it says it is possible somewhere, not here.

## Something else that serves the same need
Ask what it was for, then take the nearest that carries it:

| Was wanted | For | Could be |
|---|---|---|
| blur behind a panel | setting it apart | darker or plainer surface, edge, a still blurred picture made beforehand |
| vibration, none in the device | "it was accepted" | change at the place itself, sound where it may be heard |
| 3D, heavy motion | understanding a shape, character | pictures from a few angles, short film, one moving part |
| live value, none delivered | trust | last value with its time, a way to refresh, "not known" |
| component that is missing | a familiar way | composed from existing ones, or built, with its cost named by engineering |
| step without a network | going on | queue with its state, if it may be sent later; otherwise say so before the work is lost |

Examples for thinking, no rules of a platform. Say what is lost with each.

## Before an interaction is drawn
Can it be done · can the present state be read · **what does the answer confirm: received, done, or nothing** · can it fail, how · can it be stopped or undone · may it be sent twice · how long can it take · what is shown meanwhile · without a network · with an old value · when the service is gone · can somebody or something else change the same thing?

Take only the states that follow: available, disabled, pending, confirmed, failed, timed out, cancelled, not known, not available, old, recovering. A state the documents do not hold is a proposal or a question. After a timeout the honest state is usually "not known", not "failed".

Showing success at once and correcting later: only if it nearly always works, can be taken back, nobody else is misled, and a way to show the correction exists. Not for money, safety, messages to others, or physical things.

## What a change touches
New version, framework, device, display, service, budget, component gone, decision.
1. Before and after, each with its source: `tech_book.py compare old.xlsx new.xlsx`.
2. Follow the IDs: limits, capabilities, services → decisions, requirements → flows, screens, components, tokens, prototypes, handover, tests. With an inventory of the design (`--design`), otherwise ask which screens exist.
3. Two lists: **affected** (names the changed thing or shows it) and **perhaps** (uses something similar; look). For each: what changes for people, what to do, what to test again.
4. New freedom counts too: what was left out because of the old limit, and may come back.
5. Say what the list rests on. Without a full inventory it is not complete, and says so.

Go on with `xnm-design-change-log` for versions of the design, and WF-10 of `xnm-design-workflows` for the whole way.
