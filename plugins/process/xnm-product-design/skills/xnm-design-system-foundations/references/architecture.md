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

**Built on somebody else's library?**
| Base | Fits when | You keep |
|---|---|---|
| the platform's own controls | they do the job | least: words, tokens |
| a library of behaviour without a look | own look, but keyboard and focus not built by yourself | the look, and following its major versions |
| a finished, styled library | internal tools, small team, its look is acceptable | the distance between its taste and yours; it grows with each override |
| all by yourself | behaviour nobody offers | everything: accessibility, devices, years |

Compare by burden of accessibility, how far theming reaches, who follows its versions, price of leaving. Its licence and whether it is still kept up are looked at first. **Its interface is not your contract** unless you accept that its breaking changes become yours: own names in front where it may be exchanged, else use it openly and say so.

**Copies** of a library are the dearest choice: from the first day they drift apart. Take them only where law, contract or a sale parts the products for good.

## Where does a thing belong
What each layer answers for and which way dependencies run: `layers.md`.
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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
