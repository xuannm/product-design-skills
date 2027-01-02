# Changelog

Versions have three numbers: the last for corrections, the middle when something is added, or renamed or removed with a replacement that is named here, the first when something goes without a replacement or your files can no longer be read.

## 1.13.0 (2027-01-02)

Review decks say more at a glance: before and after, charts, what to correct first. Comments and faults of layout are found by scripts.

- **Review decks have three new pages:** the screen before and after, large and numbered; evidence in six kinds of charts; what to correct first, placed by what can be seen in the design and without days or people.
- **Screens stand in the frame of their device:** display, phone, tablet, laptop, monitor, browser.
- **Critical, major and minor have a shape and a colour each,** the same on every page, and their meaning is said once.
- **Good, bad and not decided have a sign on slides,** not colour alone: tick, cross and "?" beside the word, in boxes, tables and before and after.
- **Decks are looked over by a script:** `deck_look.js` names texts that touch, leave their box or are covered, places nobody filled in and wrong page numbers.
- **Comments in a Figma file are read without being asked,** each time the talk comes back to a deck: `figma_comments.py` tells new from old and keeps one line for each, `deck_look.js` says what stands at the pin.
- **A small pale `XNM`** in the corner at the bottom right of decks, document pages, flow pages, HTML reports, presentations and boards. `"watermark": false` leaves it out. Never on a prototype.
- **Not measured:** checked for form, and the pages were built and looked at once in Figma; no comparison with an AI model was made.

## 1.12.1 (2027-01-02)

- Each command marks with * what it cannot do without, also in the hint behind its name; the form asks for it before the skill is loaded.

## 1.12.0 (2027-01-01)

The menu follows the work of a design team, and a topic is led to its released documents and beyond.

- **New: the life of a topic** (`topic-life.md` of `xnm-design-workflows`): comments answered one by one, aligning with others, next versions from their feedback, official documents, corrections with the places marked. The card of a topic keeps versions and feedback, so that a new chat can go on.
- **New: from an agreed concept to a design system and all screens** (`concept-to-product.md`), proved on the hardest screens first.
- **New pages:** answering a change request and carrying it out, what has to be ready before a baseline, answering a design that a colleague handed in, the official UX and UI documents, a plan for the team, pushing back on feedback.
- **New commands:** `xnm-build-from-concept`, `xnm-compare-designs`, `xnm-continue-topic`, `xnm-prepare-presentation`, `xnm-review`, `xnm-feedback`, `xnm-read-technical-documents`, `xnm-fix-issues`, `xnm-change-request`, `xnm-prepare-baseline`, `xnm-plan-team-work`, `xnm-manage-design-system`. `xnm-uat` now also reads videos and photos.
- **New command `xnm-benchmark`:** collects all pictures and documents on one subject, by maker and state, with a list of what was not found (`collection.md` of `xnm-design-benchmark-research`), or compares them. `xnm-research` stays for the full research.
- **Renamed commands:** `xnm-compare-competitors` is `xnm-research`, a full research; `xnm-write-spec` is `xnm-write-design-documents`.
- **Removed commands, use `xnm` and say what you need:** `xnm-new-feature`, `xnm-draw-flow`, `xnm-find-edge-cases`, `xnm-review-screen`, `xnm-before-handover`, `xnm-prepare-study`, `xnm-learn-from-interviews`. Their skills are all there.
- **No look is invented and offered any more:** without a concept `xnm` asks for one or for examples to follow.
- **A command asks for what is missing:** each names what it needs; what was not typed comes as one form, one field each, also when nothing was typed. Each field has suggestions to click and "You choose"; apps without boxes get the same as 1A, 2C.
- **In ChatGPT and Codex the same jobs by number:** the entry alone shows the list, a number or a name begins one (`jobs.md`, generated from the commands).
- **`help` after any command** says what it gives, with an example, and opens a form for the links and facts it needs.
- **Not measured:** checked for form only; no comparison with an AI model was made.

### Pages and decks, from what the author remarked on results

- **The results of a review go into Figma with one script and one look:** `review_deck.py` builds cover, conclusion, overview, findings in six forms, questions, ideas, limits and the full list; `review-deck.md` says how each page is written. A team sets its own colours, faces, logo and mark.
- **A record of use on a real job** in `evals/results/2027-01-02-in-use`: 20 remarks of a person, what became of them, and what this does not show. Nothing of the job itself.
- **Documents in English:** files and documents are written in English, also when the talk is in another language, unless the project is set up in another language or the user names one. The reply stays in the user's language.
- **After a translation** of a page: look for texts that touch or leave their box.
- **One look for every deck,** whatever skill it comes from and whatever it is made with: `pages.py`, `slide-style.md` of the benchmark and the results of every other skill. In charts the one thing that counts has the main colour, the rest is grey.
- **Cover:** the only page filled with the main colour; title large and medium, cards for author and approver with name, role and department, a dashed place for the logo.
- **A page that opens a part:** light ground, a very large number, a title that cannot be missed, what the part holds with page numbers.
- **Pages:** at least 1080 high, higher when the content needs it, all of one width, 72 free at each side.
- **Kinds of page** (finding, question, idea, limit) are told apart at a glance; ideas are numbered, the strongest large with today and proposal; no layout twice in a row.
- **Colour:** the main colour used sparingly and held in one variable, neutral grey for grounds, lines and tables, no dark page inside; marks on a screen in one colour that the screen does not use.
- **Letters:** page titles semibold, the rest medium or regular; a serif face for the titles where the document should look scholarly, a plain one for the text.
- **Pictures in one scale:** a part is shown in its whole screen with the place marked, not blown up beside small screens.
- **Tables:** lines between the columns and around the whole table, a dark head, light grey stripes, and no stripes where a row is coloured for its meaning.
- **Foot:** name and department standing out, "`<Company>` Confidential", page number; title and version only on the cover.
- **Words:** full sentences people would say, no translated notes; the source is quoted, not described.
- **Every finding opens its place:** the name of page and frame as a link, no IDs; the check reports a finding without one.
- **Problems, not a project plan:** no dates, hours or people that nobody gave.
- **The script for pages in Figma** follows these rules; `author`, `department`, `classification` and `title_font` are new, optional fields.

## 1.11.0 (2027-01-01)

`xnm` is the one way in: it asks, chooses the skills and leads to the end.

- **`xnm-review-orchestrator` is now `xnm-review-summary`.** It no longer chooses the skills of a review, which `xnm` does; it tests and joins what they found, finds the causes and compares designs.
- **The command `xnm-start-design` is gone.** Use `xnm`: it says the present stage and the way, at most four steps, and has it confirmed once.
- **Work that belongs whole to one field** goes at once to the entry skill of that field, where one is installed, and that one leads.
- **Not measured:** checked for form only; no comparison with an AI model was made for this version.

## 1.10.2 (2027-01-01)

A review begins with questions to click. Same skills, same names.

- **The first reply to "review this" is a form:** what you want to know and where the material is. No method, schedule or plan is written before, also when no file is there yet and a plan was asked for. In 1.10.1 these questions stood too deep to be reached.
- **`xnm` leads a review:** it asks and chooses the skills that look. `xnm-review-orchestrator` tests and joins what they found, finds causes and concludes. Before, both asked and chose.
- **"Just do it" takes away the questions, not the skills.** Before the first write into a design file the owner of the result is named and loaded; which skills ran stands beside the result.
- **A feature on a system that is there** is built only from its text styles and variables, so its unchanged parts are not measured again afterwards.
- **Well-known methods in fewer words** in a dozen skills, and the sources of numbers for colour, type and layout on pages of their own.
- **Not measured:** checked for form only; no comparison with an AI model was made for this version.

