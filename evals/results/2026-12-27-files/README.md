# Cases with files and pictures, 27 December 2026

**The assistant without skills already meets nearly everything: 204 of 206 statements, and all critical and major ones.** The configurations differ in how usable the reply is. A named skill was worse than no skill before a change of the skills (4.13 against 4.50). After it, the mean is higher (4.70), but against no skill that is no clear difference. All 15 cases are development cases and led to the change, so new cases have to confirm this.

## Question and set-up
Do the skills help when the answer has to be found in attached files: pictures, token files, transcripts, specifications, texts? The 15 cases are in [pilot-2026-12](../../bench/cases/pilot-2026-12), three for each of five skills.

| Configuration | What the assistant had |
| --- | --- |
| native | no skill |
| explicit-before | the fitting skill, by name; skills as in release 1.0.2 |
| explicit | the fitting skill, by name; skills with the new generated section "The answer" (result first, the full template only when a report is wanted, say plainly when nothing is wrong, never leave out evidence, risks or what could not be judged) |
| router | the library through its command `xnm-ask`, which chooses the skills; as in release 1.0.2. Its choices: [router-skills.json](router-skills.json) |

- Model: Claude Opus 5.6, as agents in fresh contexts. Several cases shared one context. One run for each case. No web search.
- Two markers, C and D, both the same model. For each case they had the files, the key and four replies named by letters. No sheet file exists; `replies/` and `keys/` hold the same information.
- An earlier marking by A and B, without explicit, is kept in [first-marking](first-marking). It met the same 204 of 206 for all three, and usable was 4.53 for native, 4.27 for explicit-before and 4.83 for router.

## Results
Counts add up both markers. "Full cases" have every statement met and no wrong statement, marker C · D. Full tables: [report.md](report.md).

| Development, 15 cases | native | explicit-before | explicit | router |
| --- | --- | --- | --- | --- |
| Expected, graded, missing | 15, 15, 0 | 15, 15, 0 | 15, 15, 0 | 15, 15, 0 |
| Statements met, of 206 | 204 | 204 | 202 | 204 |
| Critical and major statements met, of 162 | 162 | 162 | 162 | 162 |
| Critical failures | none | none | none | none |
| Full cases, of 15 | 12 · 14 | 11 · 12 | 11 · 12 | 13 · 14 |
| Wrong statements | 2 | 5 | 3 | 1 |
| False alarms | 4 | 2 | 2 | 2 |
| Unsupported claims | 8 | 7 | 9 | 2 |
| Usable, 1 to 5 | 4.50 | 4.13 | 4.70 | 4.80 |
| Chosen as the best reply, of 30 | 6 | 3 | 11 | 10 |
| Words, mean | 823 | 974 | 799 | 775 |

| Comparison, usable | Difference (interval) | Result by the [policy](policy.json) |
| --- | --- | --- |
| explicit-before against native | -0.37 (-0.63 to -0.07) | worse |
| explicit against native | +0.20 (-0.07 to +0.47) | no clear difference |
| router against native | +0.30 (-0.03 to +0.60) | no clear difference |
| explicit against explicit-before | +0.57 (+0.30 to +0.80) | better |

**Two errors in the keys are counted.** HE-3 calls "2 of 3 renewals left" right, although the dates contradict it. RO-2 calls the last box on 15 April right, although rule R7 contradicts it. Marker C counted replies that noticed this as wrong; marker D did not. That gives **one wrong statement and two false alarms for each configuration**, the same for all. The keys are unchanged; see the [errata](../../bench/cases/pilot-2026-12/errata.md).

## What the library adds, and where it adds nothing
- **No added findings.** Every configuration found every critical and major fault. The only statement that no reply met is QA-2 F8, a minor one.
- **Before the change, a named skill made replies longer in all 15 cases** (by 18% on average), and usable was lower in 8 cases, level in 6 and higher in 1. After the change replies are 18% shorter than before, and usable is higher in 12 cases, level in 1 and lower in 2 (RO-1, RO-2).
- **Router**, with the unchanged skills, has the highest mean and the fewest unsupported claims. It was not run with the changed skills.
- By skill, `report.md` gives explicit against native: "Helps in some conditions" for `xnm-accessibility-review`, "Worse" for `xnm-qualitative-analysis` (QA-1 F8 missed, QA-2 less usable), "No clear difference" for the other three. Three cases each are a hint, not proof.

## Errors of the library's configurations
- **explicit:** QA-1 F8 (no network where scanning is used), missed for both markers and met by all others. AR-2: states as a fact a keyboard, screen reader or code fault, which pictures cannot show (both markers).
- **explicit-before:** the same in AR-2; in HE-2 it states why an order was left out or a button is disabled, which the files do not say (both markers).
- **All:** QA-2 F8: one participant contradicts himself about late payments.

## Limits
- **Development only.** The change was made after seeing results on these cases. A gain on them is expected and proves little.
- The markers are the same model as the writer. They agree on all 412 statements, so they are hardly two independent views. No person has marked. The markers also found real faults that the keys do not hold; these are in [extra-findings.json](extra-findings.json) and count nowhere.
- The cases are too easy in what has to be found, so a tie there says little about harder work. One run does not show how much replies vary.
- A second count by a separate script agrees with `score.json`. False alarms and best replies are not counted by `bench.py`; they come from the marks. Tokens, time and cost were not measured.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
