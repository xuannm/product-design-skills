# xnm-design-system-governance

> Run a design system that has users and find what to improve in it: doubles, missing variants, tokens in the wrong role, chances to reuse, and what each proposed change touches; also decisions, contributions, versions, migration, design debt and health report. Use when a system has grown wild, or a part is to be merged, replaced, renamed or removed. Not for starting or cutting a system (xnm-design-system-foundations), one Figma file against its system (xnm-design-system-lint) or notes for a release (xnm-design-release-notes).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Design System Governance

Use when a design system has more than one team depending on it. Governance is how the system changes without breaking its users and how its users change the system without forking it.

## Industry
Written for any industry. One is named or shown (`--fintech`, `Industry: health`, the product itself): apply on top each pack that is there, `xnm-<industry>-pack` or a file the user attached: its `references/xnm-design-system-governance.md`, else its `references/domain-brief.md`. The stricter rule wins, a problem is reported once, packs are named. No pack: say so, go on, list what a specialist should check. Ask only if the industry is unclear and changes the result, once.

## The answer
- **Conclusion first**, then evidence, what is to be decided and by whom, next step; in the user's language and form. Who decides gets verdict, risk and choice; who designs what, where and why; who builds values, states and criteria. The reader changes order, length and words, never a finding or its level.
- **The user picks the depth,** in any words. Nothing said and the job is a screen, a flow, a document or more: before the work one question with one answer to click (`AskUserQuestion`; no such tool: A, B, C), then wait. Quick: the few points that matter. Standard: all main ones, serious ones checked again. Deep: every case, state and source. Say what each leaves out and mark the one you advise: deep where an error can harm people, rights, privacy, money or data, for many linked screens, roles or markets, before a release or handover; else standard. How: `depth.md` of `xnm`. No question for one element (quick), a depth already chosen or handed over, "you choose", or nobody there to answer: take what you would advise. A risk is looked at closely at every depth.
- **No longer than needed,** and nothing nobody asked for. The template is for a report that is asked for or shared, without empty parts or the work done.
- **Always in:** evidence, a risk to safety, privacy or money, a contradiction, what could not be judged. Nothing wrong: say so plainly; an optional check holds up no yes.
- Close with one next step, one line the user can send back, without a skill name; none for a bare result.

## The result as a page
**A result that is more than a short answer is handed over as an HTML report, unasked,** kind `analysis`; the reply holds its conclusion in three to five lines. **The order is fixed: overview (the answer, key figures, a picture), figures as charts, problems in short, and only then the detail**, what next, and the full list in an appendix. Never a row of findings first. A template below says what belongs in, not in which order. Before the first line read `report.md` in the references of `xnm-presentation-website`; build with its `report_site.py` (`start`, `check` without a fault, `build`), and look at it once. In the reply only: a question, one element, a quick look, or the user wants it so. A form the user names (Word, slides, Figma) is kept, in the same order. Texts checked string by string, trackers and forms stay a workbook, designs stay in the design file.

## Inputs
- The system's current state: tokens, components, patterns, libraries in design and code.
- The teams that use it and how they are organised.
- Who maintains it, with how much time.
- Pain reported by users: slow answers, breaking changes, missing components, local copies.

## Which part of this skill
| Asked for | Read when it is asked |
|---|---|
| What to improve, doubles, missing variants, wrong roles, reuse, proposals with their effect | `references/analysis.md`, with `scripts/system_map.js` and `scripts/system_map.py` |
| How the system stands, design debt, health in numbers | `references/audit-and-health.md` |
| One change, a move from old to new, "may we delete this" | `references/change-and-migration.md` |
| How the system is run | the process below |

## Process
1. **Choose the operating model** and write down who decides:
   | Model | How it works | Fits |
   |---|---|---|
   | Central | A dedicated team builds and decides | Many products, strong need for consistency |
   | Federated | Members of product teams build; a small group curates | Mature teams, limited central budget |
   | Hybrid | A core team owns foundations and review; product teams contribute components | Most organisations |
   Name the roles: owner, maintainers for design and for code, reviewers for accessibility and content, contributors.
2. **Define the decision path for a need** raised by a product team:
   | Question | Outcome |
   |---|---|
   | Can an existing component do it as is? | Use it |
   | With a small extension that others would use? | Contribute the extension |
   | Is it new, and needed in three or more places? | Propose a new component |
   | Is it specific to one product? | Build it locally from tokens; record it; review later |
