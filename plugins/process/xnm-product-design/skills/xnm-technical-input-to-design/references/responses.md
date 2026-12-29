# What an answer of a system means for the person

For HTTP, other interfaces and errors of the business. A code is never the whole story: the same number needs a page in one place, a word at a field in another, and nothing at all in a third.

## First, six questions
1. What was the person doing, and did the request **read** or **change** something?
2. What does the **project's own contract** say this code means? It goes before the table below.
3. Is it certain that nothing happened, certain that it happened, or **not known**?
4. What is still on the screen and stays true? What did the person enter?
5. Can they do something about it, can the product do it alone, or only somebody else?
6. May the request be repeated? Reading: yes. Changing: only if the service promises that twice has the effect of once, or after looking whether it went through.

## The least that helps
| Reach of the problem | Show it as |
|---|---|
| product solves it alone, nobody is delayed | nothing; a record for the team |
| a picture, an extra | a quiet stand-in |
| one field | words at the field |
| one row, one card | in the row, with the way on; the rest stays |
| one area | in the area, keeping what was there |
| result of a light action | short message; never the only place of an error that matters |
| holds for the whole product and lasts | banner that stays until it is over |
| decision needed now | dialog |
| the thing asked for is the page | whole page, with navigation |

## HTTP
Meaning after RFC 9110 (429, 428: RFC 6585; 423: RFC 4918; 451: RFC 7725). The right column is a starting point, not a rule.

| Code | Says | Think of |
|---|---|---|
| 200 | request succeeded | the body may still say that the business said no, or only part of it |
| 201 | something was created | show it, lead to it |
| 202 | taken in, **not done**; may still fail | "We have it", where to look, what if it fails later |
| 204 | done, nothing to send | success. Not "no data", not an error |
| 206 | part of a file or list, as asked for | more is to come; progress only if the whole is known |
| 301, 308 | moved for good | followed silently; old links and bookmarks keep working. 308 keeps the method |
| 302, 307 | elsewhere for now | silent; 307 keeps the method |
| 303 | look over there for the result | after sending a form: reload does not send again |
| 304 | what you have is still valid | show it; no message |
| 400 | request malformed | mostly a fault of the product: the person did nothing wrong. If the contract puts entries here, treat like 422 |
| 401 | not signed in, or no longer | sign in again **at this place**, then go on with the task; entries kept as far as the project allows |
| 403 | known, but not allowed; the same try again is useless | what one may do instead, who can give access. Say no more about the thing than the person may know |
| 404 | not found, or not disclosed; says nothing about for how long | see below |
| 405, 406, 415, 505 | method, format or version not fit | a fault between product and service; for an upload 415: which formats are allowed |
| 408 | the server gave up waiting for the request | reading: again. Changing: look first |
| 409 | conflicts with the present state | name the conflict: who or what changed; keep the person's version; choose or join |
| 410 | gone for good | say so; no "try again" |
| 412, 428 | version is no longer the one that was opened; or the service wants it named | as 409. 428 itself is a fault of the product |
| 413 | too large | the limit, before choosing the file if it is known |
| 416 | that part of the file does not exist | the product starts the transfer again |
| 422 | understood, but the content is not accepted | each message to its field; rules across fields above them |
| 423 | locked | by whom and until when, if one may know; read only meanwhile |
| 429 | too many requests | wait as long as `Retry-After` says; the control tells when. No automatic hammering |
| 451 | not available for legal reasons | say it plainly, no detour around it |
| 500 | unexpected fault | keep the entries. For a change it is **not known** whether it went through |
| 501 | server cannot do this at all | trying again does not help. Take the function away or offer another way; tell engineering |
| 502, 504 | a service behind did not answer properly, or in time | often passes. For a change: not known whether it went through |
| 503 | overloaded or in maintenance | `Retry-After` if given; what works meanwhile |

A code that is not here: look at the contract, then treat it as the first of its hundred. Never guess a meaning.

**404 is several situations:** a page that never existed (help with the address, search, home) · a thing that was deleted (say so, back to the list without it) · a share that has expired (who can send a new one) · a picture (stand-in, no error page) · a related record (the row stays, "no longer available") · something the person may not know about (the same words as for "not found").

## When it is not a code
| Situation | Do |
|---|---|
| 200 with "refused" inside, GraphQL with `errors` beside `data` | read the body; show the parts that came, mark the rest |
| part of it worked | how many went through, which did not and why, repeat only those that can be repeated |
| job failed later | where the person will see it, also when they have left |
| connection for live values lost | say since when the values stand still; fill the gap when it is back |
| events doubled or out of order | the newest by the service's own time or number wins, not the last to arrive |
| field missing, value not known here | show "not known" or the raw name quietly; never the nearest known value; no crash |
| third party down | only what needs it is affected |
| storage of the device full or damaged | what is not kept is said before it is lost |
| product too old for the service | what still works; how to update |
| no answer | "We do not know yet." Look before sending again. After a payment or an order always |

## The table for a project
From the documents the user gives; empty cells become questions with an owner.

| ID, code | When | Task | Certain? | What the product does | Shown where, and the words | The person can | Repeat? | Kept | Needs from engineering | Test |
|---|---|---|---|---|---|---|---|---|---|---|

- Words: what happened for the person, what is kept, what to do. No codes, traces, names of servers, and not whether an account exists. A reference number is fine where support asks for it.
- The words follow the project's terms and voice: `xnm-ux-writing`.
- An endpoint, code or guarantee that the documents do not hold is not invented. "Is it safe to send twice?" is the question to ask most often.
- For engineering: log what the person was doing, not what they typed.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
