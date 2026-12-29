# Heuristic evaluation: worked examples and severity guide

Read with `xnm-heuristic-evaluation`. The examples use an invented app for collecting parcels from lockers.

## Setting the level

Rate three factors, then combine them. Do not start from the number.

| Factor | Low | Medium | High |
|---|---|---|---|
| Frequency: how many users, how often | An unusual path, or a small group | Many users, sometimes | Most users, in a main task |
| Impact: what happens to them | Brief hesitation | Lost time, a wrong belief, a repeated step | Task fails, data or money lost, harm |
| Persistence: once they know | Avoided after the first time | Workaround needed every time | No workaround |

| Level | Typical combination |
|---|---|
| 4 Catastrophe | High impact with medium or high frequency; or any risk of irreversible loss or harm, whatever the frequency |
| 3 Major | High impact but rare; or medium impact that most users meet and cannot learn around |
| 2 Minor | Medium impact, occasional or learnable; or low impact that everyone meets every time |
| 1 Cosmetic | Low impact, noticed by few, fix only if time allows |
| 0 | On reflection, not a usability problem |

When in doubt between two levels, state both and what would decide it ("3 if the owner usually answers within the hour, 4 if it takes days").

## Worked findings

**1. Success shown before it is true**
- Where: the screen shown right after "Open locker".
- What the user meets: a green tick and "Locker open" while the app is still waiting for the locker to answer.
- Why: the system reports a state that does not exist yet (N1, visibility of system status). The user pulls at a door that is still locked, or walks away believing the parcel is released.
- Level: 4. Every user meets it; when the locker does not answer the parcel is not collected and the user finds out late; it recurs on every collection.
- Direction: show "Opening…" until the locker confirms, then the result, including failure and what to do.

**2. An irreversible action one tap away**
- Where: Settings, "Forget all saved lockers".
- What the user meets: one tap clears every saved location; no confirmation, no undo.
- Why: error prevention (N5) and user control (N3). A slip in a settings list destroys a setup the user built over months.
- Level: 4 despite low frequency: the loss cannot be undone.
- Direction: undo for a period, or a confirmation that says how many lockers will be removed.

**3. Status with no age**
- Where: the parcel list, "Ready to collect" label.
- What the user meets: a status with no time of last update.
- Why: N1. The user cannot tell a current fact from a stale one, and learns the difference only by travelling to the locker.
- Level: 3. Most users, in the main task; the cost is a wasted trip; it cannot be learned around.
- Direction: show when the status was last confirmed, and mark stale items.

**4. Code to remember**
- Where: collection screen.
- What the user meets: a six-digit code shown on one screen that must be typed on the locker after the app has moved to another screen.
- Why: recognition rather than recall (N6): the user must carry the code in memory or go back and forth.
- Level: 2. Everyone meets it, the cost is seconds, and users learn to write it down.
- Direction: keep the code visible until the locker confirms.

**5. A finding that should be dropped**
- Draft: "The home screen has too much white space (N8)."
- Check: N8 is about content that competes with what the task needs, not about how full the screen looks. No task is slowed. This is taste: drop it, or pass it to `xnm-visual-design-review` with a principle and an effect.

**6. A finding that belongs elsewhere**
- Draft: "The notification switch is too small (N5)."
- Check: size is measurable against the platform minimum. Report it once, in `xnm-mobile-app-audit` or `xnm-accessibility-review`, with the measured value. Keep the heuristic report for judgement.

## Common mistakes

- **Listing heuristics, not problems.** Going through N1 to N10 and writing one line each produces a form, not an evaluation. Start from the tasks.
- **One finding, many screens.** "Inconsistent buttons" hides five different problems with different fixes. Locate each.
- **Double counting.** The same cause reported under N4 and N6 inflates the count. One finding, one main heuristic.
- **Severity inflation.** If more than a third of the findings are level 3 or 4, re-rate: the scale has stopped discriminating.
- **Only negatives.** Record what works, with the heuristic it satisfies, so that a redesign does not remove it.
- **Certainty.** The result is expert judgement. Write "likely", say what would confirm it, and recommend the user test that would.