## 1.10.1 (2027-01-01)

Reviews ask first what the person wants to know, and every skill says its rules for answers in fewer words. Same skills, same names.

- **What is asked before a review:** in short rounds with choices and fields: aim, material, one page or all, depth, and where the result goes. Nothing is read or planned on a guess meanwhile. A review of one screen stays as short as it was.
- **No finding before its skill is loaded:** the skill that coordinates a review keeps a table of which skill looked at what, and says in one line which one runs.
- **Findings first:** then the screens that show them, then figures, then a plan.
- **Depth is asked once** for a whole job, and no longer again by each skill that joins.
- **Pictures** of a design are fetched only where looks decide, and not at all when the person wants none.
- **The place of a report:** HTML stays the usual form; a design file or another place the person picked holds.
- **Shorter descriptions** of twelve skills that say first what the skill does.
- **Not measured:** the new wording was checked for form only. No comparison with an AI model was made for this version.

## 1.10.0 (2027-01-01)

Forms are drawn, motion has today's values, and four skills say what a reply owes when somebody has to decide, build or repair. Same skills, same names.

- **Forms are drawn:** `xnm-form-design` now shows every screen people pass, filled in, before the table of fields, asks later what cannot be known yet, and says what could go live first. On new tasks it was preferred to the version before and to no skill ([result](evals/results/2027-01-01-forms-motion-and-four-more/README.md)).
- **Motion with today's values:** `xnm-motion-design-spec` has springs with stiffness and damping ratio for Android, iOS and the web, the current curves of Material 3 (the ones it gave before are now called legacy there), what a finger can hold, causes when something "lags or jumps", and one movement written out whole. New check MTN-10.
- **Places that disagreed:** a button that is at work keeps its look and takes no second press, also in `xnm-mobile-app-audit`; a button has a verb with its object where the verb alone leaves a doubt, no longer "at most two words"; the page on which a longer result is handed over adds nothing to it.
- **A study somebody pays for:** `xnm-ux-statistics` puts a plan on one page for the person who decides: the sum from answers needed to invitations and money in one line, the chance of each outcome, a rule tried before it is advised. On new tasks it was mostly preferred to no skill.
- **A specification without a design:** `xnm-spec-writer` has a way of its own for sorted needs with no screens yet: every waiting state gets an end, what is open gets one marked answer, decisions about money stand on top. Level with no skill on the first new tasks, and preferred to it in most readings once more tasks were added.
- **A page that is there and has to be repaired:** `xnm-accessibility-review` now uses the page before it judges, checks what came with it, and gives repairs in an order in which the work can stop, each with whole code and a check of half a minute. **Better than the version before, and still behind no skill:** over all its new tasks the answer without a skill was preferred more often. No screen reader was run.
- **Numbers and a decision on the table:** `xnm-behavior-analytics-review` now says what such a reply owes: the decision first, every figure reckoned again, the movement taken apart, the group that cannot be explained, what is done for every outcome. On new tasks it was mostly preferred to no skill and to the version before. In all skills the line about industry packs no longer makes the reply speak of packs.
- **Tried again:** five other skills that had been marked below "no skill" in December were preferred to it on new tasks as they were in 1.9.0. Four stay as they are; statistics got the plan above.
- **How far the comparisons of this version carry:** they were made with Claude only, on two to four invented tasks for a skill; AI wrote the tasks, ran them and judged them without knowing which answer was which. They say nothing about other assistants, and not that a skill beats working without one everywhere.

## 1.9.0 (2027-01-01)

Business analysis proposes instead of leaving blanks, screens are chosen and not only made, and research, services, accessibility and AI agents go deeper, in the skills that are there. Same skills, same names.

- **Closing a channel, and services run by several parties:** the page on redesigning a service in `xnm-journey-map-service-blueprint` now asks for what really ends and when (lease, contract, posts) instead of contacts times a difference in cost, and for a line for each party: gives, gets, stops because, new exchange. New staff count from the day they work alone. Used only where it applies ([result](evals/results/2027-01-01-service/README.md)).
- **Several agents at work together:** `xnm-ai-experience-review` has a page for it, opened only then: whether more than one is needed, who answers, what is handed on, what settles a contradiction by its kind, how a disagreement is shown, stopping all of them, an agent from outside. New check AIX-31. The pages for the start and for agents now also say how memory is designed, how a task of several steps is taken back, and that a reason is read from the record and not made up afterwards.
- **Credit is not effect:** `xnm-behavior-analytics-review` has a page for reports that credit orders to channels and campaigns: claims that add up to more than there was, touches that collect people already decided, who is not seen, and how to find what a channel really brings before money is moved. Opened only for that question.
- **Accessibility of complex parts:** the notes for developers of `xnm-accessibility-review` now help to choose the pattern by what the person does (combobox or select, menu or links, table or grid, tabs, dialog), say where the focus goes after thirteen events such as deleting, loading more or saving in place, and hold a short script for trying a build with a screen reader. The page is opened only when one of these is the question; `xnm-component-spec` points to it. The keys of each pattern stay with the W3C and are linked. The keys of the screen readers were taken from their documentation, not tried on devices.
- **UAT, fewer doubles and a clear order for the next build:** one value stands for a group the product treats alike, and when time is short the scenarios are tried again in a fixed order, the rest named as not tested. Nothing more to fill in.
- **Screens that are chosen, not only made:** a new screen begins with three quick first views that differ in arrangement; one is chosen by looking and the reason said. After the gate for faults, one clear step lifts what holds the screen back, and is taken back if nobody sees the gain (`visual-gate.md`). A new look is tried in two voices, and several concepts begin with more cards than are built, the weak ones struck out with a reason (`xnm-art-direction`). Quick jobs and small changes stay as short as they were.
- **The look of our reports no longer binds products:** type sizes, white ground, bars and corners in `html-page.md` hold for reports and boards; a prototype or an app follows its own direction. Six invented jobs before and after: after was slightly better in five, and in the sixth after a correction ([results](evals/results/2026-12-31-ideas-and-choice/README.md)).
- **Tokens, CSS export:** a dark part in a light page, a light part in a dark one, a brand inside a theme and the other way round now get the right colours, in any order and depth. `token_tool.py export --to css` writes this by itself; before, only marks on the whole page worked. **What looks different in the file:** the first mode has a mark too (`:root, [data-theme="light"]`), tokens that follow a mode stand in blocks of their own after the modes and no longer in `:root {`, and names that begin with `--_` are switches of the file. Names and values of tokens are the same, and marks on `<html>` work as before. `token_bridge.py` reads the new form back, and `:root, [data-theme="light"]` of other files as the first mode.
- **Research, read a second time by somebody new:** comparing two designs, the softer rule "above zero, and the best estimate at least 15" was offered as equal; it turns down a good design in about half of the studies, and this now stands beside it. "Take the lower one" for the evidence a decision needs now says the stricter one.
- **Calculations that were asked for and not given:** the interval when the same people tried both versions, how many people "did not get worse" needs, what weights and whole groups do to the precision (`xnm-ux-statistics`, `xnm-discovery-plan`).
- **Business analysis, from skill to skill:** what one skill writes down, the next one now has a place for.
  - `xnm-spec-writer` takes analysed requirements with their IDs and has a part for those without a screen (a rule, a message, a record, a quality, a legal duty).
  - Rules carry a status and dates, and say which date of a case counts. A changed rule leads `xnm-design-workflows` (WF-10) to cases already running and to old records. Every change has a `CHG-` ID; a test counts for it only after it was adapted.
  - Non-functional requirements say what they serve and how far they are settled; use cases name their rules; every branch has a criterion; assumptions and open questions have an owner and a date.
  - One set of words for status, priority, obligation and what is open. An existing list keeps its own. A legal duty is not ranked.
  - `trace_check.py` leaves out what is Deprecated or Won't this time when the file says so, names it, and finds screens and tests that still point to a dropped requirement. `flow_check.py` knows `not_possible` and names the final states. Files without the new fields give the same findings.
