# Changing a system that is running

Read for versions, compatibility, two majors at once, large replacements, teams that do not move, two systems becoming one, debt from moving, retiring. One single change, its reach and the way over: `change-and-migration.md`; read that first.

## 1. What a version promises
| Has its own number | Promise |
|---|---|
| tokens, icons | names stay; same purpose for the same name |
| parts in code | the public list of `component-contract.md` (`xnm-component-spec`) |
| design library | names, properties, what stays of changes by hand; **states which code version it shows**; an update can be put off, but new inserts come from the published version (below) |
| patterns, documentation | date and status |

**One number for all parts, or one each?** One for all: tested together, easy to say, one break concerns everybody. One each only with many unlike products that move at their own speed: then name sets that were tried together, and expect two versions of one part in one page. Tokens and icons can go alone.

**Is it breaking?** Ask what a careful user of the public contract would have to do, or would see fail.

| Change | Breaks when |
|---|---|
| background of a part | text or picture of others lies on it, or it lies on theirs |
| text colour | it stands on a background the system does not own |
| type, weight, letter spacing | labels wrap or are cut in tight places |
| outer size, distance, display | neighbours move. Inside a closed part: no |
| default, keys, focus, event | nearly always |
| role, accessible name | tests and reading aloud rely on it; still do it when it was wrong |
| meaning of a sign | always, for people |

**A repair that breaks.** A fault in accessibility, security or meaning is not kept for the sake of compatibility. Repair it, in the smallest visible form, say it loudly, also for the version still supported; where a team has worked round the fault, tell them what to take out. A number does not replace that message.

**Which number for it?** The old behaviour contradicted the written contract: a patch, with the message on top. The contract itself changes: a major; where the harm cannot wait, the supported version gets it too, listed as an exception to the promise.

**Two majors in the design tool.** A designer may put off an update of a library, but what is newly inserted comes from the version that is published now. Teams on the old major then draw parts they cannot build. So, while two majors are supported: two published libraries, each with its major in the name. Copy the old one **before** the new one goes out; it gets repairs only. Each product file switches on the library its code uses. Already published over it: bring the old state back from the version history as a library of its own, and expect to swap files by hand; try it on one file first, since what survives a swap depends on equal names. It goes with the last supported day of the code.

## 2. How to replace something large
| Way | Right when | Danger |
|---|---|---|
| **Same name, inside renewed** | contract can stay | hidden dependence on the inside: compare pictures of all known uses |
| **New beside old** | contract changes; many teams | both for ever: needs end and count |
| **Feature flag, off at first; on with the next major** | teams want to try early, in parts | combinations of flags: few, each with an end |
| **Layer that speaks the old language to the new part** | uses are many and alike | the layer becomes a product: it takes nothing new |
| **Area by area** | users see one area as a whole | people meet both: choose areas by their way, not by the plan |
| **All at once** | few uses, one team, or a mixture would mislead or shut out | no way back: rehearse, choose the hour |

**Do not redesign and move at once.** First to the new part with the old look, then the look. Otherwise nobody can tell a fault from an intention. Exception: the old look is itself the harm.

**No interruption for the products:** old works until the last supported day · the first use of the new one costs a team less than an hour to try · nobody moves during their own peak or launch · way back tried, not only planned · faults of the new go before wishes for it.

## 3. How long does the old one live?
Not by habit ("two releases") but by the slowest user who counts: how often do they release, can installed versions be reached at all, who pays for an outside partner. Short when the old one harms, long when it only costs. **Each supported version costs every repair again:** say how many there are at most (often the present and the one before), what the old one still gets (security and accessibility, no additions), and the day.

Apps on devices, mails, printed or embedded things cannot be recalled: for them "removed" means "no longer made".

## 4. Teams that do not move
Whether four in ten are stuck or the last one. Many at once is seldom their fault: look first at what the new one cannot do, and at the price of the first step. Then name the cause for each: no owner any more · blocked by something else · it does what the new one cannot · not worth it to them · unknown.

| Cause | Do |
|---|---|
| new one cannot do it | the need was missed: repair, or a valid exception |
| no owner | whoever answers for the product decides: move, freeze, or switch off |
| not worth it to them | true for them, dear for all: the system moves it, or pays by keeping it. Say which |
| frozen product near its end | leave it on the old one, cut off from new versions, with a day |
| unknown | mark in the product, count again |

**Half moved is the dearest state:** two to learn, two to keep, users meet both. Do not start a new large move before the last has an end, unless the new one makes it pointless. **Stopping a move is a decision as well:** say what stays for ever and who keeps it.

## 5. Two systems become one
After a merger, or when two grew side by side.
1. **Should they?** Same people using both, or shared teams and plans: yes. Users and plans never meet: leave them apart, share at most floors and tokens.
2. **No winner as a whole.** For each layer choose the better *contract*: names of roles from one, table from the other. One named person decides; otherwise it is decided by who is larger.
3. **Roles before parts.** Map both sets to shared roles and give both libraries the shared values: they look related before one part has moved. Here the look goes first, by values only and as a release of its own; the parts follow without a second change of look. The rule of part 2 stands: never both in one step. What has no partner is a gap or a purpose the other lacks.
4. **Then parts, by task,** those people meet in both products first; by the ways in part 2.
5. From the day of the decision new needs go into the joined system; the old ones get repairs only. Each keeps an end and a keeper until then.

## 6. Three debts, kept apart
| | Is | Interest |
|---|---|---|
| Design debt | users meet doubles, contradictions, gaps | errors, support, relearning |
| Technical debt | inside is hard to change | each change slower |
| Migration debt | old and new both live | every repair twice; grows with each new use of the old |

**Pay first what charges interest now:** grows with each new screen, or is in the way of planned work. Debt in a place nobody touches can wait, and that is written down. **Stop the growth before clearing up:** old parts no longer offered, a warning at new use. A part cleaned while the source still runs is cleaned again next year. Repairs that ride along with planned work are cheap; a "clean-up quarter" without a goal for users is the first thing to be cut.

## 7. Retiring
Reason · replacement, or "none, and why" · no longer offered · warning with replacement and day · help for those who are left · off, in a version that says so · name never used for something else · the decision stays findable. Retire the documentation too: an old page found by search brings the old part back.

## Good when
A team can tell from the note in two minutes whether it must act · nobody was surprised by a repair · the number of old uses falls and is not refilled · every coexistence has a day · the way back was used once, if only as a rehearsal.

**Example (invented).** Dialog from own code to the platform's element. Contract stays but for the event on closing. Way: same name, inside renewed, behind a feature flag; three teams try. Found: two products had placed a menu by reaching for an inner class. Not our promise, but known: both get a slot before the flag is on for all. After the next major the old inside goes. The outside partner releases twice a year: gets repairs for the old one until its second release.

Sources, read on 31 December 2026: when look, type and distance break others: Nathan Curtis, [Visual breaking change](https://medium.com/p/1e9109fac9c4). One number or many: [Brad Frost](https://bradfrost.com/blog/post/design-system-versioning-single-library-or-individual-components/). Flags off at first, on with the next major: [Carbon](https://carbondesignsystem.com/components/overview/feature-flags/). Staying on the last version when an old platform is needed, list of what to do: [GOV.UK Frontend 5](https://frontend.design-system.service.gov.uk/v5/changes-to-govuk-frontend-v5). [Semantic Versioning](https://semver.org/). Choice of the way, the two libraries, joining two systems, order of debts: our judgement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
