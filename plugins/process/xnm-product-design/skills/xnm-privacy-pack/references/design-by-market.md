# Designing for several markets: privacy

For any skill that designs, writes or specifies a flow with personal data. Legal details and sources: `law-and-standards.md`. This page helps to prepare a design and the questions for counsel; it does not say that a design is lawful.

## 1. Settle before the first screen
Where the people are (not the company) · their ages, and whether children are likely · which data, and which of it is sensitive · each purpose in one plain sentence · who receives it · whether a system decides or a model learns from it. What is unknown is written down as an assumption with an owner. An item without a purpose today is left out.

## 2. One base, few variants
Build one strict base for all markets. Make a variant only where a law fixes the words, the age, the default or a deadline, or where the strict form would harm the task. Each variant records: market, what differs, the row in the law page, the text ID, who confirmed it.

- **Base:** one choice per purpose, nothing chosen beforehand, yes and no alike, the reason at the place, protective defaults, everything changeable in one place, evidence kept.
- **Usually differs:** age limits and who agrees for a child · whether statistics need a yes or only a way to object · the opt-out signal · the deadlines shown for a request · the notice before an automated decision · how fast people are told of a leak.
- **Which market applies** is decided by stated rules (residence in the account, shop, place), not by language. Unknown or contradictory: the base. A traveller does not lose a choice already made.

## 3. The moments and their states
| Moment | Base design | States that are often missing | Market changes it |
|---|---|---|---|
| Collecting | What, why, who receives it: one or two sentences beside the field or before the button | Optional left empty · another person's data entered · purpose changed later | India: the notice stands by itself. Vietnam: sensitive data is named as such |
| Consent | One switch or question per purpose, off; "Allow" and "Don't allow" alike | Partly agreed · closed without a choice (counts as no) · withdrawn in the middle of a task · old text version | Vietnam, EU, California: no default, silence or closing is not a yes |
| Cookies and trackers | Accept and refuse on the first layer; nothing optional loads before | Signal from the browser present · refused, and the page still works · choice changed later | UK: statistics may start with a way to object. US states: opt-out, signal honoured and shown |
| System permission | Asked when the feature is used, after one sentence on the benefit | Refused · only this time · approximate place · taken back in the system settings | Hardly; the platform decides |
| AI on people's data | What goes to the model, whether it trains, a switch for training apart from using the feature | Training refused, feature still works · deleted from the history but already learned: say so | China: separate consent for sensitive content |
| Decision by a system | Before: that a system takes part, what for, what it looks at. After: the result, the main reasons, correct data, ask a human | Refused with a reason · data disputed · under review by a human · opted out: the other way and its duration | California and Colorado from January 2027, Vietnam, UK, EU: who may refuse and who may appeal differs |
| Children | Age only as exact as needed; the most protective defaults; words for the youngest likely reader | Bracket received from the store · parent refuses or withdraws · child turns the limit age · adult taken for a child, with a way to contest | Limits of 13, 14, 15, 16 or 18; Vietnam: from 7 the child agrees too |
| One place for all choices | Every consent, permission, recipient and request with its state; a change works at once | Request received, in work, extended with a reason, done, refused with a way to complain | Deadlines, see the law page |
| Deleting | What goes, what stays, why, until when; no harder than signing up | Open order, balance or dispute · shared content · taken back within the grace period | Deadlines; duties to keep |
| Leak of data | What happened, which of your data, what we did, what you do now | Person cannot be reached · account locked · no evidence of misuse yet | Vietnam: 72 hours for location, biometric, bank and credit data |

## 4. Weigh it like a designer, not only like a lawyer
- **Does it fit the context?** People judge a flow of data by the setting it came from (Nissenbaum, contextual integrity). Data given to a doctor and shown in an advertisement surprises, whatever the notice says.
- **Notice at the right time, in the right channel, with a real choice** beats a complete text at sign-up (Schaub and others, "A Design Space for Effective Privacy Notices", 2015).
- **Fewer questions, better answers.** A second request for the same thing wears people down. Before adding a dialog, ask whether the data can go.
- **Measure understanding, not agreement.** Ask people afterwards what they allowed and how to undo it. A higher rate of yes is not a success by itself.

## 5. Hand over
A table: moment, market, what is shown (text ID), default, choices, what is stored as evidence, row in the law page, open question, who answers it. No row says "compliant".

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
