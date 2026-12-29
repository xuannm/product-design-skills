# The small things of daily software

Where does one land after saving? What does "select all" select? These questions rarely stand in a brief and decide whether a tool is pleasant. Ask one of them, or let them come along with a design.

## What to say
| You want | Say |
| --- | --- |
| what happens next | "They have just added a tenant. What do they see now?" |
| nothing lost | "The phone rings in the middle of this form. And then?" |
| the right place | "Should these settings slide in from the side or get a page?" |
| the right control | "Seven kinds of leave, one to pick. What do I use?" |
| a good search | "People type names without accents and half an article number." |
| many at once | "They tick three hundred rows and press approve. What can go wrong?" |
| work that runs by itself | "The import starts every night. What does the person in charge need to see?" |
| a second pair of eyes | "Which little things would annoy people here?" |

**Vietnamese:** "Vừa thêm khách thuê xong thì màn hình nên hiện gì tiếp?"

**Vietnamese:** "Phần cài đặt này trượt từ bên phải ra hay làm trang riêng?"

**Vietnamese:** "Nhìn giúp mình mấy màn này có chi tiết nhỏ nào gây khó chịu không."

## Which page is read for what
```mermaid
flowchart TB
  see["What is on the screen?"] --> q["Three to seven questions<br/>xnm-abnormal-case-finder"]
  q --> act["Save, delete, come back<br/>popup or page, schedules<br/>xnm-interaction-flow-design"]
  q --> tab["Rows, selection, columns<br/>xnm-data-visualization-design"]
  q --> form["Controls and fields<br/>xnm-form-design"]
  q --> find["Search<br/>xnm-search-ux-review"]
  q --> fresh["Loading, renewing, messages<br/>xnm-states-and-feedback-design"]
  q --> pic["Pictures to hand over<br/>xnm-spec-writer"]
```

In words: what stands on the screen decides which few questions are asked. Each leads to one page of one skill, and only that page is read. A direct question goes to its page at once.

## How firm an advice is
| Said as | Rests on |
| --- | --- |
| must | a standard or a platform, with its clause |
| cannot | a limit of your technology, with who said so |
| tends to | a study, with its conditions |
| usually, because | experience |
| to be tried | a guess |

What your project has decided goes first. It is raised again only for access, safety, law, or loss of money or data. There is no fixed place for a search field, no fixed number of suggestions and no fixed size for a picture here.

## Limits of this
- What a service can do is asked, not assumed: matching without accents, an action on all results, drafts on the server, runs that are made up.
- From pictures one sees no behaviour. That is "not checked", not a fault.
- Often two ways are right. Then you hear on what it hangs.

More: [states, errors and tables](states.md) · [strategy](strategy.md) · [what was tested](../evals/practice-and-strategy.md)

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
