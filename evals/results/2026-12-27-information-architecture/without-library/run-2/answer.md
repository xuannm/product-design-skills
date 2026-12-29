# New structure for the sports centre website

**Recommendation:** build the main menu around what people come for: times, prices, courses, the facilities, membership and room hire. News leaves the menu and stays on Home. Keep the existing web addresses, so the code on the 3,000 season cards goes on working.

On Thursday, approve this as the version to test, not as final. 62 % of your visitors are new, but the card sort asked only long-standing members.

## Proposed structure

```
Home            direct links to Swimming times, Prices, Swimming lessons
                for children; latest news below

MAIN MENU
1 Times                   all opening times on one page: centre, pool, sauna, gym
    Swimming times
2 Prices                  day tickets first, then membership prices
    Day tickets
3 Courses
    Swimming lessons for children   (also linked from Swimming pool)
    Aqua fitness
    Yoga
4 Pool, sauna, gym        today "Facilities"
    Swimming pool         includes today's Pool information
    Sauna                 new page
    Gym
5 Membership              links to Prices
    Cancel membership
6 Room hire

TOP OF EVERY PAGE         Search · How to find us · Contact · Language (from March)
BOTTOM OF EVERY PAGE      News · Our team · Jobs · Cancel membership

NOT PUBLIC                Staff rota
```

This takes you from 24 listed pages to 21 public ones: three go, the rota moves out, and Sauna is added.

## Why it looks like this

| Decision | Reason |
| --- | --- |
| **Times comes first** | Swimming times is the most visited page after Home (21,800) and the top search (3,900). It is four menu steps deep today, and 38 % leave on the way. It will be two steps by menu, one from Home. 13 of 15 members grouped it with opening times, and "Times" was their most used name for that group (9). |
| **Prices is separate from Membership** | 14 of 15 members put them together, but 71 % of visitors to Prices never go to Membership. They go on to Day tickets or leave. Here I follow the behaviour of all visitors over the members' sort. |
| **News is not in the menu** | It ranks high only because Home opens the newest article after 10 seconds. That causes 17,900 of its 19,400 views, and the median stay is 4 seconds. About 1,500 views remain, similar to Jobs. |
| **Room hire is in the menu** | It has only 410 visits, but 96 enquiries: about one for every four visits. It is also your second largest source of income. Six members put it on the "remove" pile, but they are probably not the people who hire rooms. |
| **Children's lessons sit under Courses** | The sort was a near tie: 8 for Courses, 7 for Swimming pool. So the page has one home and a clear link from the other. |
| **Sauna gets its own page** | 610 searches found nothing. |
| **Cancel membership moves up** | 640 people searched for it. It is hidden under membership terms today. |

## What happens to each page

The menu changes, but the addresses stay. This avoids broken links and leaves less to do before March. The drawback is that some addresses will not match the menu, which few visitors will notice.

| Page | What happens | Address |
| --- | --- | --- |
| P01 Home | Remove the automatic jump, add direct links | stays |
| P02 News | Move to Home and page bottom | stays |
| P03 Summer party 2024 | Remove (35 visits) | forward to `/news` |
| P04 Facilities | Rename "Pool, sauna, gym" | stays |
| P05 Swimming pool | Add the content of P06 | stays |
| P06 Pool information | Merge into P05 | forward to `/facilities/pool` |
| **P07 Swimming times** | Move under Times | **must stay: `/facilities/pool/info/times`** |
| P08 Gym | Show the hours from Times, do not retype them | stays |
| P09 Gym opening hours | Merge into P10 | forward to `/visit/opening-times` |
| P10 Opening times | Becomes the Times page | stays |
| P11–P14 Courses, children's lessons, Aqua fitness, Yoga | Keep; link P12 from P05 | stay |
| P15 Membership | Keep | stays |
| P16 Prices | Move to main menu | stays |
| P17 Day tickets | Move under Prices | stays |
| P18 Cancel membership | Move directly under Membership | stays |
| P19 Room hire | Move to main menu | stays |
| P20, P21 Our team, Jobs | Move to page bottom | stay |
| P22 Staff rota | Move behind a staff login | close once staff have the new one |
| P23, P24 How to find us, Contact | Move to page top; check P23, last changed in November 2024 | stay |
| New: Sauna | Write it | `/facilities/sauna` |

If your website system builds addresses from the menu, tell me before Thursday. Then every moved page needs a permanent forward, starting with P07.

## How we get there

**1. Fix now, whatever the new structure**
- Switch off the automatic jump from Home to News.
- Settle the gym closing time. One page says 22:00, the other 23:00. The 23:00 page is newer (October against March), but that does not prove it is right. Operations should confirm it, then correct both pages.
- Give staff a rota they can open on their phones at home with a login. Then take the public page down. Do not simply delete it, because staff rely on it.
- Make the search for "sauna" lead to the Swimming pool page until the new page exists.
- Link Swimming times directly from Home.

**2. Test the menu with new visitors (January)**
- Ask about 15 people who are not members, for example at reception. Include some who might hire a room, and some German and Turkish speakers.
- Show only the menu words, on paper or a phone. Ask where they would look for: today's swimming times, the price of one visit, a children's swimming course, the sauna, gym closing time, and a room for a party.
- Suggested pass mark: 12 of 15 find each one without help. If not, change the label or position and test again.
- Watch two labels closely: "Times" (could it mean course times?) and "Pool, sauna, gym".

**3. Build and launch in English (February)**
- Merge the pages, write Sauna and set up the three forwards.
- Give all opening times one owner. I suggest Operations. Today Reception and Operations each publish their own.
- Scan a real season card before and after launch.

**4. Add German and Turkish (March)**
- Translate only after the English menu has passed the test. Have native speakers check the menu words and leave room for longer ones.
- Keep English at today's addresses and add `/de/` and `/tr/` versions.
- The language switch should open the same page in the other language. This matters most on Swimming times, where the season cards lead.

**5. Compare after 90 days**

| Measure | Today | Aim |
| --- | --- | --- |
| Leave on the way to Swimming times | 38 % | under 20 % (my suggestion) |
| "Sauna" searches without a result | 610 | 0 |
| Room hire enquiries | 96 | more than 96 |

News views will fall sharply once the jump is off. Tell the team beforehand: that is the false count disappearing, not lost readers. Allow for the season when you compare.

## Decisions for Thursday

1. Do we take this six-item menu into testing?
2. Does News leave the menu and stay on Home? Marketing suggested the opposite, so show them the 17,900 figure before the meeting.
3. Who owns all opening times?
4. Who sets up the staff login for the rota, and by when?
5. Who does the work in January and February? I don't know your capacity. If time is short, keep the step 1 fixes, Times, Prices and Room hire, and postpone the page merges.

## Please check before the meeting

- When does the gym really close?
- Is the page list complete? It contains no single current news article, although Home opens one, and no legal pages such as privacy.
- Are the prices current? The page was last changed in January 2026.

I worked from the page list and figures and have not seen the pages themselves. Whoever merges them should check that nothing gets lost.
