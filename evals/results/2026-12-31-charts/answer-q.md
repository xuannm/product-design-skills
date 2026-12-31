## T1
**Show:** one circle per city, centred on it. Circle area, not radius, stands for orders.

**Radii** (50 × √(orders / 2,500)): Alba 10 px, Brin 20, Corda 30, Dune 40, Elm 50.

**The map also needs:**
- The name and number at each circle ("Elm 2,500"), because areas are hard to compare exactly.
- A size key with two or three circles, e.g. 100, 900, 2,500: "Circle area = orders".
- One colour, slightly transparent with a dark outline; small circles on top if they overlap. Pale base map.
- Period, source and update date.

**Title:** "Elm has the most orders: 2,500 of 5,500"

**Tell the requester:** use the map only if location matters. To compare cities, sorted bars from zero are better.

## T2
**Show:** a line chart with two points in time, January and June. North and South are solid coloured lines; "All patients" is dashed grey. Axis 0 to 60 minutes.

**Labels at the points, with patient numbers:**
- South 50 (800) → 54 (200)
- North 20 (200) → 24 (800)
- All 44 (1,000) → 30 (1,000)

**Title:** "Waiting time rose by 4 minutes at both sites; the average fell only because more patients went to North"

**Note at the chart:** "North's share of patients rose from 20 % to 80 %. With January's patient mix, the June average would be 48 minutes, not 30."

**Tell the requester:** do not report "44 to 30" alone as an improvement. The months between are not shown; add them if available.

## T3
**No, not as it is.** Satisfaction rose 1.3 points, from 82.1 to 83.4. The axis covers only 1.5 points, so the rise fills almost 90 % of the height. The zigzag does not repair that.

**Do instead:** keep the line, with the axis from 78 to 88, no zigzag. Add a thin dashed line at 87.1: "+5 points: a change that matters to us". The rise then takes about an eighth of the height. Label only the first and last points, 82.1 and 83.4. Subtitle: "Scale 0 to 100; axis shows 78 to 88". Add months and source.

**Title:** "Satisfaction is almost steady: up 1.3 points in six months"

**Tell the requester:** without the number of answers, nobody can say whether 1.3 points is more than chance.

## T4
**Show:** horizontal dot chart, one row per shop, full scale 1 to 5. No bars, no ranking.

- **Enough:** B 4.3 (410 answers), C 4.1 (380). Solid dark dots with a band.
- **Too few answers to judge:** A 4.6 (7 answers), D 3.9 (9). Below, hollow dots, lighter band. Better: show each single answer as a small dot once supplied.

Print mean and number of answers in each row.

**Title:** "B and C are rated just above 4; A and D have too few answers to compare"

**Note at the chart:** "The dot is the average of the answers. The band shows where the true average probably lies (95 % interval)."

**Tell the requester:** do not name A best or D worst. Collect more answers there first.

## T5
**Show:** horizontal bars of the change, 2026 minus 2025, one per product, sorted from largest gain to largest loss.

**Scale:** sales units or currency, one scale, zero line in the middle; gains right, losses left.
**Colour:** blue for gains, orange for losses.
**Labels:** product name in a fixed left column; at each bar "+120 (+15 %)"; both years' sales in small columns on the right.

**Title (fill in):** "[n] of 18 products grew; [X] gained most (+…), [Y] lost most (−…)"

**Warnings:** compare equal periods; if 2026 is incomplete, use the same months of 2025. Percentages on small sales mislead, so sort by amount. Mark launched or discontinued products "new" or "ended", without a percentage. If "climbed" means rank, add the old and new rank as a column.

## T6
**Show:** a heatmap; the pattern matters more than exact values. Seven rows, Monday to Sunday; 24 columns, 0 to 23 h.

**Colour:** one hue, light to dark, five or six equal steps from zero, one scale for all days. Key: "Calls per hour".
**Labels:** hours every three columns; numbers printed only in the busiest cells, which also get an outline. Thin lines at current shift changes. All 168 values in a linked table.

**Title (fill in):** "Calls peak on [day] from [hour] to [hour]; [days] stay quiet"

**Warnings:** state the weeks covered. One week may not be typical: use the average of several, and mark public holidays. Hatch hours without data. Calls are not staffing: call length and target answer time are also needed to size shifts.

## T7
**Show:** a line chart, weeks 1 to 30. Billing in one strong colour, thicker; the other 13 areas thin grey. Each area is indexed: its average for weeks 1 to 17 = 100. Axis from 0. Vertical line at week 18: "Help centre opened". End labels: "Billing −30 %", "13 other areas −5 % to −28 %". Beside it, all 14 changes as sorted bars with ticket counts.

**Title:** "Billing tickets fell 30 % after the help centre opened; all other areas fell too, by 5 to 28 %"

**Tell the requester:** I would not use "cut … by 30 %". Every area fell, one by 28 %; season or an earlier trend may explain much of it. Proof needs a comparison group without the help centre.

## T8
**Show:** horizontal bars, sorted from most to least:

| Shop | Units |
|---|---|
| Shop 3 | 180 |
| Shop 5 | 140 |
| Shop 1 | 120 |
| Shop 2 | 95 |
| Shop 4 | 60 |

**Scale:** from 0 to 180; no gridlines or axis numbers.
**Colour:** one colour for all bars; no legend.
**Labels:** shop name on the left, value at the bar's end.

**Title:** "Shop 3 sold the most last month: 180 units, three times as many as Shop 4"
**Line below:** "Units sold, [month, year]; total 595. Source: [system, date]"

**Tell the requester:** replace the numbers with the real shop names; I numbered them in the order given. One month shows no trend.