- **Examples put right:** an approved refund whose payment fails no longer ends as "Refused"; a passed deadline or any answer no longer counts as a yes in the BPMN example; the sequence has its "not eligible"; an availability target limits its maintenance.
- **Places that disagreed:** reaching the first value instead of finishing the tour, a tree test with people from a panel, the example that credited a feature from before and after alone, a question in the sample interview guide. Asking everybody about difficulties with seeing, hearing or moving can itself be health data: what to settle first.
- **Focus groups:** `xnm-user-interviews` has the method, no new skill: when a group is the right thing and when not, how many and who sits together, a guide in which people answer each other, leading it, online, what cannot be promised on privacy, reading the exchange and not only the sentences, and what may be said afterwards. New codes FGR-01 to FGR-06.
- **Where the formulas stop:** `xnm-ux-statistics` says for shares, the same people twice, planned numbers, "not worse", money, weights and whole groups how far a formula carries, which way it errs and what to take instead. Most of it reckoned anew for this page. The short cut for "did not get worse" gives too few people when getting worse moves the share away from 50%; the direct formula now stands beside it.
- **After a round of graded tasks:** a process between two organisations is drawn as two sides with named messages, and an answer that comes too late gets a way of its own, also without BPMN (`xnm-business-process-model`). Alarms where harm comes faster than the chain of calls ring several people at once (NTFD-13). The list for whoever repairs a build goes through each half of each agreed condition, with name and date (`xnm-design-build-parity`).
- **Business analysis proposes instead of leaving blanks:** a value or answer nobody has given is written down to work with, marked as proposed, with what it rests on and who confirms it (`xnm-nonfunctional-requirements`, `xnm-state-machine-model`, `xnm-business-rules-decision-model`, `xnm-requirements-analysis`). Nothing proposed is shown as decided, and a figure that could harm before it is confirmed stays open. A paper for a deciding meeting has its decisions first, each with cost, advice and what happens without one. The tables have fewer columns; status and dates stand there only where a project needs them. Graded blind on four new tasks, twice each: better than before in 15 of 16 comparisons, the same in one.
- **Planning a comparison:** how many people to invite when some of the data will be lost, and the same risk for the plan and the verdict (`xnm-ux-statistics`). **Trying a screen reader:** how to turn it off comes first (`xnm-accessibility-review`).

## 1.8.1 (2026-12-31)

Follows 1.7.0. The number 1.8.0 stood in the repository for some hours and was never released; whoever got it there receives everything with this version.

A review, a process and a service go deeper, the look is judged and chosen with reasons, and the library costs less to load.

- **How to call it** stands at the top of the README and on the page of the plugin: what to type in Claude, ChatGPT and Codex, with an example. In Claude the short name is enough to find it in the list.
- **The lectures:** [twelve short lectures](docs/skills/README.md) explain why the library is built as it is, and every one of its 114 skills: the thought behind it, the theory it stands on and how firm that is, why the steps have this order, with a figure for each. They are for people; the skills do not read them.
- **For the Gemini app and other assistants that take one skill:** each release has a third file, `xnm-product-design-gemini.zip`, the library as one skill within the limits of that app. The README also says how to install in GitHub Copilot, VS Code, Cursor and Gemini CLI. Not tried in the Gemini app itself.
- **New to do with it:** choose between several designs, design an AI agent from the start, draw a process as BPMN, have every way through it checked and pass it on as a `.bpmn` file, weigh a product strategy and whether the business carries it, design for demanding work with many interruptions, direct pictures, arrange a screen anew for each window, redesign a service and not only map it, read what product figures say.
- **Deeper in five fields:** design systems (who decides, exceptions, design and code that drift apart), research (how much evidence is enough, what a figure means, how long a finding holds), business analysis (requirements nobody has said yet, whether data can be trusted, whether a running system was worth it), strategy (pre-mortem, first customers, OKRs), and a browser check that measures type, colour and spacing and holds a page against your own system.
- **Rules by market:** the legal and privacy packs now say what holds where, with source and date; Vietnam is in both.
- **Seen anew:** pictures in the README, the method in pictures, and a full page inside the plugin.
- **Same skills, same names.** Files of earlier versions still work; where a check became stricter, its line below says so.

Everything in detail:

- **Design systems in depth:** the hard questions of a running system each have a page that is opened only for them, in the skills that exist; no new skill and no kit of parts.
  - Architecture: what each layer answers for and what may depend on what; building on somebody else's library; foundations that fit each other, and when the eye goes before the number (`xnm-design-system-foundations`).
  - Tokens: one role or two, what may point to what, themes inside themes, brand and dark mode on the same token, right value with the wrong meaning (`xnm-design-tokens`).
  - Components: properties or slots, several axes of states, what users of a part may rely on; reuse, compose, extend, replace, fork or new, and how to answer a proposal (`xnm-component-spec`).
  - Patterns: what becomes standard, how binding a rule is, several for one problem (`xnm-pattern-library`). Platforms: what stays the same, what belongs to the platform (`xnm-theming-multibrand`).
  - Running it: who decides, exceptions and floors, trade-offs, design and code that drift apart, large replacements, two supported majors, joining two systems, use against good use; the audit follows a fault to where it began and looks for accessibility that got worse (`xnm-design-system-governance`).
  - Corrected: three uses are a sign and no law; names in design and code agree for what both have, the rest is listed; the time an old version lives follows its slowest users and not "two releases"; contrast is a dimension of its own beside light and dark; the lint no longer reports large text, disabled controls or well spaced small targets as failures of WCAG. New codes DSF-08, TOK-11, CMP-11, PAT-09, THM-11, DSG-14 and DSG-15. Read and argued, checked by an independent reading, not yet tried on tasks.
