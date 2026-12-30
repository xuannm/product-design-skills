---
description: "Find the edge cases and error states a flow is missing."
argument-hint: "[flow, use case, specification or design link]"
---

Material: $ARGUMENTS

Use the skill `xnm-abnormal-case-finder`.

1. If no flow is attached or described, ask for it in one question and stop.
2. Compare every step of the flow with the situations of the skill.
3. Return the missing cases, most severe first: step, situation, what happens to the user, proposed behaviour.
4. Keep apart what the material shows to be missing and what it does not say.

Close with one next step, as a sentence the user can send back, for example "Add these states to the design."

Reply in the user's language. Write nothing to a design file, spreadsheet or tracker without approval.
