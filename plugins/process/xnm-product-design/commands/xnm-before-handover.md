---
description: "Check a design before it goes to developers."
argument-hint: "[design link or files, and the specification if there is one]"
---

Material: $ARGUMENTS

Use the skill `xnm-review-orchestrator`, stage: before handover.

1. If no design is attached or linked, ask for it in one question and stop.
2. Cover missing states, consistency with the design system, accessibility, text and translation, and agreement with the specification where one is given.
3. Return one list of findings, most severe first, and a decision proposal: ready, ready with listed fixes, or not ready. The decision stays with the user.
4. List what was not checked, with the reason.

Close with one next step, as a sentence the user can send back, for example "Write the specification for what is ready."

Reply in the user's language. Write nothing to a design file, spreadsheet or tracker without approval.
