# When something is missing

A file cannot be opened, a skill is not there, nobody has written down a rule. The work goes on as far as it can, and you are told once what is not covered. This page shows what to expect. The rules for the assistant stand in [missing.md](../plugins/process/xnm-product-design/skills/xnm-design-workflows/references/missing.md).

## What you can do, and what you get
| You say | You get |
| --- | --- |
| "No Figma, use these screenshots." | A review of what the pictures show, and one sentence on what they cannot show |
| "No tokens needed, only the hierarchy." | The hierarchy, and no warning about tokens |
| "Use what is there and flag what is missing." | The result, with the gaps that matter for it |
| "Here is the token file, go on." | Only the part that waited for it is done again |

**Vietnamese:** "Không có Figma, dùng screenshot này."
**Vietnamese:** "Giờ mình có file token rồi, làm tiếp đi."

## How it is decided
```mermaid
flowchart TD
  A["What result is wanted"] --> B{"Is it needed for that"}
  B -- "no" --> N["Go on, say nothing"]
  B -- "yes" --> C{"Is it there"}
  C -- "yes" --> U["Use it"]
  C -- "no, or nobody can see" --> D{"What else is there"}
  D -- "the same evidence" --> E["Use that instead"]
  D -- "a part of it" --> P["Do that part, name the rest"]
  D -- "nothing" --> X["Hold back this part only"]
```

Three things are kept apart: **a skill** (how something is done), **evidence** (a document, value, build or approval) and **a tool** (opening a file, running code). One does not replace another. A skilled look at a picture is no opened file, and an approved document is no checked one.

```mermaid
flowchart TD
  M["A step needs something that is not there"] --> R{"How much is it needed"}
  R -- "optional" --> O["Go on"]
  R -- "conditional" --> Q{"Does the condition hold"}
  Q -- "no" --> O
  Q -- "yes" --> H["Do what can be done without it"]
  R -- "required" --> H
  H --> T["Tell the user once: done, missing, why, what helps"]
```

## Which library does what
```mermaid
flowchart TD
  J["A job"] --> K{"Which knowledge"}
  K -- "general design" --> S["This library"]
  K -- "one field" --> F{"Is the pack or library for the field installed"}
  F -- "yes" --> L["It comes first for its part"]
  F -- "no" --> G["General part done, field part left open"]
```

| Installed | What works |
| --- | --- |
| The plugin of this library | Everything described here, for any product |
| Single files from `bundles/` | The skills of those files. A workflow does the other steps by hand, marks them and names the skill |
| A library for one field as well | General steps here, steps of the field there, one result and one session card |

No library for a field is needed for ordinary product work, and none is asked for.

## What the words mean
- **missing**: somebody said so, or it was looked for. **Cannot see whether it is there**: nobody knows. These are never mixed up.
- **complete with limits**: you can use it; one named thing is not covered. **partial**: a named part is not there. **not checked**: it exists, and nobody has checked it with the evidence that takes.
- None of these is an approval, a confirmation by engineering, a judgement on safety or law, or a release.

## When it arrives
```mermaid
flowchart TD
  A["The missing thing arrives"] --> B["Look at it: does it close the gap"]
  B --> C["Take up the steps that waited"]
  C --> D["Compare with what was assumed"]
  D --> E["Say what changed, what is settled, what is open"]
  B -- "only in part" --> F["The rest of the gap stays named"]
```

In another chat nothing is remembered. Bring the session card or the files; the card has a table "Missing" that names what waits and which steps it touches.

## Example
| Too little | Better |
| --- | --- |
| "I checked the flow by hand." | "The flow is ready. The skill for unusual cases is not there, so I went through five common ones by hand; the list is not complete." |

## Differences between platforms
An assistant cannot always see which plugins are installed, and tools for files, code or a browser differ from one product and workspace to the next. That is why the rules ask what was really loaded, opened or run in this conversation, and not what should be there.

## For maintainers
- One table describes all dependencies: "The capabilities" in [missing.md](../plugins/process/xnm-product-design/skills/xnm-design-workflows/references/missing.md). A new step with a skill that can be missing needs a row there.
- `python tools/check_dependencies.py` compares the table with the workflows: unknown skills and steps, missing ways on, circles, contradictions. It reads files. It cannot see what is installed for a user.
- [evals/fallback](../evals/fallback/README.md) holds cases that ask an assistant. Only a run with a model shows whether the user is really told.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
