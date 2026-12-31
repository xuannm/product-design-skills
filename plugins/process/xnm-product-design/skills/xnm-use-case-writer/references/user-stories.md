# User stories out of what is there

Read when a team works with stories and use cases, requirements or a flow exist. A story is a small piece of work and a reminder to talk; it replaces neither the use case nor the rule. No source yet: `xnm-requirements-analysis` first.

```
US-<FEAT>-<nn>  <what somebody can do afterwards>
As <role in a situation>, I want <what to reach>, so that <what is better then>.
From: UC-… step/branch · REQ-… · rule BR-…
Done when: AC-US-<FEAT>-<nn>-<n> Given … when … then … (the good case, each branch taken in, the refusal)
Not in it: … · Open: …
```

1. **Cut along the use case.** The main flow, thin, from start to end, is the first story; then branches, exceptions and rules, each by itself. Not by screen, layer or profession: "database for bookings" gives nobody anything.
2. **Too large?** Cut by: branch · rule · kind of data · role · by hand first, by itself later. Each piece can be shown to somebody.
3. **A good one** stands by itself as far as possible, leaves the way open, is worth something to somebody, can be estimated by those who build it, is small, can be tested (INVEST).
4. **What belongs to all** (access, speed, privacy, logging) is part of "done" for every story, not a story for later.
5. **Afterwards count back:** every branch and rule of the use case has a story or stands under "not now". A list of stories hides what is missing.

| Weak | Strong |
|---|---|
| "As a user I want a filter so that I can filter." | "As a volunteer at the desk I want to see only tools that are back, so that I promise nobody one that is out." |
| "As the system I want to send a mail" | the person who gets it, and what for; else a rule or a technical task, called so |
| Done when: "works well" | "Given the tool is out, when I open the list, then it is not in it" |

"So that" not in the source: a question, not an invention. Estimates come from the team. Acceptance criteria in depth: `requirements-examples.md` in the references of `xnm-spec-writer`.

**Sources:** INVEST: Bill Wake, "INVEST in Good Stories, and SMART Tasks" (2003). A card as a promise to talk: Ron Jeffries, "Essential XP: Card, Conversation, Confirmation" (2001). Counting back is ours.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