3. **Write the contribution process** with a time limit on each step: proposal (need, evidence, uses) → triage → design and specification with `xnm-component-spec` → review (design, code, accessibility, content) → build in both libraries → documentation → release. State the criteria for acceptance and who signs off.
4. **Set versioning.** Semantic versioning for the code and token packages: patch for fixes, minor for additions, major for breaking changes. The design library states which code version it matches. Define what counts as breaking: removing or renaming a component, property or token; changing default behaviour; a visual change that alters layout.
5. **Set the deprecation steps:** announce with the reason and the replacement; mark as deprecated in design and code, with a warning; keep working for a stated period or number of releases; provide a migration guide or an automated change where possible; remove in a major version.
6. **Write release notes** for every release: added, changed, deprecated, removed, fixed; whether users must act; before and after pictures for visual changes.
7. **Set the documentation standard** for every component and pattern: purpose and usage, properties, states, accessibility, content rules, do and do not, code and design links, status (`experimental`, `stable`, `deprecated`), change log. Nothing is `stable` without it.
8. **Set up support:** one channel for questions, office hours, a public backlog and roadmap, a response-time target.
9. **Define quality gates** for anything released: accessibility checks, visual regression tests, all themes, responsive behaviour, documentation complete, design and code in parity.
10. **Measure and review:**
    | Measure | Shows |
    |---|---|
    | Adoption: share of product screens or code using system components and tokens | Reach |
    | Detach and override rates | Fit |
    | Time to build a standard screen | Efficiency |
    | Consistency and accessibility defects in products | Quality |
    | Contribution count and time from proposal to release | Health of the process |
    | User satisfaction of designers and developers | Trust |
    Review quarterly and change the roadmap from the results.

## Rules
| Code | Rule |
|---|---|
| DSG-01 | Decision rights and maintainers are named for design, code, accessibility and content |
| DSG-02 | There is one written path from a product need to use, extend, add or build locally |
| DSG-03 | Each contribution step has an owner and a time limit |
| DSG-04 | Packages follow semantic versioning, and breaking changes are defined in writing |
| DSG-05 | Nothing is removed without deprecation: notice, replacement, period, migration guide |
| DSG-06 | Every release has notes that say whether users must act |
| DSG-07 | A component is `stable` only with complete documentation and design and code in parity |
| DSG-08 | Local components are recorded and reviewed for promotion or convergence |
| DSG-09 | Adoption, fit and quality are measured and reviewed on a schedule |
| DSG-11 | A share names what was looked at, out of what, and what could not be opened; a part is never reported as the whole |
| DSG-12 | Nothing shared is published, replaced, renamed or deleted without its owner's yes |
| DSG-13 | A proposed change says what it solves, which places, parts and screens it touches, what could not be counted and who decides |
| DSG-10 | Users have one support channel with a response-time target and a visible roadmap |

## Weak and strong
| | Weak | Strong |
|---|---|---|
| Decisions | "Ask around" | Named maintainers; a weekly triage of 30 minutes |
| Contribution | Requests vanish into a chat | A form, triage within 5 working days, status visible on a board |
| Local needs | Teams fork the button | "Build locally from tokens, register it; reviewed for promotion each quarter" |
| Breaking change | A property renamed in a minor release | Major version; the old name works for two releases with a warning and a migration guide |
| Release notes | "Various fixes" | "Changed: Select now opens on Down arrow. Action: none. Deprecated: `Dropdown`, use `Select` by v5" |
| Status | Everything looks equally finished | `experimental`, `stable`, `deprecated` on every component |
| Measure | "People seem to like it" | "71 % of screens use system components; Table detached in 38 % of uses: redesign planned" |

## Output
```
# Design system governance – <system> – <date>
## Operating model and roles
## Decision path for a product need
## Contribution process: step · owner · time limit · criteria
## Versioning and the definition of a breaking change
## Deprecation steps and periods
## Release notes template
## Documentation standard and status labels
## Support: channel, office hours, response target, roadmap
## Quality gates
## Measures, baselines and review cadence
```

*Lite version: the scripts and test data are left out to keep this file small. Without them, record every script check as NOT_CHECKED; the full version is the file of the same name without `.lite`.*

---

## File: `references/analysis.md`

