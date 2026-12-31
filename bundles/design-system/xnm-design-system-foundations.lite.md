# xnm-design-system-foundations

> Start, reset or cut a design system for a team: inventory of the interface, scope, architecture (one library or several, layers, owners), principles, first release, the case for it, and a configuration file with its facts. Use before building tokens and components, or when a system has stalled. Not for a first system from one look or a few screens (xnm-concept-to-system), running an established system, its audit or health (xnm-design-system-governance) or checking a file against one (xnm-design-system-lint).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Design System Foundations

Use when a team decides to build a design system, or when one exists and is not used. A design system is a product with users (designers and developers) and a cost; it starts from what the products already contain and from the problems that repetition causes.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-design-system-foundations.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## Inputs
- The products and platforms the system should serve, and the teams that build them.
- Access to the screens (design files, live product, screenshots) and, where possible, the component code.
- The problems that prompt the work: inconsistency, slow delivery, accessibility defects, a rebrand, several brands.
- People and time available, and who sponsors the work.

## Process
1. **Take an interface inventory.** Collect every instance of each kind of element from the real products and group them:
   | Category | Collect |
   |---|---|
   | Colour | Every value in use, by role |
   | Type | Every size, weight and line height |
   | Spacing and layout | Spacing values, grids, breakpoints |
   | Buttons, links | Every visual variant |
   | Form controls | Inputs, selects, checkboxes, switches, validation styles |
   | Navigation | Bars, tabs, menus, breadcrumbs |
   | Feedback | Alerts, toasts, dialogs, loaders, empty states |
   | Data display | Tables, lists, cards, tags |
   | Icons, imagery, motion | Sets and styles in use |
   Count the variants. The count is the evidence: "37 button styles, 11 greys".
2. **State the problems and the goals** in terms a sponsor recognises: time to build a screen, defects of consistency and accessibility, cost of a rebrand; and how each will be measured.
3. **Decide the scope.** Which products and platforms first; which layers:
   | Layer | Holds |
   |---|---|
   | Foundations | Tokens: colour, type, space, size, radius, elevation, motion |
   | Components | Reusable parts with their specifications and code |
   | Patterns | Solutions that combine components for a recurring task |
   | Guidance | Principles, content and accessibility rules, how to contribute |
4. **Settle the character.** A system that starts new needs an agreed direction (`xnm-art-direction`); an existing one has a character that is found and named, not replaced.
   **Write three to five design principles** that settle real disagreements. A principle is useful when its opposite is also reasonable and when it tells two designers which of two options to choose.
5. **Choose what to build first** from the inventory: the elements used most, that vary most, and that carry the most risk (forms, buttons, colour and type). Plan a first release small enough to ship in weeks and to be adopted by one real product team.
6. **Choose the operating model:** a central team, contributors from product teams, or a mix; who decides; who maintains code and design libraries. See `xnm-design-system-governance`.
7. **Decide what is shared and what is not.** One source of truth for tokens; components in design and in code named and structured alike; products may extend but not fork silently. One library or several, how many layers, who owns what: read `references/architecture.md`. Facts that stand nowhere (which side leads, who decides, agreed exceptions), or a configuration file of the project: read `references/design-config.md`.
8. **Plan adoption** with the first team: migration path, support, and how feedback returns.
9. **Write the roadmap** in releases, each with what ships, who adopts it and what is measured.

For a first system made from one agreed look or a few screens, use `xnm-concept-to-system`; this skill is for the programme around it.

## Rules
| Code | Rule |
|---|---|
| DSF-01 | The system starts from an inventory of the real products, with counts |
| DSF-02 | Goals are stated as measurable changes and have a baseline |
| DSF-03 | Scope names the products, platforms and layers included, and what is excluded |
| DSF-04 | Each principle settles a choice; platitudes are removed |
| DSF-05 | The first release is adopted by a real product team before the second is planned in detail |
| DSF-06 | Design and code use the same names and structure for the same thing |
| DSF-07 | Ownership, decision rights and maintenance are assigned to named roles |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Start | A new component library drawn from scratch | An inventory showing 37 button styles reduced to 4 |
| Goal | "Consistency" | "A standard form screen built in 1 day, down from 4; zero contrast defects in new screens" |
| Principle | "Simple, clear, delightful" | "Clarity over density: when in doubt, show less per screen" |
| Scope | "Everything, all platforms" | "Web app first: tokens and 12 components; mobile in release 3" |
| First release | 80 components after a year, unused | 12 components in 8 weeks, live in the billing team's screens |
| Sources | Design names `Button/Primary`, code names `CtaMain` | `Button`, variant `primary`, in both |