- **Arranged by what you have to decide:** the kinds of advantage by where they lie, the position by four decisions, the questions to practised people by what the design needs. Nothing left out, sources as before.
- **Licences named:** `LICENSE` lists the two test samples that come from others, with their own licences.
- **Places that told different things now agree:** waiting for an answer in BPMN, a process drawn as it is, asking about prices, questions inside a measured task, length of lines on a phone, few customers who stay, going on as now; exceptions for contrast, the smallest text (12 px in the browser check too), how many tiers of tokens, two designs compared, evidence before a costly choice, a requirement that is dropped (`Deprecated` everywhere). A consent form has a field for what happens to quotations.
- **Type, colour and spacing are measured:** `xnm-browser-check` has 25 more checks, BRC-48 to BRC-72: line length, sizes too near to each other, headings out of rank, letter and line spacing, also for Vietnamese capitals, links told only by colour, pale hints in fields, colours nobody can tell apart, room around text and headings, violet gradients, glows, and things that jump under a pointer. Most only say where to look. Five are faults, because a standard, the project's own list or a movement can be measured.
- **Against your own system:** give your colours, sizes, typefaces, distances and corners under `design`, and the page is held against them. Every limit now stands in one list with its source and can be set by a project. Without a subject, or on an empty page, these checks no longer read as passed.
- **One composition, many shapes:** `xnm-visual-hierarchy-design` has a page for screens that must be good, not only whole, in every window: name the relation a composition lives on, find other means for the focal point when size and room are gone, weigh balance anew, change the arrangement where a relation breaks and not where something overflows, keep the order of distances, give the widths between phone and desktop a composition of their own, and criticise all widths in one row. It also covers another amount (none, one, a few, many, very many) and another situation, and when a screen has to stand still. `xnm-typography-system` says how sizes follow the window and still zoom; the look before a screen goes out includes one width in the middle.
- **Pictures of its own instead of generated diagrams** in the README, and a new page, [the method in pictures](docs/method.md): how a request is read, how skills hand on their results, look first and then ask, what a finding consists of, and who judges a design, each with the reason.
- **The example drawn anew:** the sign-up screen now belongs to a product, shows the error in words and does not end with the button ([case](docs/examples/case-sign-up/README.md)).
- **A page of its own for the plugin:** the README inside the plugin, which a directory shows as its page, now has a start in a minute, a table of jobs with their names, how it works and why, and the limits. Descriptions for Claude and ChatGPT are rewritten.
- **The command `xnm-review-screen` no longer decides the depth for you:** it was always quick, also for a payment page. Now your word counts, or you are asked. Two or more versions of a screen are compared instead of reviewed one by one. The description of `xnm-review-orchestrator` says this first, where it is still seen when a long list is cut short.
- **"Repair it" after a review** has its line in the table of `xnm`: in the Figma file, or as a page when there is only a picture. Findings and depth are kept.
- **The flow of a process is walked by a script:** when `xnm-business-process-model` draws, it now also goes every way through the process and says where a join waits for ever, a step runs twice, a loop has no way out, an end cuts other work off, or a step is never reached, with the choices that lead there. The drawings stay as they are. The BPMN page also tells tasks for people, systems and rules apart, and a shared process that others call.
- **BPMN in depth:** a page for models with several organisations, work done once for each item, interruptions, undoing and rare ways of joining: what a marker does at each symbol, which event may stand where, how a message finds its case and what happens when it is early, late or doubled, and when the rules give way. It keeps five questions apart (can it be gone through, is the notation right, is the file well formed, does another tool read it, is it how the work is), so that a clean walk is never called valid BPMN. Codes BPM-24 to BPM-29.
- **The walk goes on between organisations:** once each is sound by itself, the script follows the messages and finds two who wait for each other, a message that cannot come any more, and answers nobody reads. It also names what the BPMN standard forbids, apart from what is only style. In a file with BPMN symbols a plain `end` now ends only its own line, as the standard has it; activity diagrams give the same result as before.
- **A process as a `.bpmn` file** for other BPMN tools, with its picture. Steps can say what kind of work they are and that they are done for each item; the drawing shows the usual signs. Drawings of files without these fields are unchanged.
- **Charts that say what the figures say:** `xnm-data-visualization-design` now says that a shortened axis enlarges a change in lines too and that a break sign does not repair it. A page of nine rules, `choosing-and-judging.md`, is opened when figures are rates, samples, estimates or a forecast: how uncertainty is shown, whether a conclusion turns when the grouping or the period changes, which form carries which value. On eight simple tasks it made no clear difference ([result](evals/results/2026-12-31-charts/README.md)); it is there for the harder ones.
- **Lighter:** the sections that every skill carries and the descriptions say the same in fewer words, no rule taken out. The form of reports, prototypes, flows, use cases, processes and specifications is untouched. Answers in a trial were shorter with no points lost.
- **Redesign a service, not only map it:** `xnm-journey-map-service-blueprint` goes on from the map of today to the service as it shall be: contacts people want apart from those a failure caused, the cause followed back to cut-off times and bonuses, what staff gain and lose, a trial by hand first. New code MAP-07. It also reckons the busiest hour instead of the average, lets a case go along when somebody changes channel or team, and says who watches which figure once the service runs ([result](evals/results/2026-12-31-service/README.md)).
- **Accessibility notes for developers:** `xnm-accessibility-review` also writes what a team needs to build a screen: name, state, keys, focus and announcement for each part.
- **Alarms that several people receive:** `xnm-notification-design` settles who has it, who is next and when, and what happens when a message does not arrive or the source falls silent. New codes NTFD-11 and NTFD-12.
- **Card sorts with unlike groups:** `xnm-card-sorting` and `xnm-tree-testing` look at each group before the total and say how firm a grouping is. New code CS-06.
- **"Fix it, then" after a review:** the reviews that are often called directly say who takes over.
- **Correct, polished or distinctive:** `xnm-visual-design-review` now says in one word where a screen stands, what shows it, which level this screen needs, and the one step that leads on. It rests on the lines of the existing points, and `visual_score.py` prints it. A payment page is finished when it is polished; more finishing never makes a page distinctive, an idea does.
- **No level while a gate is missing:** `visual_score.py` now knows the nine gates of the review by key. One that is not in the file counts as not checked: no level, no "Stop" at the goal, no exit code 0, and it is named. Before, one passed gate was enough. A failed gate cannot be repaired by leaving it out of the next round. Gates of the project come in with `--gates` and its workbook. Older review files are still added up, but name their gates by key to get a level.
- **From a feeling to a form:** `xnm-art-direction` breaks a word such as calm or premium down to things one can see, with values and an edge it may not cross, and says how to ask people whether they feel it. Until then it is "intended". New code ART-16.
- **Pictures directed, not only picked:** `xnm-art-direction` has four more pages, each opened for its own question: what a picture says and promises, with metaphors played through the bad case, series, and people and cultures seen across the whole set; how to compose, light, order and crop a photograph and join it to the layout; how to choose a kind of drawing (3D only for a reason) and write a manner that several people can draw in; how to choose from many and what to correct first when a picture is right but weak. New code ART-17. No store of pictures, no new skill.
- **Why is this one beautiful?** The same skill takes a model apart: one thing at a time is made ordinary, and what falls apart was carrying it. The pages are opened only for these questions.
- **Colours that look right, not only pass:** `xnm-color-system` says what to do first when a palette looks muddy, dull, loud or pale. For mixing a palette there is a page, `colour-by-eye.md`: shares, lightness before hue, greys with one lean, what neighbours do to a colour, and why equal numbers do not look equal. New code CLR-13.
- **A change that feels natural:** `xnm-microinteraction-design` has a page on what stays the same from one state to the next, and on a change that is turned back, repeated, refused or given a new target while it runs. `xnm-motion-design-spec` points to it.
- **Dense screens that can be scanned:** `xnm-visual-hierarchy-design` has a page for records, long forms and workplaces.
- **Put together, not designed; right by the pixel, wrong for the eye:** the look before and after building (`visual-gate.md`) now asks for the arrangement by what people do with the content, for the three places the eye meets first enlarged, and for parts with different jobs in different form, and names the page that helps. These pages existed and were not reached on the usual way of building a screen. The page on finish covers the button without a ground.
- **When one thing fails, how far does it go?** `xnm-abnormal-case-finder` has a page for features that rest on several services or where money, rights, health or data are at stake: what the task needs and what is an extra, a fault followed forward and a harm followed back, two safeguards with one cause, steps of reduced service, where to stop when nothing is known, and what shows that a failure is really over. No scores multiplied, no invented probabilities.
- **What anybody could do wrong:** `xnm-cognitive-walkthrough-goms` now also predicts errors of people who know the way, operation by operation, for steps that are costly or cannot be taken back; who notices, until when it can be put right, and remedies in order of strength. With its limits: a prediction, with false alarms. The packs for finance and health point to it.
- **Demanding work:** `xnm-cognitive-walkthrough-goms` has a page for desks where much is watched at once, people are called away in the middle of a step, or decide under pressure: what they must know for each decision, what disturbs what, when an interruption may come and how one gets back, too many alarms and too little to do, when practised people need another design. Each rule with its price and its exception. It keeps apart what is predicted, reported and measured, and says what may not be decided without people. Dashboards, notifications, flows and work applications point to it.
- **Load, overview and interruptions measured:** `xnm-usability-test-plan` says which measure answers which question. NASA-TLX has no agreed limit and is never filled in for users.
- **How much evidence is enough:** `xnm-discovery-plan` has three more pages, each opened for its own question. The least evidence by what being wrong would do, when to stop, and what to say when time or people are missing. Which research comes first when several teams ask, and who may do which study. How two studies build on each other.
- **What a figure means:** `xnm-ux-statistics` goes on after the calculation: is the difference large enough to matter, does "not significant" show that nothing changed, what missing answers do to the result, what none out of twelve proves.
- **Two designs with real people:** `xnm-usability-test-plan` says whether the same people try both, how the order is drawn, what practice does, and how many people the gap that decides needs.
- **How long a finding holds:** `xnm-research-repository` judges an old finding by what has changed since, not by its age. Somebody who withdraws is taken out of the history too; before, the rule against overwriting stood in the way.
- **A/B tests:** the unit of the split has its own code, ABT-10. Guardrails have a border and a sample size of their own, and stopping for harm is always allowed.
- **Research corrected:** a ranking of job stories stood in the wrong order; "levelled off" for people who stay was read from chance alone; 50 people in a tree test and 30 in a first-click test were given as enough to compare two versions, where they show only large gaps. Also new: what is settled before a talk on a heavy topic, talks in another language or culture, and a check of codes given by AI before they are counted.
- **How practised people decide:** `xnm-user-interviews` has questions that take one difficult case apart, and a table from the answers to the design.
- **UAT that says whether a build is ready, not only how much was tested:** two to four scenarios are marked as those that must not fail; one that failed means not ready, one not tried means not enough evidence, whatever the share. Requirements, roles and states taken from the specification are compared with what was tried, and gaps are named. "Not applicable" needs a reason, and "passed" against something nobody specified counts as not tested. Older data files still work; some get a stricter recommendation.
- **A possible danger nobody has decided on** now gives "Safety decision open" on the page and in the workbook. Before, it could read "Conditionally ready", in the workbook even "Ready for acceptance", disappear with the next build, or be closed by a retest. It ends only with a named decision.
- **Which of these designs:** `xnm-review-orchestrator` now has a way to choose between several designs of one thing. What breaks a must is out, however good the rest is; the others are walked through real situations, judged against what is there today with what each judgement rests on, and the answer says what is given up, who pays, and what would turn the choice. Words come first and no totals are shown. Opened only for this job; no new skill.
- **A script that turns the choice round:** `compare_options.py` tries other importances and the doubtful cells and says whether the choice is firm, depends on something, or is close. It shows no points.
- **Ranking and records fit to it:** `xnm-prioritization` counts nothing twice and calls close items level; `xnm-design-decision-record` keeps the must on which an option fell.
- **Processes in Figma and as a web page:** `xnm-business-process-model` draws the same process as a picture, as one HTML file with the steps as a table, or as layers in a Figma design file: components, variables, texts that can be changed. No new skill.
- **Process diagrams that look finished:** the script now looks for places where lines bend and cross little, joins lines that go to the same step, sets each outcome on its line, numbers the steps, and leaves no empty rows. Lighter colours, the same for all diagrams of the library (process, states, use cases, Mermaid).
- **What a process forgets:** a new page for the cases nobody decides: no answer comes, somebody cancels or changes it midway, several things or people at once. What to ask, how to draw it, and what stays an open question. Three new codes, BPM-11 to BPM-13.
- **AI features designed from the start:** `xnm-ai-experience-review` now designs as well as reviews; its name stays. Three pages are opened only when the job needs them: the start (is AI the means, what happens when it is wrong, which form, behaviour by examples), agents (how much by itself for each kind of action, one task from start to end, work in the background, what starts by itself), and people in the loop (where they stand, a yes that is a real check, handing over to a person, whether oversight works). Sources and their limits stand on each page.
- **New checks AIX-26 to AIX-30,** for the same subjects. AIX-17 now also accepts an act inside a rule with a limit that the person has set, as `xnm-interaction-flow-design` already did; until now every such act needed a yes each time.
- **From measuring to improving a product:** `xnm-behavior-analytics-review` now also answers whether people reach the value, stay, come back or leave (activation, retention by cohort, engagement, life cycle, kinds of churn), why a figure moved (counting, reckoning, who or who came, what happened, and how sure), and what an improvement could bring (a range with reasons, from which lift on it pays, what to do when the reason is only a guess). Each of the three pages is opened only for its question. Five new codes, BHV-10 to BHV-14.
- **Figures counted by a script:** `product_numbers.py` counts rhythm, cohorts, early acts beside staying, depth of use, gained and lost people, funnels, and divides a change by groups or factors. People whose time is not over are never counted as lost.
- **North star and metric tree:** `xnm-ux-metrics-heart` says when one is needed, how to test a candidate on a good and a bad month of the past, and keeps lines that reckon apart from lines that are only believed.
- **Did it work without an A/B test:** `xnm-ab-test-plan` has a page for changes that went out to everybody: the best comparison left, six ways to break it, and what may be said. New code ABT-09.
- **Business case and feasibility:** `xnm-requirements-analysis` has a page for "is it worth it, and can it be done": options that include leaving things as they are and a way without software, feasibility side by side without an average, benefits as a chain with an owner, freed time not called money by itself, and the point where the answer turns over. Figures come from the user; none is made up.
- **Requirements nobody has said yet:** `xnm-requirements-analysis` has a page on drawing them out: which way fits what is unknown, four reasons why something stays unsaid, what kind a disagreement is and who settles it, when it is enough. Codes REQA-25 to 28.
- **How much analysis is enough:** a page picks the model by the open question, says how deep and when to stop, shows what is inside and outside a system on one picture, fits the work to small steps or a fixed agreement, keeps agreed requirements in order, and looks across departments. Codes REQA-29 to 33.
- **It runs, but was it worth it?** A page parts delivered, in use and worth it, finds where the cause lies, and weighs keep, improve, replace and end. Codes REQA-34 to 38.
- **Can we trust these data?** `xnm-domain-model` has a page on data judged for a use, their way, their owners and moving them. Codes DOM-16 to 19.
- **What waiting costs, and where to cut:** `xnm-prioritization` has a page on cost of delay with the conditions under which it holds, and on cutting a first release. Codes PRI-07 to 10.
- **Corrections in business analysis:** a condition with "and" is no longer split into two requirements; a legal duty counts as a reason; agreed and withdrawn are statuses of their own; today's state stays as the yardstick of a business case; an idea that fails a side is not saved by its sum; money, data and safety stand in the highest class of an impact; personal data are erased although others refer to them. `trace_check.py` also follows requirements to their goals, when the file lists them, and knows qualities; files without them give the same result.
- **Product strategy and whether the business carries it:** `xnm-ux-strategy` has four new pages, each opened only for its question. Is the field worth it, is a difference an advantage that rivals cannot or will not copy, and what is given up for it. Choosing between directions: what would have to be true, evidence apart from assumptions, the condition that brings it down tested first, when to stop, how rivals answer. What one customer brings and costs, with those who leave, and what to charge by which unit in which packages. Product-market fit: for whom, on which acts, and what follows. Positioning now starts from what people would use otherwise, and a business model can be chosen, not only read. New codes STR-12 to STR-16. No market or money figure is made up; what is missing stays a letter.
- **Pre-mortem:** `xnm-discovery-plan` supposes that a feature, release or plan has failed and works back to causes, early signs and what changes in the plan now.
- **Customer requests:** `xnm-requirements-analysis` sorts a heap of them by the difficulty behind, counts firms apart from requests, says who is missing in the heap, and what those who asked are told.
- **Does the build do what was decided:** `xnm-design-build-parity` tries rules, limits, rights, approval and deletion the forbidden way too, and tells what holds from what only the screen obeys. No security test.
- **First customers:** `xnm-ux-strategy` chooses the first group and the way to it, with the first ones won by hand, and looks for what brings the next one.
- **User stories and OKRs:** `xnm-use-case-writer` cuts use cases into stories and counts back what is missing; `xnm-ux-metrics-heart` writes chosen goals as objectives and key results.
- **What a business change touches:** a second page follows a changed rule, role or process to people, running cases, old records, contracts and reports, names who loses something, and ends in accept, smaller, later or refuse.
- **Do the models agree:** a third page lays process, use cases, rules, data, states and requirements against each other, tells three cases through all of them, and leaves the choice to the owner.
- **Gaps in a process:** `xnm-business-process-model` has a page for comparing today with the goal: steps paired by their result, controls that must survive, the cause before the remedy, the step that limits the rest, and what each gap costs with its source.
- **Processes driven by events, and BPMN 2.0:** another page starts from what happens, not from the steps: whenever this, then that, for which case, and what if it never comes, comes late, twice or in the wrong order. It says what each BPMN symbol means and where it is often misused. The drawing script knows events, events on the edge of a step, gateways, and other organisations with their messages, as a picture, a page or layers in Figma.
- **Decisions that hang together (DMN):** `xnm-business-rules-decision-model` covers what a decision needs, the hit policies, unknown values, versions and departures. The new script `decision_table.py` finds cases with no row, rows that contradict each other and rows never reached.
- **ERD:** `xnm-domain-model` goes on to a logical data model when asked: keys, how many now and over time, what is kept as it was agreed, end of life, and a trial with records.
- **Surfaces, and what to take away:** `xnm-visual-hierarchy-design` has a page for screens that look flat, dirty, heavy or noisy: what truly lies above what, one means for it (step of ground, line, shadow, see-through, full colour) chosen by content and by the character of the product, how to draw it in light and dark, when a texture has a reason. It says in which order to take things away and, just as much, where to stop.
- **Icons that look even:** `xnm-iconography-design` now says how to balance shapes for the eye, how the stroke follows size and the text beside it, where a set gets its own voice, and what to do when one is missing.
- **How states look:** `xnm-states-and-feedback-design` now also covers the look of loading, empty, error, success, disabled, busy and selected: one product in every state, and loudness by what it means for the person. Disabled stays readable.
- **Apps that belong to their platform and are still themselves:** `xnm-native-prototype` parts handling, which is the platform's, from content, which is the product's, and says where character goes on iPhone and on Android. State of December 2026, with sources.
- **Screens of one family:** `xnm-art-direction` says what goes through all screens and what may change with the job of a screen. These pages are opened only when the job is about them; a wrong number for centring icons by eye is corrected.
- **An identity of its own:** `xnm-art-direction` now says how to find one, on a page opened only for a new look or several concepts: first the ruts of the trade, then finds on four sides (people and their culture, how the product works, material, place), the relation taken and not the costume, a story told by what is seen, and tests such as the logo of a competitor on the page. Three concepts start from three different sides. Screens for daily work keep known controls.
- **Rhythm, accent, family:** `xnm-visual-hierarchy-design` says how loud and quiet follow each other on a long page or through a run of screens, and where one accent may break the rule; `xnm-art-direction` says how a product stays known through unlike screens with the logo taken away.
- **What the browser draws:** the last look of `xnm-visual-hierarchy-design` now also covers the parts of a page nobody designs: light or dark controls, ticks and sliders, filled-in fields, selected text, writing mark, scrollbar, underline, focus ring. It says when to leave them to the system and what to check when they are changed. The quick prototype and the colour system point to it.
- **Components by the space they get:** `xnm-responsive-adaptive-design` now keeps two questions apart: the window decides regions and navigation, the place a component stands in decides its shape. A new page says which components need this and which only stretch and wrap, how to find the threshold, what to hand over and what to check, with an example of a card in a column of 300 px. One new code, RSP-10. `xnm-component-spec` points to it.
- **Legal and privacy packs, by market:** each pack now has one page of law by market (`law-and-standards.md`: state on 31 December 2026, what a rule means for the screen, source and how reliable it is, dates ahead) and one for designing (`design-by-market.md`: what to settle first, one strict base with few variants, the moments with the states that are often missing, what goes to counsel). Vietnam is in both packs for the first time: personal data, AI, online advertising, accounts of minors. The list of laws that stood in four files of each pack is gone from there.
- **New checks in these packs:** AI notice at the point of contact and in long sessions, signs of self-harm, labels that stay when content is shared, prices set from personal data, ads that can be closed, removal of intimate images, calm defaults for minors; silence is not consent, choices that survive an update, age signals from the store, identity documents, notice and human review for decisions by a system. The legal pack has a file of its own for `xnm-ai-experience-review`.
- **Words of a whole flow:** `xnm-writing-review` now also reads the texts of one task in the order people meet them: does the next screen answer the button, do screen, message and email say the same about a case, are cost, wait and a point of no return told before the commitment, does an error say what happened to money and entries. One new code, CP-11, for texts that do not fit each other. Runs only when the order is known.
- **Imagery and motion, one method:** `xnm-art-direction` now says how to choose, shape, join and criticise pictures and movement for a product and its brand; "none" is a full answer. The skills for Figma, pages and prototypes, hierarchy, systems, motion, specifications and visual review, and the workflow for visual quality, point to it instead of holding rules of their own. It is opened only when a job has pictures or larger movement.
- **Image tools in a fixed order:** what the project has, then an image tool that is connected (the built-in one in ChatGPT; in Claude a connector such as Figma), then licensed stock, then a finished prompt with an open stand-in. The assistant no longer imitates photographs in code, and asks before a call that costs.
- **One way to make a screen:** the entry skill, Figma, HTML and native prototypes, the quick prototype and the workflows WF-03, WF-11 and WF-13 said different things about direction before building and critique after. Now one short page decides how much a job needs, from nothing for a small repair to a critique by somebody else, asks for three lines before building and six answers on pictures after, and holds for Figma and HTML alike. The quick prototype no longer ends when it works. How strong a design speaks follows what the screen is for; brief, brand and system go before taste.
- **Limits of generated pictures:** they never stand for a real product, person, place or result.
- **Dashboards, one method:** `xnm-data-visualization-design` now starts from what people do after looking (steering, analysis, operation, monitoring, telling others), gives each figure a role, and derives the arrangement from what is read together instead of a fixed layout. It checks that comparisons are fair (unfinished periods, targets, baselines, benchmarks), that totals agree, how far each filter reaches, and what is shown when a source stops. The page is opened only for dashboards.
- **Letters set by eye:** `xnm-typography-system` now also helps to choose and pair typefaces, and to set letter spacing, kerning, line height, edges and line breaks on the rendered words, with a table from what looks off to its cause. Each of the four pages is opened only when the job needs it. No list of fonts.
- **Fewer fixed numbers in type:** rules are parted into what must hold and what is only a start; the example scale is two different products instead of one to copy.
- **Vietnamese titles corrected:** a line height of 1.15 was given as enough; stacked capitals such as U+1EA8 need up to about 1.35 of the size, or the upper mark is cut and the letter reads as another one.
- **One place for it:** the look before a screen goes out, the visual review, the finish and the art direction point to these pages.
- **The workbook for states and edge cases** (`Design-State-Coverage.xlsx`) named cell styles that are not in the file, so a program could refuse to open it. Corrected, and a test looks for it. The content is unchanged; make a new copy if yours does not open.
- **Nothing to check is no pass:** `evidence_check.py` stops when an answer holds no quotation and no person, and `component_tool.py` when a list holds no component. Before, both ended like a check that found nothing.
- **Scripts say what is wrong:** the checks that ended in a Python error for a file that is missing or cannot be read now say so in one line and end with code 2; `--help` prints how to use them.

