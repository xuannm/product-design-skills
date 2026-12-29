# New structure for the sports centre website

**My recommendation:** build the menu around what visitors come to do: check times, see prices, book a course. Swimming times move from the fourth level to the second, with a direct link on the home page. Almost all page addresses stay as they are, so the printed season cards keep working.

The structure is ready to decide on Thursday, but it is not yet proven. The card sort asked only long-standing members, while 62 % of your visitors are new. I would approve it on condition that it passes a findability test with both groups before the build.

## What the team decides on Thursday

1. **Approve the structure below for testing.**
2. **Stop the home page from opening the newest article by itself.** This can happen now.
3. **Keep News out of the main menu.** It gets a place on the home page and in the footer.
4. **Put Room hire in the main menu**, despite its low number of visits.
5. **Name one owner for all opening hours**. I suggest Operations.
6. **Move the staff rota off the public website**, once staff have another way to read it on their phones.

## Fix now, whatever you decide about the structure

- **Gym closing time.** One page says 22:00, the other 23:00. Operations confirms the right time, and both pages are corrected the same day.
- **Automatic news.** 17,900 of the 19,400 news views (92 %) start with the automatic opening, and the median stay is 4 seconds. It pulls people away from the home page. Only about 1,500 views started another way, so News is not really your second most visited page.
- **Staff rota.** If it shows names and working hours, treat it as urgent. Management chooses a place with a sign-in that works on private phones, tells staff, then takes the public page down.
- **Sauna.** 610 searches gave no result. Add a short sauna page, linked from the pool page, and make the search find it.

## Proposed structure

```
Home   direct links: Swimming times · Prices · Children's swimming lessons · Day tickets
       below them: today's opening hours, latest news

MAIN MENU
Times                      all opening hours at a glance
  Swimming times
  Gym opening hours
Prices and membership      full price list
  Day tickets
  Membership
  Cancel membership
Courses
  Swimming lessons for children
  Aqua fitness
  Yoga
Pool, gym, sauna
  Swimming pool            includes the old "Pool information"
  Gym
  Sauna                    new
Room hire
Contact and directions

FOOTER
About us: News · Our team · Jobs
Also repeated here: Cancel membership · Room hire · Contact and directions
```

No page is deeper than level 2. On phones, the four direct links on the home page stay visible without opening the menu.

### Why each part is where it is

| Choice | Evidence | How sure |
| --- | --- | --- |
| **Times** is its own entry | "Swimming times" is the top search (3,900). 38 % leave the site on today's menu route. 13 of 15 grouped swimming times with opening hours, and 9 used the name "Times". | Strong |
| **Prices** comes first in its label, with day tickets beside membership | 14 of 15 members put prices with membership. But 71 % of visitors to Prices never opened Membership; they go on to Day tickets or leave. This entry serves both groups. | Good; test the label with new visitors |
| **Children's swimming lessons** live in Courses, with links from Home and the pool page | The card sort is split: 8 for Courses, 7 for the pool. Courses also has the page's owner and its related pages. | Open; test it |
| **Cancel membership** is visible under membership | 640 searches, 2,700 visits. Its address suggests it now sits under "Terms". | Good |
| **Room hire** is in the main menu | Second largest source of income. 96 enquiries from 410 visits, about one in four. The 6 members who put it on the "remove" pile are probably not its customers. | Business decision |
| **News** is not in the menu | See the automatic opening above. In the card sort, "first group on the table" shows the order of sorting, not importance. | Strong |

### Structures I compared

| Criterion, most important first | **By task (chosen)** | By place: Pool, Gym, Sauna, Rooms | By audience: New, Members, Families, Companies |
| --- | --- | --- | --- |
| Main tasks quick to reach | Yes, level 1 or 2 | Times and prices are spread over several places | Times and prices are needed by every group |
| Supported by evidence | Card sort, search and analytics | Partly: 7 of 15 put children's lessons with the pool | None in your material |
| Room to grow | A new course or facility has a clear home | Good | Weak: many pages fit several groups |
| Cost of change | Low, addresses can stay | Lowest, close to today | High, needs new pages |

- **By place** lost on reaching times and prices. It comes back if new visitors look for swimming times under the pool in the test.
- **By audience** lost on evidence. It comes back if members get their own signed-in area.

## What happens to each page

**Addresses do not have to follow the menu.** Keeping them protects the 3,000 season cards, bookmarks and search results, and makes it easy to go back. Please check that your content system can change the menu without changing addresses.

