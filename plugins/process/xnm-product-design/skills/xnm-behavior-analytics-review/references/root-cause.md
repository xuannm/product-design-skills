# A figure moved. Why?

Read with `xnm-behavior-analytics-review` when a measure rose or fell and somebody asks for the reason. Work from cheap to dear, and stop where the question is answered. Examples are invented.

**Something may be broken now** (payments, sign-in, safety): say so first and hand it to those who can look at once. The analysis follows.

## 1. Pin it down
One sentence: which measure, from what to what, since when, against what. "Orders per visitor fell from 3.1% to 2.6%, week of 4 May against the four weeks before."
- **Is it a move at all?** Beside the usual ups and downs of the last 8 to 12 periods, and the same weekday or season. Within them: say so and stop. A very bad week is followed by a normal one without anybody's doing.
- **When did it begin?** The day, better the hour. A step points to an event; a slope to people or habits.

## 2. Is it the counting?
`reading-numbers.md`. Counting is the usual suspect when it begins with a release, touches one platform, or falls to nearly nothing. Second source: the ledger, the server, support.

## 3. Where in the reckoning?
Take the measure apart along what **really adds up or multiplies** (`north-star-and-tree.md` in the references of `xnm-ux-metrics-heart`) and follow the branch that carries the change.
- Product of factors, such as visitors × share that buys × worth of an order: `product_numbers.py factors`.
- Two parts can hide each other: visitors up, share down, total flat is two findings.

## 4. Who, or who came?
Split by what **existed before the change**: platform, version, source, new or known, country, plan. For a share `product_numbers.py split` parts the change exactly into two:

| Part | Means | Leads to |
|---|---|---|
| **inside the groups** | the same kind of people behave differently | product, price, fault, outside event |
| **who came** | other people than before | campaign, source, season. A redesign answers nothing here |

- Compare what a group **adds to the change** with its size. The group with the greatest fall can be too small to matter.
- Every group fell alike: the cause is common to all; stop splitting. One fell and the rest did not: the cause has to explain **both**.
- Total against all groups: report the groups.
- Twenty splits always show a "worst" one. What was found by searching is checked on other days or a second source before it is told.
- Not by what the change itself has altered, such as "those who finished".

## 5. What happened at that time?
Line up releases, flags, prices, campaigns, faults, competitors, holidays, law. Then test each candidate against the facts, in a table:

| Candidate | Began on the day, or after the delay this cause would need? | Hits only those who fell? | Explains the size? | Would also have moved | Did it? |
|---|---|---|---|---|---|
| New address form, 4 May | yes, 14:00 | yes, phones | yes: 71% to 58% at that step | errors on the postcode | up four times |
| End of the campaign, 1 May | no, 3 days earlier | no, all sources | a fifth at most | visitors | down 6% |

**Who lived with the change and did not move?** Look for the group that had it for the whole time the measure counts, and for the group that never had it. The first held steady: the favourite is weakened, and this is often the shortest proof for a room. The measure ripens over weeks: list which entry groups had the change in all, some or none of that time.

The delay is stated before looking, with its reason: a new price reaches cancellations only at the next renewal. A candidate that fails one of the first three is out or carries only a part. **Look for the one thing that would speak against the favourite.** Two causes at once are common: say what each explains and what remains unexplained.

## 6. How sure
| Word | Needs |
|---|---|
| **Shown** | taken back or switched off and the figure returned; or a split by chance; or the fault reproduced and its count covers the size |
| **Likely** | passes all tests above, the others fail |
| **Possible** | fits in time only |
| **Not known** | say what was ruled out, and the one look that would tell |

"Why" that lies in people's heads is not in the log: five talks with those who stopped (`xnm-user-interviews`).

## Answer
What moved and by how much, where it sits, the cause with its word, what was ruled out, what to do now and what would prove it. A share fell: say also what the number of people behind it did.

**Before it goes out,** hold every figure of the text against its table: same group, same weeks, same base. A range ("45 to 48") covers every group the sentence speaks of, or names the one that is outside.

**Example.** "Likely the new address form. The share that orders fell by 0.5 points; 0.4 of them come from phones, inside the group and not by other visitors. It began on 4 May at 14:00 with the form, and postcode errors rose four times. The end of the campaign explains at most 0.1. Switch the form back for half of the phones today: if it is the form, their share returns within two days."

**Sources:** change of a share by groups and by mix, and totals that run against their parts: "Making sense of KPI changes", Towards Data Science; its parts only come near the total, ours add up (half and half between the two periods). Parts that reckon and parts that influence: Mixpanel, "Metric trees best practices". The tests of a candidate follow the usual questions for a cause (V3 in `validity.md` of `xnm-research-review`); the words for how sure are ours.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
