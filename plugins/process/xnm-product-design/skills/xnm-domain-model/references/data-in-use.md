# Data: good enough for what, from where, whose?

Read when a decision, report, rule, move to a new system or AI feature rests on data that exist, when two lists show two figures, or when nobody knows where a value comes from. Structure and keys: `erd.md`. What the law allows: `xnm-privacy-pack`, where it is there.

## Method
1. **Use first.** Data are not good or bad, but good enough for a use or not. Name the use, the few fields it hangs on, and what a wrong, missing or late value does there. An address for a statistic and for a delivery need two standards.
2. **Ask on six sides,** only those that matter for the use, each as something that can be counted:

   | Side | Test, for example | Trap |
   |---|---|---|
   | There | Share of returns with a reason | Filled in with "other", "-", 01.01.1900 |
   | True | Compare a sample with the thing itself | Right form, wrong content: only the world shows it |
   | In the right form | Date, code, unit, range | Says nothing about true |
   | Once | Same person, two records | Merging two different people is worse than a double |
   | Agrees | Paid here, open there | Different moments or definitions, no fault at all |
   | In time | How old is it when it is used? | Date of entry taken for the date of the event |

   The line between good enough and not is set by the owner of the use, from what a mistake costs. A total over all sides hides the one that matters. Who is missing from the data as a group? That is a finding, not a percentage.
3. **Follow it back** for each field that matters: who enters it, when, why, what do they gain by doing it well → where it is changed, joined, rounded, shortened → where it is read. At each station: what may be lost or change its meaning? Two figures for one thing: compare definition, moment, filter and source, in that order, before anybody searches for a fault.
4. **One place that counts** for each fact; the others are copies with their age. If two places may change it: who wins, and who hears of it? Nobody decided: open question.
5. **Two owners:** one for the **meaning** (what the word and the values mean, who may change that) and one for the **content** (that it is right, and is put right). "IT" owns neither; it runs the store.
6. **Mend at the source.** Cleaning afterwards comes back every month. Usual causes: the field is mandatory at a moment when nobody can know it · no value for "not known" · the one who enters it has no use of it · two meanings in one field. Remedy in the form (`xnm-form-design`), rule or role, then clean once.
7. **Moving data:** which records, from when · each old value to a new one, and what has none · doubles, open cases, history · who may decide in doubt · counts and sums before and after, and a sample compared by those who know the cases · what happens to what fails, and the way back. A trial with real, permitted data comes before the day.
8. **Requirement:** field, use, test, limit, who sees it when it is missed, and what the system then does: refuse, mark, or go on. Example: "The delivery date is present in at least 98 of 100 closed orders each week. Missing: the order appears in the list of the shift lead and in no average." The figure comes from the owner.

## Checks
| Code | Check | Level |
|---|---|---|
| DOM-16 | Quality is judged for a named use and field, with a count or a sample; "good" and "poor" do not stand alone | M |
| DOM-17 | Form and truth are apart: nothing is called correct because it is valid | M; C for money, rights or safety |
| DOM-18 | For each fact that matters: where it arises, which place counts, who owns meaning and content, or an open question | M |
| DOM-19 | Before a move: every value has a target or a rule, and counts, sums and a sample are compared | C |

## Answer
Verdict: for this use good enough, on condition, not, or not known. Then `| Field | Used for | Side | Found (how many looked at) | Needed, by whom | Cause | Remedy, owner |`, the way of the data, what was not looked at. Never write a share nobody has counted.

**Sources:** the six sides follow the dimensions of DAMA UK as the UK Government Data Quality Hub explains them ("Meet the data quality dimensions", gov.uk), in our words. Tests, traps, owners and moving are our own.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
