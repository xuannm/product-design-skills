# T1
**Decision:** proportional circles, sized by area, not radius (radius = 50 × √(orders ÷ 2,500)).

| City | Orders | Radius |
|---|---|---|
| Alba | 100 | 10 px |
| Brin | 400 | 20 px |
| Corda | 900 | 30 px |
| Dune | 1,600 | 40 px |
| Elm | 2,500 | 50 px |

- **Labels:** city and number at each circle; people misjudge areas.
- **Legend:** nested circles for 100, 900 and 2,500, "Area = orders".
- **Style:** one colour, slightly transparent with a dark outline (3:1 against the map); pale basemap; small circles on top. If circles overlap, enlarge the map.
- **Below:** period, source, table of values.

**Title:** "Elm has the most orders: 2,500 of 5,500"

**Tell the requester:** use a map only if location matters; sorted bars compare cities better. Orders also follow city size.

# T2
**Decision:** one line chart, January and June, three directly labelled lines. Y axis 0 to 60 minutes.

- **South:** 50 → 54, solid, strong colour.
- **North:** 20 → 24, solid, second colour.
- **All patients:** 44 → 30, grey, dashed.
- Patient numbers at every site point: North 200 → 800, South 800 → 200.

**Title:** "Waiting time rose by 4 minutes at both sites; the average fell only because more patients went to North"

**Note at the chart:** "Overall average 44 → 30 min: North's share of patients grew from 20 % to 80 %. With January's patient mix, June would be 48 min."

**Tell the requester:** never show "44 → 30" alone; the board would read it as improvement. Two months are no trend; add February to May if available.

# T3
**No, not as it is.** The 1.5-point axis makes a rise of 1.3 points look like a leap, although only 5 points matter. The break sign does not cure that.

**Show instead:**
- Line chart, six months, y axis 75 to 90, no zigzag, with the note "Axis shows 75 to 90 of 100".
- Pale band from 77.1 to 87.1, labelled "Less than 5 points from the first month". The line stays well inside.
- One colour; label only first (82.1) and last (83.4) value.

**Title:** "Satisfaction is steady at about 83 of 100"
**Subtitle:** "Up 1.3 points in six months; we count 5 points as a real change"

**Tell the requester:** do not announce an improvement. Add the number of answers per month; without it, even the direction may be chance.

# T4
**Decision:** horizontal dot chart, full scale 1 to 5, a bar behind each dot for the likely range. Two groups:

1. **Enough answers:** B 4.3 (410 answers), C 4.1 (380). Strong colour, filled dots.
2. **Too few answers to compare:** A 4.6 (7), D 3.9 (9). Grey, hollow dots, wide bars.

Print rating and answers in each row.

**Title:** "B and C are rated well; A and D have too few answers"

**Note at the chart:** "Dot = average. Bar = where the true average probably lies. Long bar = we know little yet."

**Tell the requester:** do not name A the best or D the worst: their bars overlap all the others. B is probably slightly ahead of C, but 0.2 points is small. Collect more answers for A and D.

# T5
**Decision:** horizontal bars of the change from 2025 to 2026, one row per product, sorted from largest gain to largest loss.

- **Scale:** change in sales (units or currency), zero line in the middle, equal steps on both sides.
- **Colour:** blue to the right for climbed, orange to the left for slipped; unchanged grey.
- **Labels:** product at far left; at the bar "+120 (+15 %)"; right-aligned columns "2025" and "2026".

**Title (fill from data):** "[n] of 18 products climbed in 2026; [product] gained most, [product] slipped most"

**Tell the requester:** 18 crossing lines or paired bars would hide the answer. I read "climbed" as sales, not rank. Large percentages on tiny products mislead, so I sort by absolute change. Compare equal periods; if 2026 is incomplete, use the same months of 2025.

# T6
**Decision:** heatmap, 7 rows (Monday to Sunday) by 24 columns (00 to 23).

- **Colour:** one hue, light = few, dark = many, five rounded steps, legend "calls per hour". Missing hours hatched, never as zero.
- **Labels:** hour every 3 columns; outline and name the busiest blocks with their numbers; exact values on hover, tap, keyboard and in a table.
- **Help lines:** current shift boundaries as thin vertical lines.
- **Margin:** small bars with the total per day.

**Title (fill from data):** "Busiest: [days], [from] to [to], about [n] calls an hour"

**Tell the requester:** use the average of several normal weeks, not one, and check how much the peaks vary. Include missed calls. Calls are not workload: staffing also needs call duration and the target waiting time.

# T7
**Decision:** 14 small line charts, same size and scales, sorted by size of fall, Billing first.

- **X:** weeks 1 to 30; vertical line at week 18, "Help centre opens".
- **Y:** index from 0, average of weeks 1 to 17 = 100.
- **In each panel:** area, percentage change, average tickets per week before and after.
- **Colour:** Billing strong, others dark grey.

**Title:** "Tickets fell in all 14 areas after the help centre opened, most in Billing (−30 %)"

**Note:** "Timing alone does not prove the cause."

**Tell the requester:** I would not use "cut by 30 %". Every area fell, one by 28 %, so something general may be at work: season, fewer customers, an earlier trend. To test it, compare last year's weeks and areas with and without help articles.

# T8
**Decision:** horizontal bars, sorted, starting at zero.

| Shop | Units |
|---|---|
| Shop 3 | 180 |
| Shop 5 | 140 |
| Shop 1 | 120 |
| Shop 2 | 95 |
| Shop 4 | 60 |

- **Scale:** 0 to 200; value at the end of each bar, so no axis numbers or gridlines.
- **Colour:** one colour for all; no legend.
- **Labels:** shop name at left; subtitle "Units sold, [month, year]"; source below.

**Title:** "Shop 3 sold the most: 180 units, three times as many as Shop 4"

**Text alternative:** the title plus "595 units in total, 119 per shop on average".

**Tell the requester:** I numbered the shops in the order given; insert the real names. One month shows no trend, and units say nothing about revenue or shop size.
