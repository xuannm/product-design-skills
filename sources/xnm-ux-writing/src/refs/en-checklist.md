# Checklist before finalizing a sentence (items 1–7)

Written for English and valid for every language in its sense; what is particular to a language stands in any-language.md.

Carry out at each position and check again after any fix. The status of each item is PASS, FAIL, NOT_CHECKED, or N/A with a reason. The absence of an observed error is not evidence that a check was done.
1. Identify the user, task, place of appearance, state, trigger, action and consequence. Distinguish label/status/action, and primary button from cancel. Ask when the intent cannot be inferred with certainty.
2. Check the facts against the spec, the safety meaning, negation, object, condition, deadline, degree of obligation. Do not soften a warning or overstate what the product can do. Separate "request sent" from the actual outcome.
3. Prefer specific verbs, short sentences, familiar words, a neutral voice. Avoid idioms, noun stacks, unapproved abbreviations, unclear pronouns, double negatives and blame. Check grammar, spelling, punctuation, case, parallelism and consistent terminology across the flow. Do not repeat the title in the body.
4. Confirm actions that have consequences: name the object and the effect. The button matches the action; no vague OK. An error gives a known cause and a supported recovery step. Do not promise a time, an undo or a retry on your own. Check the waiting, empty, error, offline, no-permission, success and cancel states where they exist. Only report a missing state; do not add screens yourself.
5. Check accessibility, inclusive language, privacy, how it reads aloud, and that it does not depend solely on colour, position, icon or sight. Do not claim a screen-reader check passed from Figma data.
6. Check translatability while writing the EN: use complete sentences and meaningful placeholders that can move, do not join fragments, do not embed a number or unit that a variable already holds. For each risky string, draft a shorter EN candidate and compare the meaning again. Do not sacrifice safety content to force a fit.
7. Read the list of locales from the project. Prefer a confirmed real translation, then a draft candidate in the exact locale, and only then pseudo text. Keep REAL, DRAFT and PSEUDO results apart. With no locale yet, only assess risk; do not claim coverage of every market. Use pseudo text lengthened by about 30% and 60%, and for very short labels try double length, with diacritics and edge characters. It is only a proposed stress test. Do not simulate by altering variables, codes or tags. Try RTL, strings without spaces, tall glyphs and long dynamic values where they apply.

Items 8–10 (measuring in Figma) are in figma-fit.md.
