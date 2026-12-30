# xnm-nonfunctional-requirements

> Turn quality words (fast, secure, reliable, easy to use) into measurable non-functional requirements with a scenario, a target and a way to verify. Use before a specification is signed off. Not for what the solution must do (use xnm-requirements-analysis) or reviewing a finished design for accessibility (use xnm-accessibility-review).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Non-Functional Requirements

Use to turn quality words into requirements someone can test. A non-functional requirement says how well the solution must do what it does, under which conditions.

## Industry
No industry knowledge stands here. If the request names or shows an industry or topic (`--fintech`, `Industry: health`, the product itself), apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-nonfunctional-requirements.md`, or else its `references/domain-brief.md`. The stricter rule wins, each problem is reported once, the packs are named. No pack: go on, say so, and list what a specialist should still check. Ask once, and only if the industry is unclear and would change the result.

## The answer
- **Conclusion first**, then the evidence that carries it, what has to be decided and by whom, and what to do next. In the user's language and the form asked for.
- **For its reader.** Who decides gets the verdict, the risk and the choice; who designs gets what to change, where and why; who builds gets values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **Deep by default.** Unless the user wants it quick or normal, cover every case, state, source and check that what was asked for touches. Depth adds no result nobody asked for.
- **As long as the job needs.** A question gets an answer, a quick look a short list. The template is for a report that is asked for or that several people work from; leave out its empty parts, the request repeated and the work done.
- **Always in:** the evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check does not hold up a yes.
- Close with one next step in one line, as a sentence the user can send back; none for a bare result, never a list or a skill name.

## Inputs
- The functional scope (requirements, use cases or a process model), the users and where they use the product, known volumes, existing service levels, contracts, and the standards the organisation follows.
- Ask engineering and operations for current figures. Never propose a target as if it were known.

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
3. **Take targets from a source**: a current measurement, a contract, a standard, a business figure, or a decision by the owner. If nobody has a figure, write the requirement with the target `TBD`, say what would be needed to set it (a baseline measurement, a benchmark, a decision), and list it. A guessed number that looks official is worse than a visible gap.
4. **Attach each requirement** to what it applies to: the whole solution, a use case, a step or a screen. "Fast" for a search and for a monthly export are different requirements.
5. **Look for trade-offs** between requirements (stronger sign-in against quicker access; richer pages against load time; longer retention against privacy) and put each in front of the people who decide.
6. **Give IDs** `NFR-<FEAT>-<nnn>` and a priority. State which are constraints (must be met for release) and which are goals.

## Checks
| Code | Check | Level |
|---|---|---|
| NFR-01 | Every requirement has context, stimulus, response, measure, target, verification, source and owner | M |
| NFR-02 | No quality word stands without a measure ("fast", "secure", "user-friendly", "scalable", "robust") | M |
| NFR-03 | Every target comes from a named source or is `TBD` with the way to set it; none is guessed | C |
| NFR-04 | Each measure says for which share of cases it holds and under what load or conditions | M |
| NFR-05 | Every category is marked applies, does not apply or not known | m |
| NFR-06 | Each requirement names what it applies to | M |
| NFR-07 | Each requirement says how it will be verified, by a method that exists for this team | M |
| NFR-08 | Trade-offs are listed with who decides | M |
| NFR-09 | Legal and standards items are listed as constraints to confirm, with no conclusion of compliance | C |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Performance | "Search must be fast." | "NFR-SRCH-001 With 200 concurrent users and 2 million products, 95% of searches show the first results within 1.5 s on a mid-range phone on 4G. Verified by load test. Source: current p95 of 2.8 s (ops dashboard, Dec); target set by the product owner." |
| Availability | "The system must always be available." | "NFR-ORD-004 Ordering is available 99.9% of each month, 06:00–24:00 local time, outside announced maintenance. Verified by uptime monitoring. Source: support contract §4." |
| No figure | "Pages load in 2 seconds." (nobody measured anything) | "Target TBD. Needed: a baseline from analytics for the five main pages, then a decision by the product owner." |
| Usability | "Easy to use." | "NFR-RFD-002 8 of 10 first-time customers ask for a refund without help in under 3 minutes. Verified by `xnm-usability-test-plan` (quantitative mode)." |
| Scope | "Supports all browsers." | "The two latest versions of the four browsers that make up 97% of visits (analytics, last 90 days), listed by name." |

## Output
```
# Non-functional requirements – <feature or product> – v<n> – <date>
Sources: … · Packs applied: <list or none>

## Categories
| Category | Applies / Does not apply / Not known | Reason or question |

## Requirements
| ID | Category | Applies to | Context | Stimulus | Response | Measure and target | Verification | Source | Owner | Priority |

## Targets still to set
| ID | What is needed to set it | Who |

## Trade-offs and open questions
| # | Between | Options | Who decides |
```
Accessibility and privacy items are taken further by `xnm-accessibility-review` and the privacy pack; measures of user behaviour by `xnm-ux-metrics-heart`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