# From use to proposals

Read when somebody asks for doubles, missing variants, wrong roles of tokens, chances to reuse, or what each proposed change would touch. The state of the whole system in numbers: `audit-and-health.md`. Carrying one change out: `change-and-migration.md`.

A list of parts shows what was meant; use shows what is needed. Read both, then judge.

## 1. Read
1. With Figma: run `scripts/system_map.js` page by page in the library file **and** in the files that use it; it changes nothing. Save each answer as a file.
2. `python scripts/system_map.py find map.json map-2.json --json findings.json`. The end of its answer names what was not read; that goes into the report.
3. Without a connection: ask for a list of parts with variants and for screens. From pictures come questions about look and purpose, never names of tokens, bindings, detached parts or counts.
4. Names, status, exceptions: the team's documentation first. What was agreed is no finding.

Beside it, when the files exist: `token_tool.py check` (`xnm-design-tokens`) for the token file itself; `component_tool.py similar` and `variants` (`xnm-component-spec`) for a list of parts; `compare` for design beside code.

## 2. Judge each candidate
The script finds, a person decides. Open one real place of each before it becomes a finding.

| Group | Is one when | Is none when | Answer |
|---|---|---|---|
| **DUP** doubles | a change to one would always be right for the other | they look alike and mean different things, or change for different reasons | keep the one with more states, better access and wider use; carry over what only the other can; **or keep both and say in the documentation when which** |
| **GAP** hole in the grid | the neighbours have it and the case occurs | the combination makes no sense: write it down as not allowed | draw it, or `not_allowed` |
| **GAP** same change by hand, detached parts | several teams or screens need the same thing | one designer's habit; the part could do it and nobody knew | ask what they needed; then the order in `variants.md` of `xnm-component-spec`: mode, text, swap, on and off, slot, variant, own part. Or explain what exists |
| **ROL** wrong role | the token's purpose and its place differ, also when the colour is right today | the system allows it in writing | the role that fits; if none does, that is a missing role, not a wrong choice |
| **REU** built by hand like a part | same purpose as the part | purpose differs | use the part; first ask why it was not used |
| **REU** same build, no part | one purpose, several products or many screens | alike by chance; a list on one screen | see below |

**Right colour, wrong role** is the fault that hides best: it looks sound until a theme, a brand or one of the two roles changes. Say in which mode it shows; `impact` with `rebind` compares the values. Text roles on fills, border roles as grounds, a status colour as decoration, `on-` colours away from their ground, the token of one part inside another.

**Where a repeated build belongs**
| Seen | Becomes |
|---|---|
| in one place, nothing like it planned | stays local, built from tokens |
| again and again in one product, with its content | a recipe of that product, made of the system's parts |
| in several products, free of their content | a part of the system: `xnm-component-spec` |

A part that needs a new switch for each user was the wrong one: take it apart again, let each case keep what it needs, then look for what is really common. Two copies cost less than one wrong part.

**Certain** is only what was read (a raw value, a variable that is gone). **Likely** needs one look, **ask** needs a person who knows the purpose. Do not raise a level because the number is large.

## 3. Weigh each proposal
Several findings with one cause become one proposal: a missing `danger` tone explains the changed fills, the detached copies and the second button. For each choice of weight also name the smaller answer and "leave it".

Write them as `proposals.json` (form at the top of the script) and run `python scripts/system_map.py impact proposals.json map.json ...`. It counts places, parts that contain it, screens, changes by hand that may be lost, detached copies that stay behind, and modes in which the look changes.

| Then add by hand | |
|---|---|
| What gets better, for whom | people who use the product first, then teams |
| What it hits | behaviour, keyboard, contrast, longest text, code, documentation; "not known" where nobody looked |
| If nothing is done | does it grow with each new screen |
| Way back | the old one beside the new, until when |
| Who decides | owner, by name or role; effort only from those who do the work |

| Way | Do |
|---|---|
| single places | repair now, with a look at each mode |
| adds | specify, check that the finding goes away, publish as an addition |
| changes the look | pictures before and after of every screen reached; its owner says yes |
| breaks | own plan after `change-and-migration.md`, never beside other changes |

Order: people shut out or misled, then what grows, then what others wait for, then cost. **Additions come before removals:** the missing variant first, then the copies move over, then the double goes. No total score: a number made of guesses looks surer than it is.

