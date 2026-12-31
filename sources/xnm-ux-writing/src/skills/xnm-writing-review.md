---
name: xnm-writing-review
description: "Review or polish existing UX copy, single texts or the words of a whole flow in order, in any language, for usability, brand voice, tone, safety meaning and readiness for translation. Use when the copy exists and you want findings and rewrites in a table, with no file changed. Not for writing copy that does not exist yet (xnm-ux-writing), not for changing the Figma file (xnm-figma-english-editor), and not for judging a translation (xnm-translation-qa)."
user-invocable: false
---

## What to do

- Compare the verbatim text with the confirmed behavior and go through the whole checklist in references/en-checklist.md and the review codes (CP-01 to CP-11) in references/copy-guide.md.
- Voice and tone against references/voice.md: with a file of the project quote the entry; without one judge tone by the situation only, and never call a text "off-brand".
- Texts in another language than English are judged in that language, by references/any-language.md, not by an English translation of them.
- Change only where there is a specific improvement. A preference is called one.
- Keep good sentences as they are.
- Asked whether the same thing is called the same everywhere: group the texts by concept, action and state, list each group with more than one wording in the table Consistency, and propose one standard. Different words for a button and a state can both be right. For several languages use xnm-consistency-checker, if `xnm-globalization` is installed.
- Check the title together with its buttons, the sentence before and after, the recovery condition and the points easily misread in translation.
- Two or more texts that follow each other in one task (screens, messages, emails): after the single texts, read them once more in that order by references/flow-review.md. Order not known: say the flow was not judged, do not guess it.

For each defect give the code, the level, and a rewrite (before → after) with the character count.

## Output

- Output Before, After, Issue, Evidence, Risk, Reason, Decision (KEEP/REWRITE/HOLD).
- For sensitive content, require approval before release.
- On request, or when target languages are named, prepare the approved wording for translation per references/localization-handoff.md. Say what is ready and what stays behind.
- Do not edit the design when the user asked only for a review.

Columns of the WritingReview table are in references/schemas.md.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Finding | "The tone is off." | "SET-014, body: 'Oops! Something went sideways.' on a failed payment: playful wording on a money error; proposed 'Payment failed. Your card was not charged.'" |
| Evidence | "Inconsistent terms." | "'Sign in' on 7 screens, 'Log in' on 3 (IDs listed); the glossary has 'Sign in'." |
| Severity | Every remark marked Major | Major: a message that tells the user the wrong thing to do. Minor: a rule of the style guide broken. Suggestion: a preference, not counted as an error. |
| Rewrite | A rewrite that changes what the product does | "The rewrite keeps the stated behaviour; whether the limit is 5 or 10 attempts is a question for the spec owner." |
| Scope | Comments on layout and colour | Only wording, with a note that the truncation on CHK-020 belongs to a visual review |
