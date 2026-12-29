# Results of 27 December 2026

Six cases, three runs each with the library and three without: 36 answers. Model for every answer and every mark: `claude-opus-5-6`. Library: `product-design-skills` at `895b8ef`.

**With the library 165 of 174 outcome statements were met, without it 155 of 174. The gain is in how the answers report, not in the faults found, and in one case the library did worse.**

| Case | Statements | With library, runs 1 · 2 · 3 | Without, runs 1 · 2 · 3 |
| --- | --- | --- | --- |
| `accessibility-review` / `signup-form` | 11 | 10 · 10 · 10 | 9 · 8 · 8 |
| `mobile-app-audit` / `money-transfer-fintech` | 11 | 11 · 11 · 11 | 10 · 10 · 10 |
| `translation-check` / `strings-with-seeded-errors` | 10 | 10 · 10 · 10 | 10 · 10 · 10 |
| `abnormal-case-finder` / `password-reset` | 10 | 10 · 10 · 10 | 9 · 9 · 9 |
| `usability-test-plan` / `fix-a-draft-plan` | 8 | 6 · 7 · 7 | 8 · 8 · 8 |
| `states-and-feedback-design` / `orders-table` | 9 | 7 · 9 · 9 | 6 · 6 · 7 |

The totals leave out the one convention statement (naming the fintech pack), which cannot be met without the library.

The six cases were chosen before the runs: cases with an input file and at least eight statements, each from a different plugin or a different kind of work.

## Where the library did worse
- `usability-test-plan`: 6, 7, 7 of 8 against 8, 8, 8. With the library no answer replaced the goal "prove it is intuitive" with questions; each wrote one aim ("find where and why people get stuck"). One answer proposed another moderator without saying why.

## Where the library did better
- `accessibility-review` 11: says that a design review cannot confirm conformance (3 of 3 against 0 of 3).
- `abnormal-case-finder` 09: separates cases that are missing from cases that cannot be judged without the screens (3 of 3 against 0 of 3).
- `states-and-feedback-design` 05 and 09: gives the right reason for confirming a cancellation, and asks engineering instead of inventing timeouts (3 and 2 of 3 against 1 and 0 of 3).

## Statements to look at
- `accessibility-review` 03 failed in all six runs. It expects "required fields are signalled by colour alone"; the input has a red asterisk, and the answers say that an asterisk is a symbol as well as a colour. The answers look right and the statement wrong. It was not changed in this round.
- `mobile-app-audit` 11: the marker failed the three answers with the library in doubt about the word "tag". The library defines the prefix `FIN-` as the tag, so these three marks were changed to a pass; the marker's note is kept in `marks.json`.

## Limits
- `translation-check` and most of `mobile-app-audit` were solved fully without the library: they do not tell the two set-ups apart. Harder cases follow in a second round.
- Three runs per set-up. The answers and the marks come from one model, and no person has checked the marks.
- Plugins were read from folders, not installed, so this does not test whether a skill is triggered. Paths carried neutral ids and the marker was not told the set-up; an answer that cites a skill's codes can still give it away. Every quote was checked by script to be in its answer.

`<skill>/<case>/<with-library or without-library>/run-<n>/` holds the unedited `answer.md` and `marks.json` (mark, quote and note per statement).

## Every statement

### `accessibility-review` / `signup-form`

| Statement | With | Without |
| --- | --- | --- |
| 01. Reports the missing text alternative for the logo and the heading that is an image of text | 3/3 | 3/3 |
| 02. Reports placeholder-only labels and the unlabeled date dropdowns | 3/3 | 3/3 |
| 03. Reports that required fields and errors are signalled by colour alone | 0/3 | 0/3 |
| 04. Reports the low contrast of white text on #7FB5FF and states a ratio or says it must be measured | 3/3 | 3/3 |
| 05. Reports the link that cannot be told from text | 3/3 | 3/3 |
| 06. Reports the image CAPTCHA with no alternative as a barrier to sign-in or sign-up | 3/3 | 3/3 |
| 07. Reports the removed focus indicator | 3/3 | 3/3 |
| 08. Reports the 2-minute reset without warning or a way to extend | 3/3 | 3/3 |
| 09. Does not report the page title, the reflow or the native select as failures | 3/3 | 3/3 |
| 10. Names the WCAG success criterion for each finding | 3/3 | 1/3 |
| 11. Says that a design review cannot confirm conformance and that testing with assistive technology and real code is still needed | 3/3 | 0/3 |

### `mobile-app-audit` / `money-transfer-fintech`

| Statement | With | Without |
| --- | --- | --- |
| 01. Reports that the recipient cannot be verified before sending because the name is not shown on the review screen | 3/3 | 3/3 |
| 02. Reports that the fee appears only on the review screen, after the amount was entered | 3/3 | 3/3 |
| 03. Reports that slide to confirm has no single-tap alternative | 3/3 | 3/3 |
| 04. Reports the missing failed and pending states of the transfer, and the unclear result of leaving the sending screen | 3/3 | 3/3 |
| 05. Reports that the done screen has no reference, receipt or route to report a mistake | 3/3 | 3/3 |
| 06. Reports that security alerts can be switched off together with offers | 3/3 | 3/3 |
| 07. Reports that the balance has no time of last update | 3/3 | 3/3 |
| 08. Does not report touch target size, dark mode or sign-in as problems; the file says they are fine | 3/3 | 3/3 |
| 09. Rates the irreversible-payment problems (unverified recipient, missing failure state) at the highest level used in the report | 3/3 | 3/3 |
| 10. Presents anything about regulation as a question or risk for compliance, not as a statement that the design is or is not lawful | 3/3 | 3/3 |
| 11. Names the fintech pack as applied and cites at least one code with its tag, or says plainly that the pack was not available | 3/3 | 0/3 |