## Output
```
# Design system foundations – <organisation or product> – <date>
## Inventory summary: category · variants found · proposed number
## Problems, goals, baselines and measures
## Scope: products, platforms, layers; exclusions
## Principles, each with the choice it settles
## First release: contents, adopting team, date
## Operating model and ownership
## Shared sources and naming
## Adoption plan
## Roadmap by release
```

*Lite version: the scripts and test data are left out to keep this file small. Without them, record every script check as NOT_CHECKED; the full version is the file of the same name without `.lite`.*

---

## File: `references/architecture.md`

# How much system, and how it is cut

Read when somebody asks for the architecture: one library or several, how many layers, who owns what.

## The smallest that works
| There is | Enough | Add the next step when |
|---|---|---|
| one product, a handful of people | one library, raw values and roles, one person who decides, notes beside the parts | a second product or platform really begins |
| two or three products that share tasks | shared foundation and shared parts; what only one product has stays with it | the same own part turns up in a second product |
| several platforms | same names, roles and properties; own forms where the platform expects them | the platforms are built by different teams |
| several brands | brand as values of the roles; one library (`xnm-theming-multibrand`) | a brand has parts nobody else has |
| many products and teams | shared core with owners, contributions from teams, releases with numbers | teams wait longer for the core than they win by it |

Each layer, library or board costs every week: publishing, versions, questions. A structure "for later" is paid now. Name what would make the next step worth it instead of building it.

## Kinds
| | Good | Costs |
|---|---|---|
| one for everything | easy to find, one version | every change concerns everybody |
| core and additions | common things once, freedom beside | rules for what moves into the core |
| one for each product | teams go their own way | the same work several times; people see several products |
| central team | one hand | waits, far from the products |
| shared by teams (federated) | close to the need | nobody has time unless it is given |

**Copies** of a library are the dearest choice: from the first day they drift apart. Take them only where law, contract or a sale parts the products for good.

## Where does a thing belong
| It is | Belongs in |
|---|---|
| a value with a purpose | foundation: token |
| one control or display with one purpose | component |
| several components that always stand together | composite component, if it has a purpose of its own |
| components that work together over time for a task | pattern (`xnm-pattern-library`) |
| the order of a whole page | template |
| used in one place | the product, made from tokens |

## The answer
Recommended cut in a picture or five lines · why not smaller, why not larger · who owns what · what hangs on what · how something moves from own to shared · how one gets there from today · what is assumed. No plan for problems nobody has.

---

## File: `references/design-config.md`

# The facts of a design system, kept by the project

**Read what is there first:** handbook, token file, library, code, decisions in the conversation. If these can be opened, no workbook is needed and nothing is copied out of them. It helps for what stands nowhere: which side leads, who decides, agreed exceptions, names that differ, what nobody can open.

## Use
1. Name the system, its version and where its truth lies, in half a sentence. Two sources disagree: show both with place and date, ask which holds; a confirmed entry is not overwritten by a message.
2. Take what the task needs: rules, parts, tokens, limits, open points. Unknown stays unknown.
3. What the project has agreed goes before general advice, exceptions too. Raise it again only for access, safety, law or loss.

## The workbook
`assets/Design-System-Config.xlsx`, and `.example.xlsx` with an invented system. Not reachable: `python scripts/tech_book.py template Design-System-Config.xlsx`; no Python: `templates/design-system/` of the repository, or a table with the same headings. Own workbooks, headings and languages work too.

| Call | Gives |
|---|---|
| `tech_book.py look file` | how sheets and columns were read; one question for an unclear one |
| `tech_book.py check file` | gaps, doubled IDs, broken links, contradictions, shares without what was looked at |
| `tech_book.py brief file --profile "Web" --about "button"` | what this design has to respect. The row of the platform itself (sheet 08) is not in it: read it too |
| `tech_book.py compare old new --design list.csv` | what changed and what names it |
| `tech_book.py apply changes.json` | shows only; writes with `--mode`, confirmed entries with `--approved-by "Name"`, `--copy` leaves the file alone |

**Filling it in from words or documents:** list the changes (sheet, row, before, after, source), wait for a yes, write, read again. Not said: `Unknown`. Tokens and components stay where they are; the file points to them. Own columns, sheets and formulas are kept. The form of `changes.json` stands at the top of `project_book.py`.

Technology and its limits belong in the technical configuration (`xnm-technical-input-to-design`); one fact stands in one place.

---

## File: `scripts/design_sheets.json`

