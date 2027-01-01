# Finding skills by name or by need

Read this when somebody asks for the list, a search, examples, setup or status, not for a task.

## The requests
Handle explicit discovery requests before normal task routing. Accept plain text, a leading dollar sign or slash, and a host-selected plugin mention when available. The canonical entry is `xnm`. These are conversational commands, not a guarantee of native autocomplete.

- Bare entry or help: show **XNM Design**, the canonical entry, the short menu of the skill with representative exact skill IDs, and examples of list and find.
- `xnm list`: enumerate this library's catalogue by purpose with exact IDs and short descriptions. Consult references/skill-index.md and visible skill metadata. Distinguish catalogue entries from verified available skills; disclose incomplete visibility.
- `xnm find <query>`: match intent and synonyms in the user's language (including Vietnamese and English); suggest up to five relevant skills with exact IDs, reasons and example prompts. Never invent IDs or execute a skill merely because it was suggested.
- `xnm examples`: show practical prompts, such as those under "Examples for the menu". `xnm setup`: point to verified project setup or template resources; never invent files.
- `xnm status`: report only verified plugin identity, version and available skills; mark unknowns explicitly. Do not infer activation from a catalogue.
- On ChatGPT, search for XNM using the host plugin picker if supported; on Claude, Claude Code, Codex, Cursor or other skill hosts, use their available plugin or skill picker. Plain-language requests such as "Use XNM Design to find skills for my task" are the portable fallback. Do not claim host-specific syntax works unless verified.
- **`--explain`**, or "how did you choose": add at the end the skills and packs used and why, their order, what was missing, and the assumptions.

## Examples for the menu
| Line | Example | Where it leads |
|---|---|---|
| 1. Research, competitors, requirements | "What are these interviews telling us?" | `xnm-discovery-plan`, `xnm-qualitative-analysis`, `xnm-research-synthesis`, `xnm-design-benchmark-research`, `xnm-requirements-analysis` |
| 2. UX, user flows, interaction | "Work out the steps for signing up" | `xnm-interaction-flow-design`, `xnm-information-architecture` |
| 3. Interface, Figma, design system | "Make this page ours" | `xnm-figma-production`, `xnm-concept-to-system` |
| 4. Prototype and testing | "Make this clickable by Friday" | `xnm-figma-to-prototype`, `xnm-usability-test-plan` |
| 5. Design review | "What do I fix first here?" | `xnm-review-summary` |
| 6. Texts, specification, handover | "Get this ready for the developers" | `xnm-ux-writing`, `xnm-spec-writer`, `xnm-design-workflows` |

## Help with a form
For `help` after this entry or after one of its commands:
1. Two or three lines in the user's language: what it gives, when to take it, one example to send. For the entry: the short menu.
2. **In the same reply a form,** with `AskUserQuestion`, so that the user can begin at once. One field for each thing the command needs, at most four, the one it cannot do without first: a text field for a link (the design file, a document, a page) or for the task in a sentence; choices to click for what has a few answers, such as which kind of review, which markets, how deep. Each field says what goes in and that it may stay empty. Links go into the field; files are attached in the chat: say so once.
3. Only ask what this command needs; what the conversation already holds is not asked again.
4. The answer comes back: begin the command with it, without a second form for the same things. Closed or left empty: stop there, run nothing.

Only boxes to click, no text field: offer "I paste the link" and "I attach files" as choices, so that the link goes into the free answer. No form at all: a short list to copy and fill in.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