A designer's action after an update, lost changes by hand and other outer sizes count as breaking, also when the name stays.

## 4. Answer
First three lines: what costs most, what to do first, what needs a decision. Then:

| Proposal | Solves | Evidence (places, sure) | Touches | Way | If left | Who decides |
|---|---|---|---|---|---|---|

Below it, only if there is something: candidates looked at and dropped, with the reason, so that nobody finds them again; what was not read. Nothing is merged, bound, renamed or published without a yes to exactly that.

## Sources
Ideas in own words; looked up on 30 December 2026.
- Roles by meaning, not by equal colour: [Atlassian, design tokens](https://atlassian.design/foundations/tokens/design-tokens/). `on` colours and containers: [Android, colour roles](https://developer.android.com/design/ui/wear/guides/styles/color/roles-tokens).
- Part, recipe, one-off: [Brad Frost](https://bradfrost.com/blog/post/design-system-components-recipes-and-snowflakes/). Copies and wrong parts: [Sandi Metz](https://sandimetz.com/blog/2016/1/20/the-wrong-abstraction).
- What breaks for designers: [GitLab, Pajamas](https://design.gitlab.com/get-started/uik-breaking-changes).
- Inserted, detached and used across files, where the plan allows it: [Figma, library analytics](https://developers.figma.com/docs/rest-api/library-analytics-endpoints). It answers "who else uses it" better than any map of single files.

---

## File: `references/audit-and-health.md`

# Looking through a whole system: debt and health

For "find our design debt", "audit the system", "health report". One Figma file against its system: `xnm-design-system-lint`.

## First: what can be seen
Write down before the first finding: which files, pages, products, code; which not, and why. Each statement has one of four grounds:

| Ground | Means | May say |
|---|---|---|
| read | from the file, variables, code | is, has, count |
| seen | from a picture | looks like; no names, bindings, detached parts |
| not reached | no access, not given | not checked. Never "missing", never "fine" |
| not known | who else uses it, why it is so | a question with a name |

Part of a library read is part of an audit, and is called that in the first line.

## The inventory
Only as wide as the question. For each thing: ID that stays · name · kind (token, component, pattern) · where from · status · what it hangs on · platforms, themes · where used (seen) · documentation · ground of the row. In a table of the team, or CSV.

## Where debt sits
| Kind | Look for | Tool | Easily wrong |
|---|---|---|---|
| Tokens | doubles, broken or circular references, missing themes, typed values, skipped layers, old ones still in use | `token_tool.py check`, `inventory` | two roles with one value are two decisions |
| Use | the same change by hand, detached parts, roles used against their purpose, frames built like a part | `system_map.py find`: `analysis.md` | a repetition is a question, not a fault |
| Components | two for one purpose, variants nobody needs, missing states, own copies | `component_tool.py variants`, `similar` in `xnm-component-spec` | alike in look is not alike in purpose |
| Look | nearly equal sizes, distances, colours, icons | counting, then eyes | an exception with a reason |
| Behaviour | the same act behaves in two ways; focus, errors, undo | walk the main tasks | platforms may differ |
| Access, languages | contrast, keyboard, names, enlarged and long text, right to left, letters of the script | measured where possible | contrast on pictures |
| Documentation | older than the part, dead links, nobody named | dates | |
| Code | design only, code only, other names, values, defaults | `token_bridge.py compare`, `component_tool.py compare` | same thing with two names |

**No fault:** values of logos, pictures, maps, content that is itself a colour; something agreed with a reason and an end (note it, with the end); a platform's own way; few uses. Nothing found is a result.

## A finding
`ID | level | certain or likely | what, where, evidence | hits which parts and whom | repair | hangs on | what has to move | how to see that it is right`

Order: people shut out or misled → grows with each new screen → costs work again and again → looks untidy. How often it occurs is counted or "not counted". Fit it to the time the team has; the rest is a list, not a plan.

## Health in numbers
Only what somebody will act on; three to five questions. For each: why, what counts, out of what, what is left out, date.

| Question | Yes means | Out of |
|---|---|---|
| Built from the system | every part of the screen comes from it, or is listed as an exception | screens in use |
| Bound to values | colour, distance, type hang on tokens | places looked at |
| States complete | the states this part needs exist | parts |
| Documented | purpose, properties, access, newer than the last change | parts |
| Design equals code | compared, no open difference | parts that have both |
| Off the old one | no longer uses it | places that used it at the start |

`python scripts/system_health.py table.csv` counts a table with yes, no, unknown, not applicable: the share of what was looked at, and the range in which the true one lies while something is unknown. **The share of the part you could open is not the share of the whole.** Two shares over different things are no trend.

**Targets** come from the project: where we are, what hurts, what a quarter can change. There is no number that holds for all, and none is quoted without its source. A share can rise while people are worse off (all bound to the wrong token): put a question about the products beside it.

For managers: three lines. How it stands with its ground, what it costs, what we ask for.

---

## File: `references/change-and-migration.md`

# Changing a system that others use

Read for "what does this change touch", "how do we move from old to new", "may I rename, delete, publish this".

## Before
| Field | |
|---|---|
| Now → then | value, name, property, look, **behaviour** |
| Why | need, fault, wish |
| Who uses it | counted where one can look; **"not known"** where not: other files, apps, mails, partners |
| Breaks | whom, how one notices |
| Way over, way back | |
| Who decides | owner, by name or role |

**What reaches what.** Follow the references upwards from the thing that changes: raw value → roles → parts → screens. Ask at which level the change is meant: a raw value moves everything on it, a role only its purpose. "Changing the main colour" is often meant for the role. `token_tool.py diff old new --pages …` finds what hangs on it in the files given; say which products were not among them. For parts, and for tokens in Figma, `system_map.py impact` counts places, parts around it and screens (`analysis.md`).

| Change | Is |
|---|---|
| a new token, part, property with a default as before | addition |
| corrected value, same purpose | small; look at contrast and layout |
| name, property, value of a property taken away or renamed | **breaks** |
| other default, other behaviour, other height | **breaks**, also when the name stays and the picture is alike |

A change of behaviour that looks the same is the most dangerous: no tool shows it and people stumble over it.

## The way over
1. New beside old. The old name leads to the new thing where that is possible; marked deprecated, with what to take instead and until when.
2. First a team that wants it and where a fault costs little; what is heavy (payment, sign-in) not first and not last-minute.
3. For each team: what a script can do (names), what a hand must (behaviour), how long about, only if they said so.
4. Checked: pictures before and after, keyboard, the main task, the longest text, each theme.
5. Counted: places that used the old one at the start, still using it now.
6. Old one off only when the count is zero **and** those who could not be seen have been asked, in a version that says so.

**Way back:** the former version stays available; who decides to go back, by what sign.

## What is not done without the owner's yes
Publishing or replacing a shared library, deleting or renaming what is published, changing values in a file others draw from, detaching to get a change through. "Looks good" from a user of the library is no approval by its owner. What is made ready: the change as a proposal beside the original, list of who has to act, text for the release (`xnm-design-release-notes`). Never say published, merged or deleted unless it was done here and read back.

"No hits" means: not used where we looked. Such things are candidates; mark, wait, ask, then remove.

## Exceptions
Recorded with what, where, why, who agreed, until when. An exception that turns up a third time is a missing part.

---

## File: `scripts/system_map.js`

// Reads how the parts and variables of a system are used in a Figma file, and changes nothing. Run it with the tool that runs plugin code in a
// file (such as use_figma), one page at a time: the ID of the page, or of frames of one page, goes into ROOTS. Save what comes back as JSON for
// system_map.py. One answer of such a tool holds about 64 000 bytes. If `next` is not empty, run it again with ROOTS = next, save the answer in
// another file and give all files to system_map.py together. What lies inside an instance belongs to its component; only what was changed there is told.
const ROOTS = ["0:1"];
const BYTES = 45000;
const uses = {}, hand = {}, binds = {}, shapes = {}, tokens = {}, parts = {}, detached = [], next = [], label = {};
let used = 0;
const has = (n, k) => k in n;
const size = r => { let b = 1; for (const c of JSON.stringify(r)) b += c.charCodeAt(0) < 128 ? 1 : c.length > 1 ? 4 : 3; return b; };
const hex = c => "#" + ["r", "g", "b"].map(k => Math.round(c[k] * 255).toString(16).padStart(2, "0")).join("");
function count(store, row, id) {
  const key = JSON.stringify(row);
  if (!store[key]) { store[key] = Object.assign({}, row, { n: 0, at: [] }); used += size(store[key]) + 30; }
  store[key].n++;
  if (store[key].at.length < 5) { store[key].at.push(id); used += id.length + 3; }
}
async function token(id, depth) {
  const v = await figma.variables.getVariableByIdAsync(id);
  if (!v) return "gone";
  if (label[id]) return label[id];
  const c = await figma.variables.getVariableCollectionByIdAsync(v.variableCollectionId), values = {};
  // Two variables of different collections can have one name: the second one carries its collection.
  const name = label[id] = tokens[v.name] ? v.name + " (" + (c ? c.name : id) + ")" : v.name;
  const t = tokens[name] = { collection: c ? c.name : "", values };
  if (v.description) t.description = v.description.slice(0, 100);
  for (const [m, x] of Object.entries(v.valuesByMode)) {
    const mode = c && c.modes.find(k => k.modeId === m), mine = mode ? mode.name : m;
    if (x && x.type === "VARIABLE_ALIAS") values[mine] = "{" + (depth < 6 ? await token(x.id, depth + 1) : "deeper") + "}";
    else values[mine] = x && typeof x === "object" ? hex(x) + (x.a < 1 ? Math.round(x.a * 255).toString(16).padStart(2, "0") : "") : x;
  }
  used += size(t) + name.length + 4;
  return name;
}
const DRAWN = ["VECTOR", "BOOLEAN_OPERATION", "STAR", "POLYGON"];
async function paints(n, key) {
  if (!has(n, key) || !Array.isArray(n[key])) return [];
  const out = [];
  for (const p of n[key]) {
    if (p.visible === false || p.type !== "SOLID") continue;
    const b = p.boundVariables && p.boundVariables.color;
    out.push(b ? { token: await token(b.id, 0) } : { raw: hex(p.color) });
  }
  return out;
}
const thin = n => has(n, "width") && Math.min(n.width, n.height) <= 2;
const place = (n, key) => n.type === "TEXT" ? "text" : DRAWN.includes(n.type) ? "icon" : key === "strokes" || n.type === "LINE" || thin(n) ? "border" : "ground";
// How a frame is built: T text, P picture, G drawing, <Name> an instance, H row, V column, F free. Equal neighbours count once.
async function build(n, deep) {
  if (n.type === "TEXT") return "T";
  if (n.type === "INSTANCE") return "<" + (await nameOf(n)).part + ">";
  if (DRAWN.includes(n.type) || n.type === "LINE") return "G";
  if (Array.isArray(n.fills) && n.fills.some(p => p.type === "IMAGE" && p.visible !== false)) return "P";
  if (!has(n, "children")) return "B";
  if (deep > 4) return "...";
  const list = [];
  for (const c of n.children) if (c.visible) { const s = await build(c, deep + 1); if (list[list.length - 1] !== s) list.push(s); }
  return (n.layoutMode === "HORIZONTAL" ? "H" : n.layoutMode === "VERTICAL" ? "V" : "F") + "(" + list.join(" ") + ")";
}
const telling = s => s.length < 300 && (s.match(/T|P|G|<[^>]*>/g) || []).length >= 3 && /T|</.test(s);
const known = {};
async function nameOf(n) {
  if (known[n.id]) return known[n.id];
  const m = await n.getMainComponentAsync(), set = m && m.parent && m.parent.type === "COMPONENT_SET";
  return known[n.id] = m ? { part: set ? m.parent.name : m.name, variant: set ? m.name : "", library: !!m.remote } : { part: "gone", variant: "", library: false };
}
const FIELDS = ["fills", "strokes", "effects", "opacity", "cornerRadius", "strokeWeight", "itemSpacing", "paddingLeft", "paddingTop", "paddingRight", "paddingBottom", "fontSize", "fontName", "textStyleId", "fillStyleId", "strokeStyleId", "effectStyleId", "width", "height", "minWidth", "maxWidth", "visible"];
async function changed(n, me, owner) {
  const seen = new Set();
  for (const o of n.overrides || []) {
    const c = o.id === n.id ? n : await figma.getNodeByIdAsync(o.id);
    if (!c) continue;
    for (const f of o.overriddenFields) {
      // The size of the instance itself is how it is placed, not a change of the part.
      if (!FIELDS.includes(f) || (c === n && (f === "width" || f === "height"))) continue;
      const p = f === "fills" || f === "strokes" ? (await paints(c, f))[0] : null;
      const to = p ? p.token || p.raw : typeof c[f] === "number" || typeof c[f] === "boolean" ? String(c[f]) : "";
      const layer = c === n ? "" : c.type === "TEXT" ? "text" : c.name, key = [layer, f, to].join("|");
      if (seen.has(key)) continue;
      seen.add(key);
      count(hand, { part: me.part, layer, field: f, to, owner }, n.id);
    }
  }
}
async function define(n) {
  const set = n.type === "COMPONENT_SET", first = set ? n.defaultVariant || n.children[0] : n;
  const p = { id: n.id, build: first ? await build(first, 0) : "", variants: set ? n.children.map(c => c.name) : [], description: (n.description || "").slice(0, 120) };
  p.properties = Object.entries(n.componentPropertyDefinitions || {}).map(([k, v]) => k.split("#")[0] + ":" + v.type);
  used += size(p) + n.name.length + 4;
  (parts[n.name] = parts[n.name] || []).push(p);
}
const stack = [];
for (const r of [...ROOTS].reverse()) {
  const [id, owner, variant, ground, inside] = Array.isArray(r) ? r : [r, "", "", "", ""], n = await figma.getNodeByIdAsync(id);
  if (!n) return { error: "no node " + id };
  stack.push([n, owner, variant, ground, inside]);
}
let page = stack[0][0];
while (page.type !== "PAGE") page = page.parent;
await figma.setCurrentPageAsync(page);
while (stack.length) {
  const [n, from, was, under, inside] = stack.pop();
  if (used > BYTES) { next.push([n.id, from, was, under, inside], ...stack.reverse().map(([m, ...rest]) => [m.id, ...rest])); break; }
  let owner = from, variant = was, ground = under, shape = inside;
  if (has(n, "visible") && !n.visible) continue;
  if (n.type === "COMPONENT_SET") { await define(n); owner = "part:" + n.name; }
  else if (n.type === "COMPONENT") { if (n.parent.type === "COMPONENT_SET") { variant = n.name; owner = "part:" + n.parent.name; } else { await define(n); owner = "part:" + n.name; variant = ""; } }
  else if (!owner && n.type !== "PAGE" && n.type !== "SECTION") owner = "screen:" + n.name + "#" + n.id;
  if (n.type === "INSTANCE") {
    const me = await nameOf(n);
    count(uses, { part: me.part, variant: me.variant, library: me.library, owner }, n.id);
    await changed(n, me, owner);
    continue;
  }
  if (n.detachedInfo) { const d = { id: n.id, name: n.name, owner, from: n.detachedInfo.componentKey || n.detachedInfo.componentId || "" }; detached.push(d); used += size(d); }
  if (owner && n.type !== "COMPONENT_SET") {
    for (const key of ["fills", "strokes"]) for (const p of await paints(n, key)) {
      const on = place(n, key);
      if (p.token) count(binds, on === "text" || on === "icon" ? { token: p.token, on, ground, owner, variant } : { token: p.token, on, owner, variant }, n.id);
      if (key === "fills" && on === "ground") ground = p.token || p.raw;
    }
    for (const [f, b] of Object.entries(n.boundVariables || {})) {
      const on = /Radius/.test(f) ? "radius" : /padding|Spacing/.test(f) ? "space" : /[wW]idth|[hH]eight/.test(f) && f !== "lineHeight" ? "size" : "";
      if (on && b && b.id) count(binds, { token: await token(b.id, 0), on, owner, variant }, n.id);
    }
  }
  if (n.type === "FRAME" && n.parent.type !== "PAGE" && n.parent.type !== "SECTION" && owner.startsWith("screen:")) {
    const s = await build(n, 0);
    if (telling(s)) { count(shapes, { build: s, owner, inside: shape }, n.id); shape = s; }
  }
  if (has(n, "children")) for (const c of [...n.children].reverse()) stack.push([c, owner, variant, ground, shape]);
}
return { reader: "system-map-1", roots: ROOTS.map(r => Array.isArray(r) ? r[0] : r), file: figma.root.name, page: page.name, pages: figma.root.children.map(p => p.name), next, parts, uses: Object.values(uses), hand: Object.values(hand), binds: Object.values(binds), shapes: Object.values(shapes), detached, tokens };

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