## 1.7.0 (2026-12-31)

You pick how deep a job goes, with one click, and see what each level gives and leaves out. Results of research and reviews are pages people like to read.

- **Depth to click:** a job of a screen, a file or more that says nothing about depth gets one question with three choices, quick, standard and deep. Each says what you get and what is left out, and one is advised. Any wording counts as an answer ("just have a look", `--deep`), also a misspelt one. One element or a question starts at once. You are asked once in a conversation; "you choose" leaves it to the assistant. Where the app has no choices to click, a letter is enough.
- **Risk is looked at in any case:** money, access, health and personal data are checked closely also at quick.
- **Results as pages:** research and reviews end as an HTML report with key figures, charts, before and after side by side, for every screen size, light and dark.
- **Prototypes for studies:** plan, session, results and demo in one shell; whatever people look at is composed with a visual skill first.
- **Surveys:** a corrected scale keeps the quality, thing and period it asks about.
- **No pass by a spelling or by silence:** `scripts/together.py` took a part for passed when `checked_by` said anything but exactly `AI`, or nothing at all. Now `ai`, `Claude`, `GPT4` or "a script" count as a check without a person, and an empty, missing or "unknown" checker gives "not passed". A part passes only with a person or role, whose name stands in the report. `checked_by` can be a list when both looked.
- **Required and optional checks:** an entry under `not_checked` can say `required`, `part` and `who`. A required one holds up its part or the whole and keeps the job from being done; an optional one is shown and holds nothing up. Files from before are still read: what is not marked counts as required, so a report that said "ready for a decision" can now say "open". A copy of the script from before this version refuses the new form instead of reading it wrongly.
- **Robotics pack:** a file of its own for checking translations (`xnm-translation-check` of globalization-skills): the words for pause, cancel, protective stop and emergency stop stay apart in every language, "sent" does not become "done", left and right keep their point of view, and spoken commands are tried aloud. Until now the general brief stood in.
- **Name of the plugin:** Claude and ChatGPT show it as XNM Product Design. The plugin, its skills and commands keep their names.
- **Version in Claude:** the plugin now carries the number of its release, so Claude Code shows which one you have. There, an installed copy changes with the next release and no longer with every change in between. The README says how to get new releases by themselves.

