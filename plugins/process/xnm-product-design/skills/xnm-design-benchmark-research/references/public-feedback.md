# Social networks, stores, forums: pictures and what people say

Read with `xnm-design-benchmark-research` when a video, post, comment, review or thread is a source: to see screens that are hard to reach, or to learn what people like and dislike in a competitor's product.

## Public pages first
Work with what is public, in this order: open pages whose terms allow it (many forums, review sites, the press, the maker's help pages), then public pages of networks and stores. Closed groups and signed-in pages are not looked for.

## Who opens the page
Being visible without an account does not mean that a program may collect it. Most of these networks forbid access by automated means, some of them expressly "logged in or not". A browser driven by the assistant can count as that, so on the networks marked **person** below:

- The assistant finds candidates with web search and gives a **capture list**: link, what to look for, time in the video if known, what to write down.
- The person opens them, takes the picture or a screen recording, or copies the passages that matter, and hands them over.
- The assistant does the rest: frames from the recording (`scripts/visual_board.py frames`), register, grouping, comparison.

An official interface is the other way, with a key of the user's own and inside its rules.

## Source by source
State of December 2026. Terms and login walls change: open the current terms before relying on a row, and write the date. "Seen without an account" comes from third-party tests, not from the networks.

| Source | Good for | Seen without an account | Terms on automated access | Way |
|---|---|---|---|---|
| YouTube | walkthroughs, screens behind a login, comments | videos, comments, search | forbidden without permission or a legal ground; no download [1] | **person**; YouTube Data API for comments: most data may be kept 30 days at most, then refreshed or deleted [2] |
| Facebook | owner groups, Pages | some Pages; often a login | forbidden without permission, logged in or not [3] | **person** |
| Instagram, Threads | short clips, reactions | little on Instagram, more on Threads; changes often | forbidden without permission; Threads also names manual collecting [3] | **person**, single posts |
| TikTok | short clips, first impressions | public videos, partly comments | forbidden without written approval (US terms) [4] | **person** |
| X | reactions to a release, outages | single posts, few replies, no search | crawling and scraping forbidden without written consent [5] | **person**, or its paid interface |
| LinkedIn | business software, maker's posts | little | scraping and bots forbidden [6] | **person** |
| Reddit | long, reasoned threads | threads and search | forbidden without written consent [7]; public API reported to end in March 2027 [8] | **person** |
| App Store | complaints by version and country | a selection of reviews | scraping, copying and analysing by automated or similar manual means forbidden [9] | **person**, a few reviews. Own app: App Store Connect |
| Google Play | the same, with the maker's replies | a selection of reviews | not against the site's robots.txt [10] | look at robots.txt; else **person**. Own app: Play Console |
| Zalo, Telegram, Discord, closed groups | local owner communities | almost nothing | differs. Zalo's terms name no scraping, but forbid third-party programs that were not approved [11] | **person** who is a member; gist only |
| Forums, review sites, trade press | long-term use, comparisons | mostly open | differs per site | read terms and robots.txt; if they allow it, page by page. Otherwise **person** |

A source that is not listed: look up its terms and robots.txt first. Not found or not clear: **person**.

**Exception: signed in, only when the user asks for it.** Not on the networks marked person, neither in the user's browser nor with an account made for this: the ban does not depend on the login, the account can be closed, and Facebook allows one account per person [3]. Elsewhere (a trial of a product, a forum) if the terms allow automated access and comparing with a competitor; unclear: the user decides. The user signs in themselves, no password in the chat; only pages named beforehand, read only; stop at a CAPTCHA or warning.

## What people say
1. **Question first:** which product, which task, which period and market. Look for praise as well as complaints.
2. **Choose openly:** write down where one looked, the search words, the sorting ("newest", not only "most helpful"), the period and the number read. The same number per product, as far as it can be had.
3. **One line per remark:** source and link · date · product, version, market · task · what happened, in short · praise, complaint or wish · own experience or hearsay. The author's name, picture, handle and profile are not recorded; number the remarks (F-01).
4. **Set apart:** paid or sponsored reviews, the maker's own people, copies, campaigns, remarks about price, delivery or service instead of the design, and versions that no longer exist.
5. **Group** by task and cause. For more than a handful use `xnm-qualitative-analysis`: remarks are its data, and one author counts once.
6. **Check in the product** or in a second kind of source before a remark becomes a weakness.

**Opinions online are a hint, not a picture of all users.** Those who write have often chosen the product, and the very pleased and very angry write more than the rest [12]. So:

- "11 of 60 reviews read (App Store, UK, Oct to Dec 2026) mention lost bookings", never "18 % of users lose bookings".
- No ranking of products by stars or by number of complaints: age, market and number of users differ.
- Label **[Secondary]**, "user opinion". What it gives is a question for a test or an interview, not a proven need.

## Evidence and people
- Video or post in the register: `source_type` `review`, or `marketing` if the maker published or paid for it; address with the time in the video, date published, version and market, or "unknown". Another person's version may be old or from another market.
- Crop to the product. No faces, names, number plates, comments with names, or children.
- Quote sparingly, a short passage with link and date. A quotation can be found again by search: for anything sensitive, and always for closed groups, only the gist, without link to the person or the group's name.
- Never join a group under a false reason. Ask its administrators before studying it.
- Keep the remarks only as long as the benchmark needs them. Collecting personal data can fall under privacy law even when it is public: a point for the user's legal team.

## In the result
Say in one line what was read, by whom it was opened, and what could not be reached. "Not reached" is not "nobody complains".

## Sources
Read in December 2026, some as stored copies: this is a summary and no legal advice.
1. YouTube Terms of Service, 17 March 2025: https://www.youtube.com/t/terms
2. YouTube API Services Developer Policies, III.E: https://developers.google.com/youtube/terms/developer-policies
3. Facebook Terms 3.1 and 3.2 (1 January 2025), Instagram Terms of Use, Threads Terms of Use, as filed by Meta for the third quarter of 2025: https://ag.ny.gov/sites/default/files/social-media-policy-report/2025-q3-meta-platforms-inc-policy.pdf. Newer versions not read.
4. TikTok US Terms 3.4, 15 July 2026, as filed: https://ag.ny.gov/sites/default/files/social-media-policy-report/2026-q1q2-tiktok-inc-policy-1.pdf
5. X Terms of Service, 10 April 2026, as filed: https://ag.ny.gov/sites/default/files/social-media-policy-report/2026-q1q2-x-corp-policy-1.pdf. The version of 9 October 2026 not read.
6. LinkedIn User Agreement 8.2, 3 November 2025, read only as quoted by others: https://www.linkedin.com/legal/user-agreement
7. Reddit User Agreement, section 7, 1 July 2026, as filed: https://ag.ny.gov/sites/default/files/social-media-policy-report/2026-q1q2-reddit-inc-policy-1.pdf
8. CPO Magazine on Reddit's API in 2026 (press): https://www.cpomagazine.com/digital/reddits-2026-api-changes-what-enterprise-data-and-privacy-teams-need-to-know/
9. Apple Media Services Terms, 14 September 2026: https://www.apple.com/legal/internet-services/itunes/us/terms.html
10. Google Terms of Service, version of 22 May 2024: https://policies.google.com/terms/archive/20240522
11. Zalo terms, article 4, in force since 5 September 2026: https://zalo.vn/dieukhoan/
12. Nan Hu, Jie Zhang, Paul Pavlou, "Overcoming the J-shaped distribution of product reviews", Communications of the ACM 52(10), 2009.

Seen without an account: https://maketecheasier.com/view-instagram-twitter-facebook-without-an-account/ and https://socialparse.dev/blog/what-social-media-shows-logged-out (a seller of such data), both December 2026.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