| Page | Current address | New place | Action | Owner |
| --- | --- | --- | --- | --- |
| P01 Home | / | Home | Keep; new content, no automatic opening | Marketing |
| P02 News | /news | Home and footer | Move in menu | Marketing |
| P03 Summer party 2024 | /news/summer-party-2024 | None | Remove after checking for links to it; the old address says the event is over and links to News | Marketing |
| P04 Facilities | /facilities | Pool, gym, sauna | Rename | Operations |
| P05 Swimming pool | /facilities/pool | Pool, gym, sauna | Keep; takes in P06 | Operations |
| P06 Pool information | /facilities/pool/info | Swimming pool | Merge into P05; redirect **this exact address only** | Operations |
| P07 Swimming times | /facilities/pool/info/times | Times | Move in menu; **address must never break** | Operations |
| P08 Gym | /facilities/gym | Pool, gym, sauna | Keep | Operations |
| P09 Gym opening hours | /facilities/gym/hours | Times | Move in menu; correct the hours | Operations |
| P10 Opening times | /visit/opening-times | Times (overview) | Rename; correct the hours | Reception → Operations |
| P11 Courses | /courses | Courses | Keep | Courses team |
| P12 Swimming lessons for children | /courses/children/swimming | Courses | Keep; add links | Courses team |
| P13 Aqua fitness | /courses/adults/aqua | Courses | Keep | Courses team |
| P14 Yoga | /courses/adults/yoga | Courses | Keep | Courses team |
| P15 Membership | /membership | Prices and membership | Move in menu | Sales |
| P16 Prices | /membership/prices | Prices and membership (overview) | Move up; include day tickets | Sales |
| P17 Day tickets | /visit/day-tickets | Prices and membership | Move in menu | Reception |
| P18 Cancel membership | /membership/terms/cancel | Prices and membership | Move up | Sales |
| P19 Room hire | /about/rooms | Main menu | Move up | Management |
| P20 Our team | /about/team | Footer | Move in menu | Management |
| P21 Jobs | /about/jobs | Footer | Move in menu | Management |
| P22 Staff rota | /about/team/rota | Staff-only place | Take off the public site; old address leads to the sign-in | Management |
| P23 How to find us | /visit/directions | Contact and directions | Merge into P24 and redirect; check the text, last changed in 2024 | Reception |
| P24 Contact | /contact | Contact and directions | Rename; takes in P23 | Reception |
| New: Sauna | /facilities/sauna | Pool, gym, sauna | Write | Operations |

**The main technical risk** is P06. A redirect for everything that starts with `/facilities/pool/info` would also catch the address on the season cards. Scan a real card before and after launch. If your system forces addresses to change, the card address needs a permanent redirect straight to Swimming times for as long as cards are in use.

## How we get there

March is the fixed point, because translating a menu that still changes means paying twice.

1. **This week:** make the "fix now" corrections. Record today's figures, because you cannot measure the old site afterwards.
2. **Test old against new:** people look for things in a text-only version of each menu. Include first-time visitors, members and parents.
3. **Adjust and freeze** the structure and labels. Translation of the menu starts only now; page texts that will not change can start earlier.
4. **Build and launch in English.** Show a short "What has moved" note. Reception knows the changes beforehand.
5. **Add German and Turkish in March.** Keep English addresses unchanged and add `/de/` and `/tr/`, so nothing moves a second time. Start with times, prices, courses, day tickets and contact. News can wait.

If time gets short, launch fewer translated pages. Do not skip the test.

### The test

Plan about 50 people per menu. That shows only large differences, roughly 25 to 30 percentage points. If you cannot reach that number, talk to 5 to 8 non-members at reception and use what they say as hints, not percentages.

Example tasks, worded without the menu labels:

- You want to do some lengths before work tomorrow. Can you?
- You are visiting once with a friend. What will it cost?
- Your six-year-old should learn to swim.
- You no longer want to pay every month.
- You need a space for 40 people on a Saturday.
- You want to warm up in the heat after training.

**Go ahead if** swimming times are clearly easier to find and no other task gets clearly worse. If children's lessons fail, change their place and test that task again.

### Menu labels in three languages

These are drafts for a native speaker to check, and for a test on a narrow phone.

| English | German | Turkish |
| --- | --- | --- |
| Times | Zeiten | Saatler |
| Prices and membership | Preise und Mitgliedschaft | Fiyatlar ve üyelik |
| Courses | Kurse | Kurslar |
| Pool, gym, sauna | Schwimmbad, Fitness, Sauna | Havuz, spor salonu, sauna |
| Room hire | Räume mieten | Salon kiralama |
| Contact and directions | Kontakt und Anfahrt | İletişim ve ulaşım |

The site search should also understand visitors' own words: "kids swimming", "opening", "cancel", "hire a room", "sauna".

### After launch: what we watch, and when we go back

| Measure | Today | Aim |
| --- | --- | --- |
| People who leave on the menu route to swimming times | 38 % | Clearly lower |
| Searches for "swimming times" | 3,900 in three months | Lower |
| Searches for "sauna" without a result | 610 in three months | 0 |
| Room hire enquiries | 96 in three months, about 32 a month | Not lower |

Keep the old menu ready for three months. I suggest switching back if the season-card code fails and cannot be fixed the same day, or if room enquiries fall below 20 in a month without a seasonal reason. The team should set these limits before launch.

## Questions for the team

1. Can the content system change the menu without changing addresses? This decides how large the job is.
2. Does the rota show names, and is there already a staff area or app?
3. Who keeps German and Turkish up to date when times and courses change?
4. Is the list of pages complete? It has no sauna page, no legal or privacy page, and none of the recent news articles.

**What I could not check:** I worked from your four files, not the live site. Apart from the route to the swimming times, I inferred today's menu from the page addresses. The figures cover September to November only, so summer may look different. Also have someone check the legal rules on cancelling a membership and on publishing staff data in your country.