## 1.6.0 (2026-12-30)

The library reads less for the same work, and chooses the depth by complexity, scope and risk.

- **Depth that fits:** without a word about it, a request now gets a quick, a normal or a deep way by its size and its risk. Health, safety, rights, privacy, money, many linked screens, a release or a handover go deep, if need be only the part that carries the risk. "The normal extent", "only the main problems" and "as thorough as you can" decide as before. Until now everything unsaid went deep.
- **The shortest way first:** a question gets an answer without a skill, a request that one skill clearly fits goes straight to it, and `xnm` opens its other pages only for the rarer cases. A thin request still gets research and a proposal before any question.
- **Less to read, the same rules:** `xnm`, `xnm-review-orchestrator`, `xnm-design-workflows` and `xnm-design-benchmark-research` are shorter; what only some jobs need stands in a reference that is opened then. The texts that every skill carries and the descriptions are shorter. Expert rules, limits, exceptions and rules for safety, privacy, money and law are unchanged.
- **Measured:** the instructions of an ordinary design review are down by about 40 to 50 %, of a single check by a quarter to a half, of a deep review before a release by 6 %. These are counts of the texts that are read; whether answers changed was not measured with a model for this release.
- **Names** of skills, commands, flags and codes stay.

## 1.5.0 (2026-12-30)

