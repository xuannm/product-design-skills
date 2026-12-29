# New structure for the sports centre website

**My recommendation:** organise the menu around what people come to do (check times, swim, train, book a course, see prices, hire a room) instead of around your departments. The 24 pages become 19. Swimming times moves from four menu clicks to one or two.

I worked from the page list, analytics, card sort and notes. I have not seen the pages themselves, so read each pair of pages before you merge it.

## What the team decides on Thursday

1. **The menu below**, as the version to test with first-time visitors.
2. **The home page stops opening the news by itself.** This can happen straight away.
3. **The staff rota leaves the public website** once staff have another way to read it on their phones.
4. **Room hire gets its own place in the menu**, because of its income rather than its traffic.

Also bring one answer from Operations: **does the gym close at 22:00 or 23:00?** The site says both. The 23:00 page is newer (October, against March), but that doesn't prove it is right.

## The new structure

| Menu | What is in it | German / Turkish (drafts) |
|---|---|---|
| **Times** | Today's hours for pool, gym, sauna and reception; Swimming times | Zeiten / Saatler |
| **Swimming and sauna** | Pool; Sauna (new page); links to swimming times and children's lessons | Schwimmen und Sauna / Yüzme ve sauna |
| **Gym** | Gym, with its hours taken from Times | Fitnessstudio / Fitness |
| **Courses** | Swimming lessons for children, Aqua fitness, Yoga | Kurse / Kurslar |
| **Prices** | Day tickets first, then Membership and Cancel membership | Preise / Fiyatlar |
| **Hire a room** | Rooms and enquiry | Raum mieten / Salon kiralama |
| **Contact and directions** | One page | Kontakt und Anfahrt / İletişim ve ulaşım |

**Footer:** News, Our team, Jobs, Cancel membership.

**Home page, in this order:** today's times with a link to swimming times, prices, children's swimming lessons, courses, hire a room, then the latest news.

A native speaker should check the translated labels. They are here so you can see early whether the menu fits in all three languages.

## Why this structure

- **Times comes first.** Swimming times has 21,800 visits and is the top site search (3,900), yet 38% of people leave the site on the menu route to it. In the card sort, 13 of 15 people put it with the opening times, and 9 named that group "Times".
- **Prices stands on its own, with Membership under it.** 14 of 15 people in the card sort put the two together, but all 15 were long-standing members. 62% of your visitors are new, and 71% of visitors to Prices were never on Membership. Day tickets therefore come first.
- **Children's swimming lessons stay under Courses, with a clear link from Swimming.** The card sort was split 8 to 7, so both routes must work. There is still only one page to maintain.
- **Sauna gets a page.** 610 searches for it found nothing.
- **Hire a room stays prominent.** Six people put it on the "remove" pile, but they were members, not people looking for a room. It is your second largest source of income, and 410 visits brought 96 enquiries.
- **News does not go first.** It is third by visits, behind the home page and swimming times. Of its 19,400 views, 17,900 start with the automatic jump, and the median stay is 4 seconds. That leaves about 1,500 views people chose. Marketing keeps a news block on the home page.

## Where every page goes

"Stays" means the address does not change. Every changed address needs a permanent redirect straight to the new one.

| Page today | What happens | New address |
|---|---|---|
| P01 Home | Stays; remove the automatic jump | `/` |
| P02 News | Stays; footer and home page | `/news` |
| P03 Summer party 2024 | Delete (35 visits) | None; show "page removed" with a link to News |
| P04 Facilities | Remove; the menu replaces it | Redirect to `/` |
| P05 Swimming pool | Merge with P06 | `/swimming` |
| P06 Pool information | Merge with P05 | `/swimming` |
| P07 Swimming times | Move | `/times/swimming` |
| P08 Gym | Move | `/gym` |
| P09 Gym opening hours | Merge with P10 | `/times` |
| P10 Opening times | Merge with P09 | `/times` |
| P11 Courses | Stays | `/courses` |
| P12 Swimming lessons for children | Stays | `/courses/children/swimming` |
| P13 Aqua fitness | Stays | `/courses/adults/aqua` |
| P14 Yoga | Stays | `/courses/adults/yoga` |
| P15 Membership | Stays; listed under Prices | `/membership` |
| P16 Prices | Move | `/prices` |
| P17 Day tickets | Move; show the price on Prices too | `/prices/day-tickets` |
| P18 Cancel membership | Move out of "terms" (640 searches for "cancel") | `/membership/cancel` |
| P19 Room hire | Move | `/hire-a-room` |
| P20 Our team | Stays; footer | `/about/team` |
| P21 Jobs | Stays; footer | `/about/jobs` |
| P22 Staff rota | Move behind a staff login | Not public |
| P23 How to find us | Merge into Contact; last changed in 2024, so check it | `/contact` |
| P24 Contact | Stays; add directions | `/contact` |
| New: Sauna | Write | `/swimming/sauna` |

**The 3,000 season cards:** their printed code opens `/facilities/pool/info/times`. That address must keep working for as long as the cards are in use. Redirect it directly to `/times/swimming`, and scan a real card before and after launch.

## How we get there

**1. Fix now, on the current site**
- Marketing: switch off the automatic jump to News.
- Operations: confirm the gym hours and correct the wrong page.
- Whoever runs the website: link swimming times directly from the home page, and make the search for "sauna" lead to the pool page.
- Management: choose a phone-friendly staff login for the rota. Give staff access first, then remove the public page. Hiding the link is not enough.

**2. Test the menu before building**

Give 10 to 15 people who have never been members a text-only version of the menu, and ask where they would look for:
- when they can swim on Saturday
- what one visit costs
- swimming lessons for a six-year-old
- the sauna
- a room for a party

Ask a few members where they would cancel. If more than about one in five people fail a task, change that label or position and test again. This is a small check, not statistical proof. I am least sure about "Times" as a label and about Cancel membership under Prices.

**3. Prepare the content**
- Give each page one owner. Operations owns all hours, kept in one place and shown wherever they are needed.
- Merge the pages, write the Sauna page, and put day tickets at the top of Prices.
- Freeze the English menu and texts, **then** translate. Otherwise you pay for translating pages that are about to disappear.

**4. Launch the new structure in English, before the languages in March**
- Switch the menu, addresses and redirects together. Test every old address in the table.
- Update internal links and the search, including "kids swimming" and "hire a room".

**5. Add German and Turkish in March**
- Use `/de/…` and `/tr/…`, and leave the English addresses as they are.
- Show a language switch on every page that leads to the same page in the other language. Do not switch language automatically.

If time gets short, move the language launch or translate fewer pages first. Do not translate the old structure.

## How we know it worked

Compare the 90 days after launch with September to November, allowing for the season:

- **Swimming times:** fewer than 38% leave on the way.
- **Search:** "sauna" gives a result, and fewer people search for "swimming times" and "cancel".
- **Hire a room:** more than 96 enquiries. Watch enquiries, not just visits.
- **News:** views will drop sharply. That is expected, because the automatic jump created most of them.

## Questions for you

1. Who can set up redirects and a staff login? This decides how soon steps 1 and 4 can happen.
2. Does the rota show staff names? If so, treat its removal as urgent.
3. Is March a fixed date for both languages?
