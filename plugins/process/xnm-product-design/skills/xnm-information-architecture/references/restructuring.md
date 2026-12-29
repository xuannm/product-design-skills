# Restructuring an existing product

A new structure moves things people have learned to find. Deliver the map and the way back together with the sitemap.

## 1. Old-to-new map
One row for every item of the inventory. The number of rows equals the number of items; no row "and the rest".

`Old place or address | Label | New place or address | New label | Action (keep, move, merge into, split, archive, remove) | Redirect | Reason | Owner`

- **Merge:** name the item that remains and which facts are taken over. Different facts in the two items go to their owner first.
- **Remove:** only after inbound links, a duty to keep the item and the owner have been checked (`xnm-content-strategy`, CST-02). Few visits alone are no reason.
- New items without an old place are listed separately.

## 2. Redirects, bookmarks and shared links
- Each old address leads to the new place of the same content, not to the start page.
- Permanent redirects for permanent moves; no chains of several redirects.
- List the addresses outside your control: printed codes, letters, e-mails already sent, partner sites, links between users, deep links from apps, saved searches and views.
- An item removed without a successor says so and offers the nearest route.
- In an app: old deep links, shortcuts, widgets and notifications open the new place.

## 3. Existing users
- Who loses a habit? Take the most used routes from analytics and name the change for each.
- Say what moved, where the person looks for it, once, and not during a task. A list of all changes stays available.
- Support, help texts and training are changed before the release, not after it.

## 4. Staged release
1. Test the new structure (`xnm-tree-testing`), old against new, with the same tasks.
2. Release to a small group, or one section first. Keep the choice stable: a person does not switch between the two structures from day to day.
3. Widen when the measures hold; set the limits beforehand.

## 5. Measures before and after
Measure the old structure first; afterwards it is gone.

| Measure | Source |
|---|---|
| Success and directness per top task | Tree test, old and new |
| Time or steps to a top task | Analytics, same period and days of the week |
| Searches for items that the navigation should offer | Search log |
| Requests for old addresses without a target | Server log |
| Support contacts that ask "where is …" | Support |

A drop in the first weeks can be loss of habit. Compare new users separately: they have no habit to lose.

## 6. Way back
- What is switched back, by whom, how fast, and until which date it is possible.
- The limit at which it happens, written before the release.
- What cannot be undone: merged items, addresses given to others, saved views. Keep a copy of the old structure and map.

## Numbers
| Number | Label | Source |
|---|---|---|
| Redirects stay at least 1 year | Platform | Google Search Central, Site moves with URL changes, https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes (extract read, December 2026). Keep them longer while the log shows use |
| Permanent redirect: status 301 or 308 | Platform | Google Search Central, Redirects and Google Search, https://developers.google.com/search/docs/crawling-indexing/301-redirects (extract read, December 2026) |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