A thin request now gets desk research and a proposal first, and only then the few questions that are left. The four older industry packs reach the depth of the newer ones.

- **Research, propose, then ask:** `xnm` no longer asks how a feature should work before it has looked. It shows a short plan, looks up how others solve it, gives the findings with sources and a proposal with reasons, and asks what only you know. At the start it asks at most what aims the research.
- **No choices to fill a list:** what no professional would take is not offered; what research answers is proposed, not asked. What a feature stands on still has to be confirmed by you.
- **Law by market, with sources:** one page in each pack says what a rule means for the design, since when it applies, and whether an official text or only a law firm or the press was read. Vietnam is new in all four, Singapore in fintech. What was only named or not checked is listed as such. The list of laws that stood four times in each pack is gone.
- **Hard cases:** eleven or twelve for each field, such as an unknown outcome after "Send", a serious result on a Friday night, a part of a discounted order sent back, or the last administrator who has left, and the pairs that are often forgotten.
- **Research behind the checks:** what was found, with how many people, and how far it reaches.
- **New checks:** among them ways out of a suspected scam, a frozen account, dose calculators with missing input, alerts silenced by the phone, a carer's own access, refund of a part of an order, reminders before a trial turns into payment, sign-in requests approved by reflex, and what an AI agent may do for a person.
- **Codes** of the four packs keep their meaning.

## 1.4.1 (2026-12-30)

What an idea stands on (a device, data, a right) is never left out of the questions. It is looked up first, and the finds are the choices to confirm.

## 1.4.0 (2026-12-30)

Work at full depth by default, questions to click in short rounds, and five new packs for fields of industry.

Five new packs for fields of industry. Each is used on top of a general skill when the request belongs to its field, or with its flag.

- **Travel and hospitality:** `xnm-travel-pack` (`--travel`) for stays, tours, tickets and packages: the full price from the first list on, cancellation with its last moment, changes for one person of a group, arrival without a connection.
- **Mobility and delivery:** `xnm-mobility-pack` (`--mobility`) for ride booking, driver and courier apps, parcel and food delivery, and dispatch.
- **Property:** `xnm-property-pack` (`--property`) for finding, buying and renting a home and for living in a managed building.
- **Smart home:** `xnm-smart-home-pack` (`--smart-home`) for connected devices, automations and shared access in a home.
- **Robotics:** `xnm-robotics-pack` (`--robotics`) for what robots change in apps, consoles, remote control and signals to people nearby: stop and control, delay and lost connection, several robots for one person, people beside the machine. Nine kinds, each with its own file: home, companion, warehouse, public places, industrial, medical and care, drones, outdoors, humanoid. It is a design aid, not a safety assessment.
- **Where two fields touch:** the [page on packs](docs/industry-packs.md) says which pack leads, for example when a robot brings a parcel or a resident app opens the door.
- **Questions to click, a few at a time:** what is open is asked in short rounds of one to four, the most decisive first, and the next round builds on the answers. Where the app can show choices (such as Claude Code), you click them; elsewhere a letter is enough. "You choose for me" is always there. What can be concluded is said in a line instead of asked, and what a later step needs is asked there.
- **Deep by default:** without a word about it, every skill now works at full depth inside what was asked for. "Only the three biggest problems" gives the short version, "the normal extent" the one from before. Reviews look several times, try to refute each finding and go to the causes; workflows cover every relevant state; the browser check runs its full set. It takes longer; the answer still begins with the conclusion.

## 1.3.0 (2026-12-30)

`xnm` leads like an expert: it asks until the brief is clear, advises the way, and goes step by step. All skills keep their names.

