# Loading, and getting more

Read when data arrives late, in parts, or in quantity.

## Five decisions, not one
| Decision | Choices |
|---|---|
| **When is it fetched?** | at the start · when needed · ahead · a part at a time |
| **How does one reach more?** | pages · "load more" · by scrolling · search and filter first |
| **How much is drawn?** | everything · only what is in view (virtualised) |
| **What is shown meanwhile?** | what was there · skeleton · spinner · progress · nothing |
| **How fresh is it?** | always asked anew · kept with its time · renewed quietly · live |

They combine: numbered pages whose pictures load when they come into view; endless scrolling that draws only what is seen. "Lazy loading or pages?" compares two different rows: answer both.

## Reaching more
| The task | Fits | Because |
|---|---|---|
| find a certain record, come back to it, compare, report on | pages, with filter and search | a place that stays, can be named and linked |
| look through without a goal | scrolling on, or "load more" | nobody needs a position |
| look through, and the foot of the page or the keyboard matters | "load more" | the end can be reached, new things come when asked for |
| work through a long list and act on many | pages or a virtualised grid | selection and position have to hold |
| know how many there are | needs a total from the service | without it: "more than", no page numbers |
| always the newest | time order; new ones announced, not pushed in | reading position |

- The interface of the service decides too. **Offset** allows jumping to page 7, but slips when something is added or deleted meanwhile. A **cursor** stays exact and allows next, mostly previous, no jump, often no total. Promise only what it gives.
- Must a page be found by search engines or shared: real addresses for each page.
- **Virtualising** saves drawing, not fetching. Before proposing it: searching in the page by the browser, printing, screen readers (position and total have to be told), focus on a row that is taken away, rows of different height. Worth it when drawing has been measured as slow. Until then pages are the simpler cure.
- No thresholds from memory ("from 1,000 rows on ..."). The project's requirement, or a trial with real data on the slowest device.

## What is shown meanwhile
| Situation | Show |
|---|---|
| first time, form of the content known | skeleton in that form; heading and controls already there |
| first time, short or form unknown | small sign in the place of the content |
| something is there already | leave it; a quiet sign that it is being renewed; its time |
| pressed a button | the button itself is busy, keeps its width and its name |
| length known | progress in things that are counted: "3 of 12 files" |
| length not known | say what is being done; **no invented per cent** |
| it takes long | go on elsewhere, and where the result will be |
| parts arrive one after the other | each in its reserved place; nothing jumps |

Do not hide content that is there in order to show a loading picture. A very short wait needs no sign.

## Renewed while somebody looks or works
| What do they do there? | Renewing |
|---|---|
| nobody touches it (screen on a wall, a state that is watched) | by itself, with the time of the data |
| reads | new things announced and put in on pressing; values may change in place, order does not |
| selects, writes, compares | never replace the whole. Only the changed records, not the one in work; mark what changed; order and rows wait |
| decides on money or on others | show the change before the act, check again at the act |

Selection, entries, focus, open parts and position survive each renewal. The record in work was changed elsewhere: say it there, before saving. Needs from the service: which records changed since when. Without that: a button "Renew" and the time are better than a table that jumps. Always a way to renew by hand; no connection: the time stands still and is seen.

## The moments that are forgotten
| Moment | Behaviour |
|---|---|
| first part fails | the area says so, with another try; not the picture for "nothing found" |
| a later part fails | keep all that is there; the message stands at the end of the list |
| end reached | say it once |
| new ones arrive while reading | "4 new" to press; position stays |
| filter or order changes while loading | stop the old request; its late answer is thrown away; begin at the first page |
| two requests under way | the answer to the newest question counts, whichever comes last |
| back from a detail | the same place, the same filter; where the record is gone, its neighbour |
| last record of the last page deleted | go to the page before |
| shown at once, then refused | take it back visibly at the place, say why |
| pulled to renew, nothing new | the new time |
| live values stop | "as of 14:05", no longer looking live |
| text that streams in | can be stopped; what is there stays; not announced letter by letter |

For assistive technology: say "loading" once if it takes noticeable time, then the result ("24 more, 72 in all"); focus stays where it is.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
