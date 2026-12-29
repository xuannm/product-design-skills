# New structure for the sports centre website

**My recommendation:** build the menu around what visitors come for: times, prices, the pool, courses. Keep almost all page addresses as they are. The site goes from 24 pages to 21, and the structure is finished before translation for March begins.

**Three things should not wait for Thursday:**

1. **Take the staff rota off the public website.** Anyone can currently see it. Put a password on the page at its present address, so staff can still open it on their phones at home. Tell them first.
2. **Find out when the gym closes.** Opening times says 22:00, Gym opening hours says 23:00. The 23:00 page was changed more recently (October, against March), but that does not prove it is right. Ask the gym, then correct the wrong page.
3. **Stop the home page from opening the newest article after 10 seconds.** It takes people away from what they came for.

## The proposed structure

**Main menu**

| Menu item | Pages in it |
| --- | --- |
| **Times** | Opening times (building, gym and sauna on one page), Swimming times |
| **Prices** | Prices, Day tickets |
| **Pool, sauna and gym** | Overview (today "Facilities"), Swimming pool, **Sauna (new)**, Gym |
| **Courses** | All courses, Swimming lessons for children, Aqua fitness, Yoga |
| **Membership** | Membership, Cancel membership |
| **Room hire** | Room hire |

**Top of every page:** search, language choice, Contact, How to find us
**Bottom of every page:** News, Our team, Jobs, Cancel membership

**Home page, in this order:**
1. Today's opening and swimming times
2. Links to Prices, Day tickets and Swimming lessons for children
3. Courses and Room hire
4. The latest two or three news headlines

## Why this structure

- **Times comes first.** "Swimming times" is the most frequent search (3,900). Today the page is four menu steps deep, and 38 % leave the site on the way. In the card sort, 13 of 15 people put the times pages together, and "Times" was the most used name for the group (9 people).
- **Prices is separate from Membership.** In the card sort, 14 of 15 put them together. But all 15 were members of more than a year, while 62 % of your website visitors are there for the first time. Of the visitors to Prices, 71 % never open Membership; they go on to Day tickets or leave. I give real behaviour more weight here.
- **Swimming lessons for children sits in Courses, with a clear link from Swimming pool.** The card sort was split 8 to 7, so both routes must work. It stays one page.
- **Sauna gets its own page.** There were 610 searches for it, all without a result.
- **Cancel membership is easy to find.** People searched for "cancel" 640 times, and the page is now hidden under the terms.
- **Room hire goes in the main menu, despite only 410 visits.** 96 enquiries came from them, about one for every four visits, and it is your second largest source of income. Six card sort participants would have removed it, but they are members, not necessarily people who hire rooms.

### Why News should not be first

News has 19,400 views, but 17,900 of them (92 %) start on the home page, which opens the article by itself. The median time on a news page is 4 seconds. That leaves about 1,500 views that began elsewhere. Marketing still gets headlines on the home page. Urgent news, such as a pool closure, belongs on the Times pages too.

## What happens to each page

| Page | What happens | Address |
| --- | --- | --- |
| Pool information | Merge into Swimming pool | Forward to `/facilities/pool` |
| Gym opening hours | Merge into Opening times | Forward to `/visit/opening-times` |
| Summer party 2024 (35 visits) | Remove | Forward to `/news` |
| Staff rota | Move to a staff area with sign-in | Password now; no public page later |
| Sauna | Write new | `/facilities/sauna` |
| The other 20 pages | Keep; some get a new place in the menu | **No change** |

**The season cards:** 3,000 printed cards open `/facilities/pool/info/times`. Swimming times therefore stays at exactly that address. When Pool information is forwarded, forward only that one page, not everything below it, or the cards will stop working.

Some addresses will not match the menu, for example `/membership/prices`. That is a deliberate trade: few visitors read addresses, and existing links, bookmarks and search results keep working.

## How we get there

I don't know your team's capacity, so the dates below are worked back from March. Please check them with whoever builds the site.

| When | What | Who |
| --- | --- | --- |
| **Now** | The three urgent fixes. Also make the search for "sauna" lead to Swimming pool until the new page exists. | Management, Operations, Marketing |
| **Thursday** | Take the decisions listed below. | Team |
| **Next** | Test the menu with about 10 people who are *not* members, including German and Turkish speakers (see below). | Designer, Reception |
| **By end of January** | Merge the pages and write Sauna. Check that prices are current: Prices and Day tickets were last changed in January and February 2026. | Operations, Reception, Sales |
| **By mid-February** | Switch to the new menu and home page. Set up the three forwards. Scan a real season card. | Website developer |
| **Mid-February to March** | Translate the final pages, starting with Times, Prices, Day tickets, Pool, Courses and Contact. | Translators |
| **90 days after the switch** | Compare with today's figures. | Marketing |

### The menu test

Show only the menu, on paper or a phone. Ask where people would look for:

- swimming times on Saturday
- the price of one visit
- the sauna's opening hours
- swimming lessons for a child
- a room for a party
- how to cancel a membership

If three or more of the ten start in the wrong place on the same task, change that label or add a link, then test it again. I would watch **Times** most closely: the name comes from long-standing members, and "Opening times" is the fallback.

### German and Turkish

- Leave the English addresses alone and add `/de/…` and `/tr/…` beside them. The season cards then open the English page, so the language choice must be easy to see there.
- Enter times and prices once and show them in all three languages. Otherwise the 22:00/23:00 problem can appear three times over.
- Check the menu with the real translated words before it is built. "Pool, sauna and gym" is the longest item and the most likely to break on a phone.

### How we know it worked

- Far fewer than 38 % leave on the way to Swimming times.
- Fewer searches for "swimming times", "prices" and "cancel".
- "sauna" gives a result.
- More than 96 room hire enquiries in 90 days. Allow for the season when you compare.

## Decisions for Thursday

1. Do we accept the six menu items, to be confirmed by the test? **I recommend yes.**
2. Does News move out of the menu and onto the home page? **Yes.**
3. Does Room hire get a place in the main menu? **Yes.** The cost is a sixth item.
4. Who is responsible for *all* opening hours? Today Reception and Operations each keep their own page. **I suggest Operations**, because it already keeps the swimming times.
5. Where will the rota live permanently, and who sets that up? **Management should name one person.**

## What I need from you

- Is it 22:00 or 23:00? The new Times page cannot go live without this.
- Is the sauna included in the pool ticket, and does it have its own hours? This decides what goes on the Sauna and Prices pages.
- Can your website system forward single addresses, protect a page with a password and handle three languages? If not, the February dates will move.

I worked from the page list, the figures and your notes; I have not seen the pages themselves.
