# Does it do what was decided?

Read when the question is not whether the build **looks** like the design but whether rules, rights and promises that were written down really work. Links between documents and screens: `xnm-spec-traceability`. People trying it: `uat.md`.

A rule can be written, drawn, linked and still not hold: the button is hidden, and the address behind it is open.

1. **Collect what was decided,** each with source and version: rules and limits, who may do what, what must never happen, what is kept, sent, deleted, told. Also what the texts of the screens promise ("we delete it after 30 days"). Two sources disagree: a question to the owner, no fault of the build.
2. **For each, what would one see if it did not hold?** Then try exactly that, not the good case:

| Decided | Try |
|---|---|
| only role A may | as B: is it hidden, **and** refused when called by its address, an old link, export, search, the interface for other programs? |
| only one's own records | a second test account, the number of the other one's record |
| limit, term, amount | just below, on it, just above; split in two; two at the same moment |
| approval by another person | approve one's own; change it after the approval |
| cannot be undone, is deleted, is stopped | look again afterwards: list, search, export, mail, the other device |
| is logged, is told | do it, then look for the record, the message |
| no longer valid | with a page that was open before the change |

3. **One status each, with evidence** (build, account, step, what came back):

| Status | Means |
|---|---|
| **Holds** | tried, the forbidden way too |
| **Only on the surface** | the screen obeys, what lies behind does not |
| **Differs** | something else happens |
| **Not built** | no trace |
| **Built, never decided** | it does something nobody wrote down. Ask, do not delete |
| **Not tried** | and what is missing: account, data, access. Never counted as holding |

4. **From code:** where a rule is enforced can be read (file and line). It shows the intention of the code, not that it runs in this build: "read, not tried".
5. **Level by harm:** rights, money, personal data or safety only on the surface: C, to its owner the same day. Then who puts what right: the build, the document, or a decision that is missing.

**Within bounds:** a test environment, one's own test accounts, invented data, with the yes of whoever runs it. No attempts on live data of others, no searching for ways in beyond the list. This is no security test and does not replace one; say so in the report.

```
Build · sources with version · tried: n of m
| ID | Decided (source) | Tried how | Seen | Status | Level | Who puts what right |
Not tried, and why · questions to the owner
```
Defects go on in `acceptance.md`.

**Sources:** rights checked by the service and not only by the screen, refused unless granted, somebody else's record by its number: OWASP Top 10 (2025), A01 Broken Access Control, and the Authorization Cheat Sheet. The statuses and the table of tries are ours.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
