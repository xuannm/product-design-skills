---
name: xnm-ux-writing
description: "Write product copy in any language, in the voice of the brand: app screens, device displays, web flows, notifications, voice dialogue. Reads a voice, tone or word list the project keeps in Excel. Use when the copy does not exist yet, must be rewritten from a description or spec, or a workbook for brand voice is wanted. Not for reviewing copy that already exists (use xnm-writing-review), and not for editing text inside a Figma frame (use xnm-figma-english-editor)."
user-invocable: false
---

## What to do

- Read references/channels.md, references/en-checklist.md and references/copy-guide.md; references/voice.md when a voice exists or tone matters; references/any-language.md for another language than English or for several.
- From the description or the MCP node, list the states that need text.
- Write only what has grounds; add no behavior. What has grounds is said concretely: the thing by its name, the amount, the day, the next step.
- Name in one line what the voice rests on: the file, the approved texts, or a general rule.
- For each position, choose the template for its type in copy-guide.md, then propose one main sentence and a short variant only if truly needed.
- Write in the language that was asked for, or that of the existing texts; ask when neither says it. Write in it directly, not through English, with one form of address (references/any-language.md).
- For a dialog, separate title, body, confirm and cancel.
- For voice, separate the prompt, the reprompt and the response.
- Check for missing branches and for translatability.
- When the texts go on to translation, or target languages are named, follow references/localization-handoff.md: the result then also holds a request file. Writing does not wait for it.

## A few strings only

For a handful of strings with no project files, answer at once with a compact table of the proposed copy, the character count and the reason; the project tables below are not needed.

## Output

Output Copy with ID, role, trigger, proposed, short variant, reason, localization note, status. Separate sentences usable as a draft from sentences awaiting a decision.
Columns of the Copy table are in references/schemas.md.

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Error | "An error occurred. Please try again later." | "Card declined. Check the number or use another card." (what happened, then what to do) |
| Button | "OK" / "Submit" | "Send request", "Delete 3 files": the label names the action and its object |
| Destructive confirm | "Are you sure?" with Yes / No | Title "Delete this project?", body "Its 12 files are removed for everyone. This cannot be undone.", buttons "Delete project" / "Keep project" |
| Empty state | "No data." | "No invoices yet. Invoices appear here after your first sale." with the action "Create invoice" |
| Added behaviour | "We saved a draft for you." when the spec says nothing about drafts | The sentence is left out, and the question "Is unsent text kept?" is listed for the product owner |
| Localisation note | (none) | "'Charge' is a noun here (a fee), not a verb; the amount follows the word in English and may precede it in other languages." |