- **An intention is enough:** the entry skill acts as the expert. Its questions are in plain words and are answered with a letter, "not sure, you advise" is always one of the answers, and it recommends which result fits. Larger work gets a way in phases, and ends with one table: what passed, what needs a person, what holds it up.
- **One job through several libraries, traceable:** requirements keep their ID, words and version from hand to hand, texts take the situation in which they are read along, every test names its requirement, nobody overwrites the conclusion of another owner, and an assistant approves nothing. `scripts/together.py` finds what broke on the way, lists what a changed requirement reaches (`impact`), and prints one report with the state of every part (`--report`). A part nobody could do is said, and the rest goes on.
- **Questions first, then the design:** something new is no longer designed from the name of a feature. `xnm` and every skill that makes something ask in one message for what is open (who uses it, in what situation and kind of product, what it should change, which part, where it runs, what the result is), with choices to pick from, and wait for the answer. There is no limit to the number of questions. Being led is now the normal way for everything new or larger: they advise the way step by step, have it confirmed, and stop again where the next step rests on a choice. "Just draw it" skips the questions; small and clear jobs and reviews start at once, as before.
- **A new feature has its ground before its screens:** a look at how others solve it and the journey of the person, as a hypothesis where there is no research, come before flow and screens.
- **Figma:** the typeface is tried with the language of the screens before anything is built.
- **Form design:** a condition that decides whether somebody can finish or be accepted is now asked and checked at the start, before the long part and before a payment. Until now the skill always put the easy questions first.
- **README:** how the assistant works, in one picture, and a case from the first design to the improved one, with the decisions and what people still have to confirm.
- **A common name:** the libraries now carry the name XNM Design Intelligence. Repositories, plugins and commands keep their names.

## 1.2.1 (2026-12-30)

Corrections of the accessibility review and of the rules by Shneiderman, and four pages that their skills did not name.

- **Accessibility review:** three more criteria of WCAG 2.2, 39 checks in all: instructions that rest on shape, place or sound alone (1.3.3), shortcuts of one key (2.1.4) and taking back a press (2.5.2). Audio description (1.2.5) is now named with captions.
- **Heuristic evaluation:** the second rule by Shneiderman is the present one, usable by everybody, with shortcuts as a part of it.
- **Pages that were easy to miss:** the skills for the foundations of a design system, search and onboarding now say when to read their pages on architecture, the configuration file, how a search behaves and features nobody uses.

## 1.2.0 (2026-12-30)

From a feature idea to a prototype in the hand, deeper critique with causes, readable documents in Figma, and answers written for the person who reads them. All skills of 1.1.0 keep their names.

**New: skills and commands**

- **Native prototype:** `xnm-native-prototype` writes a small Android or iPhone app with simulated data, for tests that need the platform's own controls, gestures or screen reader.
- **Presentation website:** `xnm-presentation-website` shows a UX strategy with its use cases, prototypes that move with the steps, two languages and the team's own brand.
- **New commands by task:** `xnm-new-feature` leads one feature from the idea to a prototype people can try. `xnm-draw-flow`, `xnm-compare-competitors` and `xnm-write-spec` each start one task.
- **Two more workflows:** final screens, and what to learn after a release. Each workflow names the results it hands on.

**Easier to start**

- **A short menu in Claude Code:** only `xnm` and the commands are listed. Claude loads the other skills when a request needs them.
- **[Quick guide](docs/quick-guide.md)** on one page, and a clearer README: install, first request, a table from what you have to what you get, and what to do when something goes wrong.
- **Requests are read more closely:** the result you want goes before the method you name, a question comes at most once, and a missing tool or decision no longer stops the rest.
- **Results for their reader:** the conclusion first, then the evidence, what has to be decided and by whom, and one next step you can send back. The table of readers: [conventions](docs/conventions.md).
- **Less to read for the same work:** the assistant opens the page of one area instead of three long tables. No method, check or source was taken out.
- **Working with other skill libraries:** the entry skill hands over a part once, takes the result back and gives one answer. Contradictions stay visible, approvals come only from people. The library still works alone.

**Deeper**

- **Critique and design review:** from symptoms to causes, does the solution serve its goal, what would be simpler, and an attempt to refute each serious finding before it goes out.
- **Art direction:** which way a product goes, reasoned from its facts before anything is drawn.
- **Design system:** doubles, missing variants and wrong token roles found from real use in Figma, and what each proposed change touches.
- **Figma:** flows with one page for each use case and every screen shown whole; documents stand on readable pages.
- **Admin applications:** a review of records, roles, tables, approvals and daily work.
- **Research:** people who are usually left out, and whether a score can be trusted and compared.
- **Benchmark:** videos, social networks, store reviews and forums as sources, public pages first.

**What to do:** update the plugin and start a new chat; the README says how. In Claude Code, typing a slash and the name of a skill starts only `xnm` and the commands: name any other skill in your sentence instead.

## 1.1.0 (2026-12-30)

Research from the plan to the decision, more checks of a page in a browser, and corrections for Figma. The 107 skills keep their names.

**New: research**

- **Files for a study:** `/xnm-product-design:xnm-prepare-study` makes the plan, guide, messages, consent draft and notes in Word and Excel, with shared IDs.
- **While a study runs:** what is covered after each session, and a rehearsal with an invented participant, marked as such.
- **Transcripts:** a clean copy with codes in place of names, made on your own computer. Read it yourself before you pass it on: a name that nobody listed can remain.
- **Calculations by script:** intervals, comparisons, sample sizes, the agreement of two readers, and MaxDiff surveys.
- **More methods:** watching people at work, switch interviews, the opportunity score, first-click tests, tests that mix watching and measuring.
- **Does it hold?** The research review looks at each kind of validity and at eight biases.
- **From research to design:** which choices rest on evidence and which are assumptions, a prediction before a release and the comparison afterwards, and a tree of opportunities.

**New: checks and Figma**

- **Browser check:** contrast under a pointer, heading levels left out, and very small text are measured. Four patterns that make pages look alike are named as places to look at, never as faults.
- **Figma:** scripts read variables with all their modes and take the inventory of a baseline.

**Corrected**

- **Figma:** a large page is read in parts. Texts with several styles, cut texts, moved screens and parts changed by hand are judged rightly.
- **Research skills:** support is counted in participants everywhere, and how sure something is has one set of levels.

**What to do:** update the plugin and start a new chat; the README says how. Research files made with 1.0.1 are read as before. A browser check can report more on the same page than it did. If you read the JSON of `evidence_check.py` with a program of your own, `people` is now `participants`, and `without a person` is `without a participant`.

## 1.0.1 (2026-12-29)

**Checking a build, recommendation for acceptance:** two corrections in the workbook and in `qa_book.py`.

- **Every open S0 now blocks.** Before, one that was entered as a place of a milder or closed defect, or whose Root named itself, went round in a circle or was missing from the list, could be left out, and the result could read "Ready for acceptance". Such a Root is now reported by name.
- **The workbook and the script say the same.** The first sheet did not look at a missing design or build, a retest without evidence, a failed gate and other entries to put right. Now it does, and shows them.

**What to do:** a workbook made before this version keeps its old formulas. Move the rows into a new one, or take the recommendation from `qa_book.py summary`. The result can be stricter than before: a place counts by itself when it is worse than its cause or when the cause is closed, and Root has to name the cause itself.

## 1.0.0 (2026-12-29)

First release under this address: one plugin, `xnm-product-design`, for the whole of product design, from research and requirements through strategy, interface and visual design, design systems, Figma files and prototypes to product texts, review, specification, handover and the check of a build.

- **One start:** `xnm` takes a request in plain words, in any language, and chooses the skill. Alone it shows a short menu.
- **Your own files:** voice, research, design system, technical facts and open defects can stay in Excel, CSV or JSON of your project. Nothing is written without your yes.
- **Packs** for fintech, e-commerce, health, SaaS, law and privacy, used on top of a general skill.
- **Translation** is a library of its own, optional: [Texts in several languages](docs/localization.md).

Numbering started again at 1.0.0 with this repository, on 29 December 2026. Higher numbers in stored reports, up to 1.3.1, belong to a private repository before it.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