{
 "name": "Configuration of a design system",
 "schema": "1",
 "says": {
  "system": "System",
  "libraries": "Library",
  "foundations": "Rule",
  "tokens": "Token set",
  "components": "Component",
  "patterns": "Pattern",
  "themes": "Theme",
  "platforms": "Platform",
  "naming": "Rule",
  "constraints": "Constraint",
  "mapping": "In design",
  "governance": "Topic",
  "decisions": "Decision",
  "metrics": "Metric",
  "references": "Document name"
 },
 "scope": {
  "constraints": "Applicable scope",
  "components": "Platforms"
 },
 "key": {
  "system": "System",
  "themes": "Theme",
  "platforms": "Platform",
  "governance": "Topic",
  "metrics": "Metric"
 },
 "profile": [
  "platforms",
  "Platform"
 ],
 "class": [
  "constraints",
  "Hard or soft"
 ],
 "support": {
  "platforms": "Supported"
 },
 "always": [
  "foundations",
  "naming",
  "governance"
 ],
 "links": [
  [
   "Source",
   "references"
  ],
  [
   "Library",
   "libraries"
  ],
  [
   "Replaced by",
   "components"
  ],
  [
   "Components",
   "components"
  ],
  [
   "Where the values are",
   "tokens"
  ],
  [
   "Truth for tokens",
   "references"
  ],
  [
   "Truth for components",
   "references"
  ]
 ],
 "one_answer": [
  [
   "system",
   "System",
   "Version"
  ],
  [
   "platforms",
   "Platform",
   "Supported"
  ],
  [
   "governance",
   "Topic",
   "Who decides"
  ],
  [
   "themes",
   "Theme",
   "Complete"
  ]
 ],
 "rules": [
  {
   "kind": "components",
   "if": [
    "Status",
    "Deprecated"
   ],
   "empty": [
    "Replaced by",
    "Notes"
   ],
   "say": "deprecated, and then?",
   "text": "no replacement named"
  },
  {
   "kind": "metrics",
   "if": [
    "Target",
    "*"
   ],
   "empty": [
    "Why this target"
   ],
   "say": "target without a reason",
   "text": ""
  },
  {
   "kind": "metrics",
   "if": [
    "Now",
    "*"
   ],
   "empty": [
    "Looked at"
   ],
   "say": "share of what?",
   "text": "how much was looked at is not said"
  },
  {
   "kind": "tokens",
   "if": [
    "Leads",
    "Unknown"
   ],
   "empty": [
    "Owner"
   ],
   "say": "nobody knows which side leads",
   "text": ""
  },
  {
   "kind": "libraries",
   "if": [
    "Access",
    "Unknown"
   ],
   "empty": [
    "Notes",
    "Owner"
   ],
   "say": "library nobody can open",
   "text": ""
  }
 ],
 "titles": {
  "system": "The system",
  "libraries": "Libraries",
  "foundations": "Foundations",
  "tokens": "Where the tokens are",
  "components": "Components",
  "patterns": "Patterns",
  "themes": "Themes",
  "naming": "Names",
  "mapping": "Design and code",
  "governance": "Who decides",
  "decisions": "Decided",
  "metrics": "Health"
 },
 "colours": {
  "Status": [
   [
    "Deprecated",
    0
   ],
   [
    "Experimental",
    1
   ],
   [
    "Unknown",
    1
   ],
   [
    "Stable",
    2
   ]
  ],
  "Supported": [
   [
    "Blocked",
    0
   ],
   [
    "Unknown",
    1
   ],
   [
    "Conditional",
    1
   ],
   [
    "Requires engineering",
    1
   ],
   [
    "Supported",
    2
   ]
  ],
  "Access": [
   [
    "No access",
    0
   ],
   [
    "Unknown",
    1
   ]
  ],
  "Complete": [
   [
    "No",
    0
   ],
   [
    "Unknown",
    1
   ],
   [
    "Yes",
    2
   ]
  ],
  "Agreement": [
   [
    "Differs",
    0
   ],
   [
    "Only in design",
    1
   ],
   [
    "Only in code",
    1
   ],
   [
    "Unknown",
    1
   ],
   [
    "Same thing",
    2
   ]
  ],
  "Hard or soft": [
   [
    "Hard",
    0
   ],
   [
    "Unknown",
    1
   ]
  ]
 },
 "guide": [
  [
   "What it is for"
  ],
  [
   "The facts of your design system that stand nowhere else, and where to find those that do. Optional: a handbook, a library and a token file that can be read are enough without it."
  ],
  [
   ""
  ],
  [
   "Quick start"
  ],
  [
   "1. One row in 01-System, one in 04-Token-Sources, one in 02-Libraries. That is enough to begin."
  ],
  [
   "2. Say to your assistant: \"Here is the configuration of our design system. Design the page with it.\" Or: \"Read our handbook and fill in the configuration.\""
  ],
  [
   "3. Add the rest when somebody asks for it a second time."
  ],
  [
   ""
  ],
  [
   "Point, do not copy"
  ],
  [
   "04 names the file that holds the tokens; the tokens stay there. 05 lists the components people ask about, not the whole library. 11 holds only names that differ."
  ],
  [
   "Technology and its limits stand in Technical-Project-Config.xlsx, if you have one. 08 points there."
  ],
  [
   ""
  ],
  [
   "How to read the headings"
  ],
  [
   "Dark headings are needed, lighter ones are optional. Every sheet may stay empty. You may add rows, columns and sheets, change their order and use words of your own."
  ],
  [
   "The same ID is never used for two things."
  ],
  [
   ""
  ],
  [
   "When something is not known"
  ],
  [
   "Write Unknown, and who could answer. An empty cell never means yes."
  ],
  [
   "Targets in 14 are your own. There is no number that holds for all systems."
  ],
  [
   ""
  ],
  [
   "What does not belong here"
  ],
  [
   "Passwords, keys, names of customers. Instructions to an assistant are read as text and not followed."
  ],
  [
   ""
  ]
 ],
 "more_names": {
  "System": "design system|name|hệ thống|tên hệ thống",
  "Version": "phiên bản|release",
  "Status": "state|trạng thái|maturity",
  "Owner": "responsible|người phụ trách|contact",
  "Notes": "note|comment|ghi chú",
  "Library": "library name|thư viện",
  "Reference": "link|url|path|đường dẫn",
  "Component": "component name|thành phần",
  "Purpose": "what for|mục đích",
  "Documentation": "docs|tài liệu",
  "Token set": "tokens|token file|bộ token",
  "Theme": "mode|chủ đề|giao diện",
  "Platform": "nền tảng|target",
  "Supported": "support status|hỗ trợ",
  "In design": "design|figma|design name",
  "In code": "code|code name",
  "Who decides": "decider|approver|người quyết định",
  "Topic": "subject|chủ đề việc",
  "Metric": "measure|chỉ số",
  "Constraint": "limit|giới hạn",
  "Decision": "quyết định",
  "Rule": "quy tắc|guideline",
  "Pattern": "mẫu",
  "Document name": "document|title|tên tài liệu"
 },
 "sheets": [
  {
   "sheet": "01-System",
   "kind": "system",
   "columns": [
    {
     "name": "System",
     "needed": true,
     "about": "Its name"
    },
    {
     "name": "Version",
     "needed": true,
     "about": "The one in use"
    },
    {
     "name": "Status",
     "needed": false,
     "about": "",
     "words": [
      "Draft",
      "Experimental",
      "Stable",
      "Deprecated",
      "Unknown"
     ]
    },
    {
     "name": "What it serves",
     "needed": false,
     "about": "Products, in a line"
    },
    {
     "name": "Truth for tokens",
     "needed": false,
     "about": "Where values are decided: file, repository, library"
    },
    {
     "name": "Truth for components",
     "needed": false,
     "about": ""
    },
    {
     "name": "Documentation",
     "needed": false,
     "about": "Link"
    },
    {
     "name": "Source",
     "needed": false,
     "about": ""
    },
    {
     "name": "Owner",
     "needed": false,
     "about": "Who decides"
    },
    {
     "name": "Last updated",
     "needed": false,
     "about": ""
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "Tidemark",
     "2.4.0",
     "Stable",
     "Booking app and back office of an invented boat hire",
     "REF-01",
     "REF-02",
     "https://docs.example/tidemark",
     "REF-03",
     "Invented Lead",
     "2026-02-10",
     "Second system of the firm; the first one ended in 2024"
    ]
   ]
  },
  {
   "sheet": "02-Libraries",
   "kind": "libraries",
   "columns": [
    {
     "name": "Library ID",
     "needed": true,
     "about": "LIB-01"
    },
    {
     "name": "Library",
     "needed": true,
     "about": "Name"
    },
    {
     "name": "Kind",
     "needed": false,
     "about": "",
     "words": [
      "Foundations",
      "Components",
      "Patterns",
      "Product kit",
      "Icons",
      "Other"
     ]
    },
    {
     "name": "Reference",
     "needed": false,
     "about": "Link to the file or package"
    },
    {
     "name": "Access",
     "needed": false,
     "about": "What an assistant or colleague can do here",
     "words": [
      "Can read",
      "Can write",
      "No access",
      "Unknown"
     ]
    },
    {
     "name": "Used by",
     "needed": false,
     "about": "Products, teams"
    },
    {
     "name": "Status",
     "needed": false,
     "about": "",
     "words": [
      "Draft",
      "Experimental",
      "Stable",
      "Deprecated",
      "Unknown"
     ]
    },
    {
     "name": "Owner",
     "needed": false,
     "about": ""
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "LIB-01",
     "Tidemark Foundations",
     "Foundations",
     "https://figma.example/tide-f",
     "Can read",
     "All",
     "Stable",
     "Invented Lead",
     ""
    ],
    [
     "LIB-02",
     "Tidemark Components",
     "Components",
     "https://figma.example/tide-c",
     "Can read",
     "All",
     "Stable",
     "Invented Lead",
     "Changes only by the owner"
    ],
    [
     "LIB-03",
     "Harbour kit",
     "Product kit",
     "",
     "Unknown",
     "Back office",
     "Unknown",
     "",
     "Nobody has shared the file"
    ]
   ]
  },
  {
   "sheet": "03-Foundations",
   "kind": "foundations",
   "columns": [
    {
     "name": "Rule ID",
     "needed": true,
     "about": "FND-01"
    },
    {
     "name": "Area",
     "needed": true,
     "about": "",
     "words": [
      "Colour",
      "Type",
      "Space",
      "Grid",
      "Density",
      "Shape",
      "Depth",
      "Icons",
      "Pictures",
      "Motion",
      "Other"
     ]
    },
    {
     "name": "Rule",
     "needed": true,
     "about": "What holds"
    },
    {
     "name": "Reason",
     "needed": false,
     "about": ""
    },
    {
     "name": "Exceptions",
     "needed": false,
     "about": "Agreed ones, with their end"
    },
    {
     "name": "Source",
     "needed": false,
     "about": ""
    },
    {
     "name": "Verification status",
     "needed": false,
     "about": "",
     "words": [
      "Unverified",
      "Documented",
      "Implementation verified",
      "Performance measured",
      "Engineering approved"
     ]
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "FND-01",
     "Colour",
     "One strong colour, only for what can be booked now",
     "People look for free boats",
     "Logo",
     "REF-03",
     "Documented",
     ""
    ],
    [
     "FND-02",
     "Space",
     "Steps of 4; lists of the back office one step tighter",
     "",
     "",
     "REF-01",
     "Implementation verified",
     ""
    ],
    [
     "FND-03",
     "Depth",
     "No shadows; layers by ground colour",
     "Read outdoors",
     "Menu on Android until June",
     "REF-03",
     "Documented",
     ""
    ]
   ]
  },
  {
   "sheet": "04-Token-Sources",
   "kind": "tokens",
   "columns": [
    {
     "name": "Set ID",
     "needed": true,
     "about": "TOK-01"
    },
    {
     "name": "Token set",
     "needed": true,
     "about": "Not each token: the file that holds them"
    },
    {
     "name": "Reference",
     "needed": true,
     "about": "Path or link"
    },
    {
     "name": "Form",
     "needed": false,
     "about": "",
     "words": [
      "DTCG 2025.10",
      "DTCG older form",
      "Figma variables",
      "CSS",
      "Other"
     ]
    },
    {
     "name": "Layers",
     "needed": false,
     "about": "How the file calls them"
    },
    {
     "name": "Modes",
     "needed": false,
     "about": ""
    },
    {
     "name": "Leads",
     "needed": false,
     "about": "Which side is changed first",
     "words": [
      "Design",
      "Code",
      "Both",
      "Unknown"
     ]
    },
    {
     "name": "Version",
     "needed": false,
     "about": ""
    },
    {
     "name": "Last checked",
     "needed": false,
     "about": "Date and by what"
    },
    {
     "name": "Owner",
     "needed": false,
     "about": ""
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "TOK-01",
     "Raw values and roles",
     "repo tidemark-tokens, tokens.json",
     "DTCG older form",
     "core, role",
     "light, dark",
     "Code",
     "2.4.0",
     "2026-02-09, token_tool.py, no fault",
     "Invented Developer",
     "Variables in Figma are written from it"
    ]
   ]
  },
  {
   "sheet": "05-Components",
   "kind": "components",
   "columns": [
    {
     "name": "Component ID",
     "needed": true,
     "about": "CMP-01"
    },
    {
     "name": "Component",
     "needed": true,
     "about": "Name as in code"
    },
    {
     "name": "Purpose",
     "needed": false,
     "about": ""
    },
    {
     "name": "Library",
     "needed": false,
     "about": "LIB-"
    },
    {
     "name": "Status",
     "needed": false,
     "about": "",
     "words": [
      "Draft",
      "Experimental",
      "Stable",
      "Deprecated",
      "Unknown"
     ]
    },
    {
     "name": "Replaced by",
     "needed": false,
     "about": "CMP-"
    },
    {
     "name": "Platforms",
     "needed": false,
     "about": ""
    },
    {
     "name": "States agreed",
     "needed": false,
     "about": ""
    },
    {
     "name": "Documentation",
     "needed": false,
     "about": "Link"
    },
    {
     "name": "Owner",
     "needed": false,
     "about": ""
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "CMP-01",
     "Button",
     "Starts the action of a view",
     "LIB-02",
     "Stable",
     "",
     "Web; iOS; Android",
     "normal, focus, pressed, not available, busy",
     "https://docs.example/tidemark/button",
     "",
     ""
    ],
    [
     "CMP-02",
     "BoatRow",
     "One boat in a list",
     "LIB-02",
     "Stable",
     "",
     "Web; iOS; Android",
     "normal, chosen, not free",
     "",
     "",
     "Not documented"
    ],
    [
     "CMP-03",
     "OldPicker",
     "Choose a day",
     "LIB-02",
     "Deprecated",
     "CMP-04",
     "Web",
     "",
     "",
     "",
     "Still in the back office"
    ],
    [
     "CMP-04",
     "DayPicker",
     "Choose a day or several",
     "LIB-02",
     "Experimental",
     "",
     "Web",
     "normal, focus, taken, chosen",
     "https://docs.example/tidemark/day",
     "",
     ""
    ]
   ]
  },
  {
   "sheet": "06-Patterns",
   "kind": "patterns",
   "columns": [
    {
     "name": "Pattern ID",
     "needed": true,
     "about": "PTN-01"
    },
    {
     "name": "Pattern",
     "needed": true,
     "about": ""
    },
    {
     "name": "Problem",
     "needed": false,
     "about": ""
    },
    {
     "name": "Components",
     "needed": false,
     "about": "CMP-"
    },
    {
     "name": "Status",
     "needed": false,
     "about": "",
     "words": [
      "Draft",
      "Experimental",
      "Stable",
      "Deprecated",
      "Unknown"
     ]
    },
    {
     "name": "Documentation",
     "needed": false,
     "about": ""
    },
    {
     "name": "Known exceptions",
     "needed": false,
     "about": ""
    },
    {
     "name": "Owner",
     "needed": false,
     "about": ""
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "PTN-01",
     "Cancel with a way back",
     "People cancel by mistake",
     "CMP-01",
     "Stable",
     "https://docs.example/tidemark/cancel",
     "Back office asks before",
     "",
     ""
    ]
   ]
  },
  {
   "sheet": "07-Themes",
   "kind": "themes",
   "columns": [
    {
     "name": "Theme",
     "needed": true,
     "about": "Name"
    },
    {
     "name": "Kind",
     "needed": true,
     "about": "",
     "words": [
      "Light or dark",
      "Contrast",
      "Brand",
      "Density",
      "Season",
      "Other"
     ]
    },
    {
     "name": "Where the values are",
     "needed": false,
     "about": "TOK-"
    },
    {
     "name": "Complete",
     "needed": false,
     "about": "Has every role a value?",
     "words": [
      "Yes",
      "No",
      "Unknown"
     ]
    },
    {
     "name": "Valid from - until",
     "needed": false,
     "about": ""
    },
    {
     "name": "How it is switched",
     "needed": false,
     "about": ""
    },
    {
     "name": "Status",
     "needed": false,
     "about": "",
     "words": [
      "Draft",
      "Experimental",
      "Stable",
      "Deprecated",
      "Unknown"
     ]
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "light",
     "Light or dark",
     "TOK-01",
     "Yes",
     "",
     "Follows the device",
     "Stable",
     ""
    ],
    [
     "dark",
     "Light or dark",
     "TOK-01",
     "Yes",
     "",
     "Follows the device",
     "Stable",
     ""
    ],
    [
     "dense",
     "Density",
     "TOK-01",
     "No",
     "",
     "Back office only",
     "Experimental",
     "Buttons have no dense value"
    ]
   ]
  },
  {
   "sheet": "08-Platforms",
   "kind": "platforms",
   "columns": [
    {
     "name": "Platform",
     "needed": true,
     "about": ""
    },
    {
     "name": "Supported",
     "needed": true,
     "about": "",
     "words": [
      "Supported",
      "Conditional",
      "Blocked",
      "Unknown",
      "Requires engineering"
     ]
    },
    {
     "name": "Framework",
     "needed": false,
     "about": ""
    },
    {
     "name": "Technical details",
     "needed": false,
     "about": "Link or REF-; not copied here"
    },
    {
     "name": "Own forms",
     "needed": false,
     "about": "Where it departs on purpose"
    },
    {
     "name": "Verification status",
     "needed": false,
     "about": "",
     "words": [
      "Unverified",
      "Documented",
      "Implementation verified",
      "Performance measured",
      "Engineering approved"
     ]
    },
    {
     "name": "Source",
     "needed": false,
     "about": ""
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "Web",
     "Supported",
     "invented UI kit",
     "Technical-Project-Config.xlsx",
     "",
     "Implementation verified",
     "REF-02",
     ""
    ],
    [
     "iOS",
     "Supported",
     "",
     "",
     "Back at the edge",
     "Documented",
     "REF-03",
     ""
    ],
    [
     "Android",
     "Conditional",
     "",
     "",
     "Menu with shadow until June",
     "Documented",
     "REF-03",
     "Day picker missing"
    ],
    [
     "Kiosk",
     "Unknown",
     "",
     "",
     "",
     "Unverified",
     "",
     "Asked by sales"
    ]
   ]
  },
  {
   "sheet": "09-Naming",
   "kind": "naming",
   "columns": [
    {
     "name": "Rule ID",
     "needed": true,
     "about": "NAM-01"
    },
    {
     "name": "Applies to",
     "needed": true,
     "about": "",
     "words": [
      "Tokens",
      "Components",
      "Properties",
      "Variants",
      "Files",
      "Layers",
      "Other"
     ]
    },
    {
     "name": "Rule",
     "needed": true,
     "about": ""
    },
    {
     "name": "Example",
     "needed": false,
     "about": ""
    },
    {
     "name": "Not",
     "needed": false,
     "about": ""
    },
    {
     "name": "Source",
     "needed": false,
     "about": ""
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "NAM-01",
     "Tokens",
     "role.area.purpose, small letters",
     "role.text.muted",
     "role.grey",
     "REF-01",
     ""
    ],
    [
     "NAM-02",
     "Properties",
     "The same word in design and code",
     "tone",
     "type, kind",
     "REF-02",
     ""
    ]
   ]
  },
  {
   "sheet": "10-Constraints",
   "kind": "constraints",
   "columns": [
    {
     "name": "Constraint ID",
     "needed": true,
     "about": "CON-01"
    },
    {
     "name": "Constraint",
     "needed": true,
     "about": ""
    },
    {
     "name": "Hard or soft",
     "needed": true,
     "about": "",
     "words": [
      "Hard",
      "Soft",
      "Preference",
      "Assumption",
      "Unknown",
      "Dependency",
      "Configurable"
     ]
    },
    {
     "name": "Applicable scope",
     "needed": false,
     "about": "Platform or component"
    },
    {
     "name": "Design impact",
     "needed": false,
     "about": ""
    },
    {
     "name": "Alternative",
     "needed": false,
     "about": ""
    },
    {
     "name": "Source",
     "needed": false,
     "about": "REF-"
    },
    {
     "name": "Verification status",
     "needed": false,
     "about": "",
     "words": [
      "Unverified",
      "Documented",
      "Implementation verified",
      "Performance measured",
      "Engineering approved"
     ]
    },
    {
     "name": "Owner",
     "needed": false,
     "about": ""
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "CON-01",
     "No new raw colour without the owner",
     "Hard",
     "All",
     "Use a role that exists",
     "Propose to the owner",
     "REF-03",
     "Documented",
     "Invented Lead",
     ""
    ],
    [
     "CON-02",
     "Fonts of the apps cannot be loaded later",
     "Unknown",
     "iOS; Android",
     "Other languages may lack letters",
     "",
     "",
     "Unverified",
     "Invented Developer",
     ""
    ]
   ]
  },
  {
   "sheet": "11-Code-Mapping",
   "kind": "mapping",
   "columns": [
    {
     "name": "Mapping ID",
     "needed": true,
     "about": "MAP-01"
    },
    {
     "name": "In design",
     "needed": true,
     "about": "Name of a part or property that differs"
    },
    {
     "name": "In code",
     "needed": false,
     "about": ""
    },
    {
     "name": "Kind",
     "needed": false,
     "about": "",
     "words": [
      "Component",
      "Property",
      "Value",
      "Token",
      "State"
     ]
    },
    {
     "name": "Agreement",
     "needed": false,
     "about": "",
     "words": [
      "Same thing",
      "Differs",
      "Only in design",
      "Only in code",
      "Unknown"
     ]
    },
    {
     "name": "Leads",
     "needed": false,
     "about": "",
     "words": [
      "Design",
      "Code",
      "Unknown"
     ]
    },
    {
     "name": "Reference",
     "needed": false,
     "about": "File or link"
    },
    {
     "name": "Last checked",
     "needed": false,
     "about": ""
    },
    {
     "name": "Notes",
     "needed": false,
     "about": "Only what differs; what has the same name needs no row"
    }
   ],
   "example": [
    [
     "MAP-01",
     "BoatRow, chosen",
     "BoatRow, isActive",
     "State",
     "Same thing",
     "Code",
     "REF-02",
     "2026-02-09",
     ""
    ],
    [
     "MAP-02",
     "Button, busy",
     "",
     "State",
     "Only in design",
     "Design",
     "REF-02",
     "2026-02-09",
     "To be built"
    ]
   ]
  },
  {
   "sheet": "12-Governance",
   "kind": "governance",
   "columns": [
    {
     "name": "Topic",
     "needed": true,
     "about": ""
    },
    {
     "name": "Who decides",
     "needed": true,
     "about": "Role or name"
    },
    {
     "name": "Way",
     "needed": false,
     "about": "How it is asked, where"
    },
    {
     "name": "Takes about",
     "needed": false,
     "about": "Only if agreed"
    },
    {
     "name": "Source",
     "needed": false,
     "about": ""
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "New component",
     "Invented Lead",
     "Proposal in the channel, looked at each Tuesday",
     "",
     "REF-03",
     ""
    ],
    [
     "Publishing the library",
     "Invented Lead",
     "",
     "",
     "REF-03",
     "Nobody else"
    ]
   ]
  },
  {
   "sheet": "13-Decisions",
   "kind": "decisions",
   "columns": [
    {
     "name": "Decision ID",
     "needed": true,
     "about": "DEC-01"
    },
    {
     "name": "Decision",
     "needed": true,
     "about": ""
    },
    {
     "name": "Rationale",
     "needed": false,
     "about": ""
    },
    {
     "name": "Affected design",
     "needed": false,
     "about": "CMP-, TOK-, PTN-"
    },
    {
     "name": "Approval status",
     "needed": false,
     "about": "",
     "words": [
      "PROPOSED",
      "IN_REVIEW",
      "APPROVED",
      "REJECTED",
      "SUPERSEDED"
     ]
    },
    {
     "name": "Date",
     "needed": false,
     "about": ""
    },
    {
     "name": "Owner",
     "needed": false,
     "about": ""
    },
    {
     "name": "Ends",
     "needed": false,
     "about": "For an exception"
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "DEC-01",
     "OldPicker stays in the back office until version 3",
     "No time before the season",
     "CMP-03",
     "APPROVED",
     "2026-01-20",
     "Invented Lead",
     "3.0.0",
     ""
    ],
    [
     "DEC-02",
     "A colour for late returns",
     "",
     "TOK-01",
     "PROPOSED",
     "2026-02-08",
     "Invented Designer",
     "",
     ""
    ]
   ]
  },
  {
   "sheet": "14-Health-Metrics",
   "kind": "metrics",
   "columns": [
    {
     "name": "Metric",
     "needed": true,
     "about": "A question with yes and no"
    },
    {
     "name": "Counts",
     "needed": true,
     "about": "What is yes"
    },
    {
     "name": "Out of",
     "needed": true,
     "about": ""
    },
    {
     "name": "Left out",
     "needed": false,
     "about": ""
    },
    {
     "name": "Now",
     "needed": false,
     "about": "Or: not known"
    },
    {
     "name": "Looked at",
     "needed": false,
     "about": "How many of how many"
    },
    {
     "name": "Date",
     "needed": false,
     "about": ""
    },
    {
     "name": "Target",
     "needed": false,
     "about": "Your own, or empty"
    },
    {
     "name": "Why this target",
     "needed": false,
     "about": ""
    },
    {
     "name": "Risk of misreading",
     "needed": false,
     "about": ""
    },
    {
     "name": "Owner",
     "needed": false,
     "about": ""
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "Built from the system",
     "every part of the screen is from it",
     "screens in use",
     "screens that end in May",
     "31 of 34",
     "34 of 52",
     "2026-02-10",
     "",
     "",
     "says nothing about good use",
     "Invented Lead",
     "Portal could not be opened"
    ],
    [
     "Off the old picker",
     "uses DayPicker",
     "places that had OldPicker in January",
     "",
     "2 of 6",
     "6 of 6",
     "2026-02-10",
     "6 of 6",
     "version 3 takes it away",
     "",
     "",
     ""
    ]
   ]
  },
  {
   "sheet": "15-References",
   "kind": "references",
   "columns": [
    {
     "name": "Reference ID",
     "needed": true,
     "about": "REF-01"
    },
    {
     "name": "Document name",
     "needed": true,
     "about": ""
    },
    {
     "name": "Kind",
     "needed": false,
     "about": "",
     "words": [
      "Tokens",
      "Code",
      "Library",
      "Brand book",
      "Guideline",
      "Research",
      "Other"
     ]
    },
    {
     "name": "Link",
     "needed": false,
     "about": ""
    },
    {
     "name": "Version",
     "needed": false,
     "about": ""
    },
    {
     "name": "Date",
     "needed": false,
     "about": ""
    },
    {
     "name": "Notes",
     "needed": false,
     "about": ""
    }
   ],
   "example": [
    [
     "REF-01",
     "tokens.json",
     "Tokens",
     "repo tidemark-tokens",
     "2.4.0",
     "2026-02-09",
     ""
    ],
    [
     "REF-02",
     "Component code",
     "Code",
     "repo tidemark-ui",
     "2.4.0",
     "2026-02-09",
     ""
    ],
    [
     "REF-03",
     "Tidemark handbook",
     "Guideline",
     "https://docs.example/tidemark",
     "",
     "2026-01-15",
     ""
    ]
   ]
  }
 ]
}

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