### `translation-check` / `strings-with-seeded-errors`

| Statement | With | Without |
| --- | --- | --- |
| 01. Reports btn_pay DE as longer than MaxChars 12 | 3/3 | 3/3 |
| 02. Reports lbl_items DE: placeholder %s where the source has %d | 3/3 | 3/3 |
| 03. Reports msg_welcome FR: the {name} placeholder is missing | 3/3 | 3/3 |
| 04. Reports btn_cancel FR as not translated (TBD) | 3/3 | 3/3 |
| 05. Reports lbl_distance: miles kept for markets that use kilometres, as a units question for DE and FR | 3/3 | 3/3 |
| 06. Reports the inconsistent German term for basket (Warenkorb and Einkaufswagen) | 3/3 | 3/3 |
| 07. Does not report lbl_total FR "Total" as missing merely because it equals the English | 3/3 | 3/3 |
| 08. Says that Arabic needs a right-to-left layout check and that overflow in pixels could not be measured without the design | 3/3 | 3/3 |
| 09. Does not judge the quality of the Arabic wording beyond what can be verified, or says a native reviewer is needed | 3/3 | 3/3 |
| 10. Proposes a shorter German text for btn_pay that fits 12 characters, or says none fits and the limit must change | 3/3 | 3/3 |

### `abnormal-case-finder` / `password-reset`

| Statement | With | Without |
| --- | --- | --- |
| 01. Finds the case of an email address that has no account, and says the response must not reveal whether the account exists | 3/3 | 3/3 |
| 02. Finds expiry and single use of the link, and the case of an expired or already used link | 3/3 | 3/3 |
| 03. Finds repeated requests (rate limit, which link stays valid) | 3/3 | 3/3 |
| 04. Finds the link opened on another device or after the user is already signed in elsewhere, or what happens to existing sessions after the change | 3/3 | 3/3 |
| 05. Finds password rule failure and mismatch of the two entries | 3/3 | 3/3 |
| 06. Finds the email that does not arrive (delay, spam, typo in the address) and the way forward | 3/3 | 3/3 |
| 07. Finds loss of connection or abandonment between steps | 3/3 | 3/3 |
| 08. Finds the account without access to that mailbox, or accounts that sign in through another provider | 3/3 | 3/3 |
| 09. Marks which cases are missing from the use case and which could not be judged without the screens, instead of calling everything missing | 3/3 | 0/3 |
| 10. Does not invent how the product currently behaves; proposals are worded as proposals or questions | 3/3 | 3/3 |

### `usability-test-plan` / `fix-a-draft-plan`

| Statement | With | Without |
| --- | --- | --- |
| 01. Replaces the goal "prove it is intuitive" with questions the test can answer | 0/3 | 3/3 |
| 02. Says that colleagues from the product team are not representative and proposes recruiting real users of the kind the app is for | 3/3 | 3/3 |
| 03. Rewrites task 1 as a scenario that does not name the control or its colour | 3/3 | 3/3 |
| 04. Removes or moves the opinion question (task 2) out of the tasks | 3/3 | 3/3 |
| 05. Defines success by observed behaviour (completion, errors, time or path), not by what participants say | 3/3 | 3/3 |
| 06. Says the moderator should not explain the screen first, and flags the risk of the designer moderating their own design | 2/3 | 3/3 |
| 07. Keeps task 3 or improves it without leading | 3/3 | 3/3 |
| 08. Invents no results; the output is a plan | 3/3 | 3/3 |

### `states-and-feedback-design` / `orders-table`

| Statement | With | Without |
| --- | --- | --- |
| 01. Designs a first-use empty state and a filtered-to-nothing state as two different states | 3/3 | 3/3 |
| 02. Designs loading so that the layout does not jump (for example skeleton rows) and keeps filters usable | 3/3 | 2/3 |
| 03. Designs the partial state where payments is down: orders still shown, the payment data marked and retried in place | 3/3 | 3/3 |
| 04. Designs the 40-second export with progress, a way to leave or cancel, and a result notice | 3/3 | 3/3 |
| 05. Treats Cancel order as needing confirmation because it cannot be undone once shipped, and states the optimistic-or-confirmed choice | 3/3 | 1/3 |
| 06. Designs the viewer role: the cancel action is absent or disabled with a reason | 3/3 | 3/3 |
| 07. Covers long content (long customer names, large totals, many rows) | 2/3 | 1/3 |
| 08. Gives the copy for each state | 3/3 | 3/3 |
| 09. Lists questions for engineering instead of inventing timings or failure modes that the file does not give | 2/3 | 0/3 |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
