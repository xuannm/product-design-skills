# xnm-nonfunctional-requirements

> Turn quality words (fast, secure, reliable, easy to use) into measurable non-functional requirements with a scenario, a target and a way to verify. Use before a specification is signed off. Not for what the solution must do (xnm-requirements-analysis) or reviewing a finished design for accessibility (xnm-accessibility-review).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Non-Functional Requirements

Use to turn quality words into requirements someone can test. A non-functional requirement says how well the solution must do what it does, under which conditions.

## Industry
Works for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): also apply each pack that is there, `xnm-<industry>-pack` or an attached file: its `references/xnm-nonfunctional-requirements.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once. No pack: go on, and say in plain words what a specialist should check; the reader never hears of packs. Ask once, and only if the industry is unclear and changes the result.

## The answer
- **Conclusion first**, then evidence, what to decide and who decides, next step, in the user's language. A decider gets verdict, risk, choice; a designer what, where, why; a builder values, states, criteria. Findings and levels stay the same.
- **Documents and files in English,** also when the talk is in another language, unless the project is set up in another one (its instructions, template or present documents) or the user names one; an existing file keeps its language. The reply stays in the user's language; quotes, product texts and what participants read keep theirs.
- **Depth:** once picked, named or handed over it holds; never ask again. None yet, and it is a screen, a document or more: one question to click (`depth.md` of `xnm`), then wait. Quick: what matters most. Standard: all main points, serious ones checked again. Deep: every case, state, source; advised where an error harms people, rights, privacy, money or data, for many linked parts, before a release or handover. One element, "you choose", nobody there: take your own advice. Risks get a close look at every depth.
- **Pictures** of a design only where looks decide. None wanted: none, and no judgement of looks.
- **Short:** each thing once, nothing nobody asked for, no empty parts of a template.
- **Always in:** evidence, risks to safety, privacy or money, contradictions, what could not be judged. Nothing wrong: say so; an optional check holds up no yes.
- Close with one next step to send back, no skill name; none for a bare result.

## Inputs
- The functional scope (requirements, use cases or a process model), the users and where they use the product, known volumes, existing service levels, contracts, and the standards the organisation follows.
- Ask engineering and operations for current figures. Never give a proposed target as if it were known.

## Method
1. **Walk the categories** below against the scope. For each, decide: applies, does not apply (with the reason), or not known (a question). The list is a prompt, not a quota: do not write a requirement for a category nobody cares about.

   | Category | Ask |
   |---|---|
   | Performance | How long may the user wait at each main step, under what load, on what device and network? |
   | Capacity and scale | How many users, records, transactions; at peak; in three years? |
   | Availability and recovery | When must it be usable; how long may it be down; how much data may be lost; how fast must it come back? |
   | Reliability and data integrity | What must never be lost, duplicated or shown out of date? |
   | Security | Who may see and do what; how are people identified; what must be logged? |
   | Privacy | Which personal data, for what purpose, kept how long, removed how? |
   | Accessibility | Which standard and level; which assistive technologies? |
   | Usability | What must a first-time user manage without help; what error rate or completion rate is acceptable? |
   | Compatibility | Which devices, operating systems, browsers, screen sizes, versions? |
   | Localisation | Which languages, scripts, formats, time zones, currencies? |
   | Operations and support | What must be monitored, configured without a release, or done by support staff? |
   | Maintainability | What must be changeable by whom, and how fast (for example a rate, a text, a rule)? |
   | Legal and standards | Which laws, contracts or standards constrain the solution? (List them for counsel; do not conclude compliance.) |

2. **Write each requirement as a scenario with a measure.** A quality word alone is not a requirement. Use this shape:
   - **Context**: the conditions (load, device, network, data volume, user);
   - **Stimulus**: what happens (a user submits a search; a server fails);
   - **Response**: what the solution does;
   - **Measure and target**: the number and unit, with the share of cases it holds for ("95% of searches");
   - **Verification**: how it will be shown (load test, monitoring, audit, usability test);
   - **Source and owner**.
3. **Take targets from a source**: a current measurement, a contract, a standard, a business figure, or a decision by the owner. **Nobody has a figure: propose one to work with**, marked `Proposed` at the number itself, with what it rests on (the present figure, arithmetic from volumes, a standard, common practice) and who confirms it until when. People answer a number with yes, no or another number; an empty field gets no answer, and nobody can price or test it. `TBD` stays only where a wrong figure harms before anyone confirms it (safety, law, money, a promise to customers) or nothing at all supports one: then say what it takes, and what can go on meanwhile.
4. **Attach each requirement** to what it applies to: the whole solution, a use case, a step or a screen. "Fast" for a search and for a monthly export are different requirements.
5. **Look for trade-offs** between requirements (stronger sign-in against quicker access; richer pages against load time; longer retention against privacy) and put each in front of the people who decide.
6. **Give IDs** `NFR-<FEAT>-<nnn>` (one given in the analysis is kept) and a priority (Must / Should / Could / Won't this time). A time limit inside one behaviour belongs to the functional requirement. State which are constraints (must be met for release) and which are goals.
7. **Read it as the one who gets it.** A supplier can price every line, a tester can run every test, and no remark meant for the own team stands in a list that goes outside. A limit cannot be met by a trick: "served or shown a waiting page" passes when everybody waits.

## Checks
| Code | Check | Level |
|---|---|---|
| NFR-01 | Every requirement has context, stimulus, response, measure, target, verification, source and owner | M |
| NFR-02 | No quality word stands without a measure ("fast", "secure", "user-friendly", "scalable", "robust") | M |
| NFR-03 | Every target comes from a named source, or is marked `Proposed` with its basis and who confirms it; `TBD` only for the reasons in step 3 | C |
| NFR-04 | Each measure says for which share of cases it holds and under what load or conditions | M |
| NFR-05 | Every category was looked at; those not known are named | m |
| NFR-06 | Each requirement names what it applies to | M |
| NFR-07 | Each requirement says how it will be verified, by a method that exists for this team | M |
| NFR-08 | Trade-offs are listed with who decides | M |
| NFR-09 | Legal and standards items are listed as constraints to confirm, with no conclusion of compliance | C |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Performance | "Search must be fast." | "NFR-SRCH-001 With 200 concurrent users and 2 million products, 95% of searches show the first results within 1.5 s on a mid-range phone on 4G. Verified by load test. Source: current p95 of 2.8 s (ops dashboard, Dec); target set by the product owner." |
| Availability | "The system must always be available." | "NFR-ORD-004 Ordering is available 99.9% of each month, 06:00–24:00 local time, outside maintenance announced 3 days before, at most 4 hours a month; an outage of the payment provider does not count and is reported apart. Verified by uptime monitoring. Source: support contract §4." |
| No figure | "Pages load in 2 seconds." (nobody measured anything) | "95% of opened pages show their content within 2.5 s on a mid-range phone on 4G. `Proposed`: the usual limit for a good loading time; nobody has measured ours. Product owner confirms on 12 Jan, after a week of measuring the five main pages." |
| Usability | "Easy to use." | "NFR-RFD-002 8 of 10 first-time customers ask for a refund without help in under 3 minutes. Verified by `xnm-usability-test-plan` (quantitative mode)." |
| Scope | "Supports all browsers." | "The two latest versions of the four browsers that make up 97% of visits (analytics, last 90 days), listed by name." |

## Output
```
# Non-functional requirements – <feature or product> – v<n> – <date>
Sources: … · Packs applied: <list or none>

## Requirements
| ID | Applies to | Requirement: conditions, what happens, limit | Test | Basis: source, or Proposed and who confirms | Priority |
Only where a project keeps requirements over several documents: also Serves (BRQ, StR, duty), Owner, Status (Draft / Verified / Validated by / Agreed in v<n> by <name, date> / Deprecated).

## To settle
| ID | Proposed value, or what a TBD needs | With whom | Until |

## Trade-offs
| # | Between | Options, with the one advised | Who decides |
```
Categories that do not apply or are not known: one line below, not a table.
Accessibility and privacy items are taken further by `xnm-accessibility-review` and the privacy pack; measures of user behaviour by `xnm-ux-metrics-heart`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
