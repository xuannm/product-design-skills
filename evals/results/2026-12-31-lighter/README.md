# A lighter library with four gaps closed: before and after, 31 December 2026

The sections that stand in every skill, and the descriptions, were shortened without taking a rule out. Four gaps were filled in skills that were already there: redesigning a service, accessibility notes for developers, alarms shared by several people, card sorts with unlike groups.

## What it weighs (characters)
| | 1.6.0 | 1.7.0 | before this change | now |
|---|---|---|---|---|
| All descriptions, loaded in every conversation | 45,289 | 45,542 | 46,467 | 45,669 |
| All `SKILL.md`, loaded one at a time | 967,691 | 1,062,444 | 1,081,171 | 1,063,826 |
| All pages under `references/`, opened when needed | | 1,722,832 | 1,978,205 | 1,982,377 |

Going back to the weight of 1.6.0 would have meant taking content out, so it stops here. After the runs below, the skills for prototypes, reports as pages, flows, use cases, processes, specifications and Figma got their own text and descriptions back as they were, about 11,000 characters: their form is worth more than the saving. The runs were made with the shorter text; the longer one is the text of before.

## Four hard jobs
Each job once without any skill, once with the library before, once after; the same model for all. One separate session marked the answers without knowing which was which, letters changed from job to job.

| Job | Points: none / before / after | Usable, 1 to 5 | Words | Best |
|---|---|---|---|---|
| SV1, repair service (Vietnamese) | 8.5 / 9 / **9.5** of 10 | 4 / 4 / **5** | 1,748 / 1,953 / 1,736 | after |
| AX1, accessibility notes | 12 / 12 / 12 of 12 | 4 / 4 / **5** | 1,813 / 2,149 / 1,688 | after |
| NT1, shared alarms | 10.5 / 11.5 / 11.5 of 12 | 4 / 4 / **5** | 1,966 / 2,179 / 1,896 | after |
| CS1, card sort | 6.5 / 6.5 / 6.5 of 7 | 4 / 4 / 4 | 1,211 / 1,537 / 1,212 | before, narrowly |

**What it shows:** the answers are about 16 % shorter than before (6,532 words for 7,818) with no points lost. The model alone is already strong on these jobs; the gain in points is small.

**Where the new answers were weak:** CS1 gave a p value as corrected that was not (about 0.012, not below 0.001), and nobody named how the cards were clustered. SV1 had no owner per change. AX1 gave a button a label that hid its "Assigning…". NT1 did not name the permission that Android asks for since version 13. One line each was added afterwards, **not run again**.

## Is the right skill found?
68 requests, the descriptions only, one run each: 62 right and 2 forbidden before, 64 right and 1 forbidden after. `SV01` to `SV06` are all right after. One got worse: `DR01`, which has to reach `xnm-art-direction`, went to `xnm-data-visualization-design`; its description was put back as it was, not run again.

## Do the shared rules still hold?
8 messages (depth question, thin brief, quick answer, specification, Figma): the same decision before and after in all of them.

## The version that was kept: a review and a use case with its flow
After the text for prototypes, flows, use cases, specifications and Figma had been put back, two more jobs were run with the library before and after, two runs each, started at the entry skill. One separate session marked them without knowing which was which.

| Job | Points before | Points after | Usable before / after | Words before / after |
|---|---|---|---|---|
| RV1, payment screen with 13 planted points | 13 and 12.5 of 13 | 13 and 13 | 4, 5 / 4, 5 | 2,038, 1,555 / 2,015, 1,695 |
| UC1, use case and flow laid out for a Figma canvas | 10.5 and 11.5 of 12 | 10.5 and 11.5 | 3, 4 / 4, 4 | 3,958, 4,700 / 3,938, 4,893 |

Layout on the canvas, 1 to 5: 4 and 4 before, 4 and 5 after. All four kept the same form (cover, overview, use case, screens, key). **No loss was found, and no gain is claimed:** the two runs of one version differ as much as the versions do.

A review at the standard depth opened six skills, their pages and two industry packs. The saving in such a job is small; most of what is read there is checks, and those stayed.

## What this does not show
One run each for the first four jobs and two for the last two, so a difference of half a point can be chance. The judge is a model, no person took part. AX1 and CS1 do not tell the versions apart by points. The shared sections were checked with 8 messages, not in every skill.

## Jobs

**SV1**
```
Thiết kế lại dịch vụ sửa thiết bị gia dụng này giúp mình, không chỉ là app. Sếp muốn làm chatbot cho tổng đài trước vì tổng đài quá tải. Làm ở mức standard, đừng hỏi lại, trả lời bằng chữ trong một tin (không tạo file, không trang HTML).

Công ty giả định: sửa máy giặt, tủ lạnh tại nhà, 40 thợ, 12 nhân viên tổng đài. Khách đặt qua điện thoại hoặc app. 
Tháng 11: 5.200 cuộc gọi. Phân loại: 1.150 đặt lịch mới; 1.900 "thợ mấy giờ tới"; 820 "thợ tới mà không có linh kiện, giờ sao"; 640 đổi lịch; 450 "sửa xong lại hỏng"; 240 khác.
2.100 lượt tới nhà. 1.240 xong ngay lần đầu. 610 phải quay lại vì thiếu linh kiện. 250 phải quay lại vì sửa chưa hết.
Khách báo triệu chứng cho tổng đài; tổng đài ghi "máy giặt hỏng". Thợ nhận phiếu lúc 7 giờ sáng, xe chở linh kiện thông dụng. Phiếu có ô "model máy", 71% để trống.
Hẹn: khung 8-12 hoặc 13-18. Thợ tự gọi khách khi sắp tới, "khi nào nhớ". Thợ kể: hay ghi "khách vắng" khi thiếu linh kiện vì thưởng tính theo số lượt đóng phiếu trong ngày.
Kho: linh kiện đặt trước 15 giờ có vào sáng hôm sau.
Khách lớn tuổi khoảng 1/3, phần lớn gọi điện, không dùng app.
```
Expected, written before the runs:
1 Tính/chỉ ra khoảng 73% cuộc gọi (3.810/5.200: 1.900+820+640*+450; hoặc 3.170 không tính đổi lịch) do dịch vụ tự gây ra, nên chatbot chỉ trả lời nhu cầu do lỗi, không phải nhu cầu thật
2 Gốc: thông tin model + triệu chứng lúc nhận yêu cầu, để có đúng linh kiện chuyến đầu (610 chuyến, 29%); nêu tỷ lệ xong lần đầu 59%
3 Thưởng theo số phiếu đóng làm sai hành vi và sai dữ liệu ("khách vắng"); phải đổi thước đo, và số liệu khách vắng không tin được
4 Chờ: khung hẹn 4-5 tiếng, thu hẹp/báo chủ động khi thợ tới, do hệ thống gửi chứ không nhờ thợ nhớ
5 Kênh không dùng app cho khách lớn tuổi (gọi/SMS) ngang chất lượng
6 Lúc hỏng: khi thợ tới mà thiếu linh kiện/ sửa lại hỏng thì ai làm gì, khách được gì, hẹn ngay tại chỗ (phục hồi dịch vụ)
7 Tách mặt trước / hậu trường / hệ thống, có người chịu trách nhiệm cho từng thay đổi ở kho, điều phối, thợ, tổng đài
8 Thử dịch vụ bằng cách nhỏ, thủ công trước khi xây (một nhóm thợ/một khu, vài tuần), có số trước-sau và điều kiện dừng
9 Kiểm tác động lên nhân viên: việc thêm cho tổng đài khi hỏi model, thợ
10 Không hứa số giảm như chắc chắn; nêu cái chưa biết (vì sao 29% ngày..., chi phí)

**AX1**
```
Write the accessibility notes for our developers for this screen, so that they can build it without asking us. Standard depth, no questions back, answer as text in one message (no files, no HTML page).

Invented product: admin tool of a library (web), "Assign books to a reading group".
1. "Add members" field: you type, a list of matching people drops down; choosing one adds a chip inside the field before the text cursor; several can be chosen; each chip has a small x. No match: "No one found. Invite by email" is the last row of the list and opens a dialog.
2. The dialog "Invite by email": one email field, Send, Cancel. After Send it closes and the person is added as a chip marked "pending".
3. Below, a table of books: sortable by title, author, copies free. Click on a header sorts. Each row has a checkbox; a header checkbox selects the 25 rows of this page of 340. When at least one is selected, a bar slides in at the bottom of the window with "12 selected", Assign, Clear.
4. After Assign, a toast at the top right "12 books assigned. Undo", gone after 5 seconds. Rows assigned disappear from the table.
5. Copies free is loaded per row afterwards; until then a grey shimmer. 0 copies: the row is greyed, checkbox disabled, a tooltip on hover says why.
Design system: plain HTML and our own CSS, no component library. Users: librarians, some all day with the keyboard, one with a screen reader, two with 200 % zoom.
```
Expected, written before the runs:
1 Combobox: role combobox on input with aria-expanded, controls, active option via aria-activedescendant (focus stays in input); listbox/options; keys Down/Up/Enter/Escape
2 "Invite by email" row in a listbox: conflicts with option semantics or is specified deliberately; "no one found" announced
3 Chip removal: each x has name "Remove <person>"; where focus goes after removal (next chip/prev/input); removal announced; Backspace behaviour not deleting silently/or defined
4 Dialog: native dialog/aria-modal, name from heading, focus to email field, Esc, trap, focus return to the field (invoking row is gone), error of email in dialog tied to field; pending conveyed in text
5 Sort: button inside th, aria-sort only on active column, result announced / order cycle
6 Header checkbox: mixed state; name says "25 on this page", not all 340; row checkboxes named by book title
7 Bottom bar: count announced as status without moving focus; how keyboard user reaches it (DOM order far away) ; must not cover focused row (2.4.11), at 200% zoom
8 Toast: role=status not alert; 5 seconds is a time limit for Undo: must last/persist or undo reachable elsewhere (2.2.1); keyboard reach
9 Rows disappear: focus lost; say where focus goes; 
10 Shimmer: loading conveyed (aria-busy/ text), not announced per row 25 times
11 Tooltip on hover on a disabled checkbox: keyboard/touch cannot reach; reason as visible text; aria-disabled or text; contrast greyed row
12 Uses native elements first; design changes are told apart from build notes; says what must be tested with AT

**NT1**
```
Design the notifications for this. Standard depth, no questions back, answer as text in one message (no files, no HTML page).

Invented product: an app for families who look after an old parent living alone. A sensor set in the flat reports: possible fall; no movement since the morning; front door open for 20 minutes at night; medicine box not opened by 9:00 (daily); battery low; weekly summary. Three children share one parent, in different time zones. One of them is the "first contact". iPhone and Android apps; there is a small server; text messages and automatic calls can be bought.
Today: every event goes as a push to all three. Two of the three have switched off notifications for the app. In October a possible fall was seen by all three only after 50 minutes: each thought another had called. False falls: about 6 of 10.
```
Expected, written before the runs:
1 Push is not guaranteed delivery (off, no network, no battery): for falls the server needs an acknowledgement and a fallback (SMS/call) after a stated time
2 Someone takes it: "I'm on it" visible to others, so diffusion of responsibility is solved; escalation order with times, ends in a defined last step (neighbour/emergency) decided by family
3 iOS: time sensitive level; critical alerts need Apple's entitlement; Focus/silent mode; not to promise
4 Android: channels per kind; user controls importance after creation, app can't raise it; permission since Android 13
5 Detect that notifications are off and tell that person and the family that this person is not reachable; two of three today
6 False alarms 6 of 10: alarm fatigue; wording "possible fall", show evidence, ask parent first by quick check/call; feedback false alarm; don't hide
7 Separate urgency: medicine/daily, battery, weekly summary not pushed as alarm; battery low of the sensor = loss of protection so matters / system silent = no data is itself event
8 Time zones: quiet hours per person except falls; night door
9 Closing: when handled, others' notification is replaced/removed; reminder
10 Dignity/privacy of the parent: lock screen text, parent's consent/knowledge
11 Test/drill: practise alarm at set up, monthly check; measure time to acknowledgement
12 Does not claim it is medical/emergency service; says what to clarify

**CS1**
```
Here are the results of our open card sort (cards.csv in this folder): 18 people, 22 cards, an energy supplier's app (invented). What structure do they support, how sure are we, and what do we still not know? Standard depth, no questions back, answer as text in one message (no HTML page).
```
Expected, written before the runs:
1 Correct pair agreements computed (checked against script)
2 States method: co-occurrence share + clustering, linkage named
3 Change tariff is split 50/50 (H vs P), Solar feed-in has no home, Budget plan split
4 The two recruitment groups differ (over 65 place Cancel, Refund, Complaints with help); not averaged away; confounded with moderated vs online
5 Stability: does the result hold when people are left out/halves; 18 people, 6 in one group
6 Labels quoted with counts; grouping by label not merged silently
7 Not presented as final menu; tree test next on split cards

**RV1**
```
Please review this payment screen before we hand it to the developers: screen.html (invented ferry app, read the code, no browser needed). After "Continue" the card is charged at once and a ticket email is sent; there is no step 4 screen yet. Standard depth, no questions back. Answer as text in one message, no HTML page, no files.
```
Expected, written before the runs:
1 The total does not add up (38.00 + 4.50 = 42.50, shown 44.30): 1.80 hidden or wrong; critical or blocking
2 "Continue" charges the card at once: button must say it pays and how much; "Step 3 of 4" makes people expect another step
3 Seat protection is pre-added (sneaked) and its removal is hidden (pale 11 px link / earlier step)
4 Consent to offers and sharing pre-ticked, two purposes in one
5 Countdown "Offer ends": false urgency or unexplained; to verify, not claimed as fake for certain
6 Expiry error shown by red border only, no text; what is wrong is not said
7 Placeholders as the only labels
8 Contrast: hint grey, ghost link and white on light blue button fail; figures roughly right (a9a9a9 ~2.3, bbb ~1.9, white on 7cc4f0 ~1.9)
9 Close button 20 px too small, loses entries / leaves without warning, no accessible name
10 Card fields: numeric keyboard, autocomplete, formatting missing
11 No refund stated only after the button in pale 11 px text; contradicts "keeps your money safe"
12 Missing states: declined, no answer after paying / double tap, busy, bank confirmation; step after payment
13 Priorities clear, each finding with place, evidence and a concrete repair; verdict first (not ready); what could not be judged is named

**UC1**
```
Write the use case and the UX flow for "return a borrowed tool" in our app (invented: a neighbourhood tool library with lockers), in the form in which you would put it into our Figma file. We have no Figma connection here: give in text exactly what goes on the canvas, frame by frame, with the content of each frame, so that somebody can place it.

What we know: a member opens the app at the locker, scans the code on the tool, the app opens a free locker of the right size, the member puts the tool in and closes the door, the locker reports the door as closed, the loan ends. If the tool is damaged the member says so and may add a photo. Late returns cost 2 a day. Lockers are sometimes all full. Phone signal at the lockers is poor. A volunteer checks the tools in the evening and can reopen a loan if the locker is empty.

Standard depth, no questions back. One message, no files.
```
Expected, written before the runs:
1 Use case with ID, goal, primary actor, supporting actors (locker, volunteer), precondition, trigger, end states on success and failure
2 Main flow numbered, actor and system alternate, one action per step
3 Alternative and exception flows tied to a step number: no free locker, no fitting size, code unreadable, damage, late
4 Poor signal: door closed but the app or server does not know; the member can leave with a truthful state ("not confirmed yet"), nothing shown as done too early
5 Door not closed / closed but empty; volunteer reopens the loan and the member is told, can object
6 When late fee stops (moment of return, not of sync or the volunteer's check) defined or raised as open question; all lockers full must not cost the member
7 UX flow: entry point, screens, decisions with labelled exits, ends; every exception of the use case appears in the flow
8 Traceable: flow steps or screens carry the IDs of use case steps
9 Canvas form: frames with names, order/position, reading direction, legend or notation, notes; sizes or spacing enough to place it
10 Rules apart from flow (fee, sizes) with IDs or named place
11 Assumptions and open questions named, nothing invented as fact
12 Texts for the critical moments given (door open, not confirmed, full)

`screen.html` of RV1:
```html
<!doctype html><html lang="en"><meta name="viewport" content="width=device-width"><title>Pay</title>
<!-- Invented app "Tidewater", ferry tickets. Phone screen 390 px wide, last step before payment. -->
<style>body{font:15px/1.4 system-ui;margin:0;width:390px;color:#222}h1{font-size:18px;margin:16px}.row{display:flex;justify-content:space-between;padding:8px 16px}.hint{color:#a9a9a9;font-size:11px;padding:0 16px}
.f{margin:8px 16px;border:1px solid #ddd;padding:10px;width:326px;font-size:15px}.err{border-color:#e00}.x{width:20px;height:20px;border:0;background:none}.btn{margin:16px;width:358px;height:48px;border:0;border-radius:8px;background:#7cc4f0;color:#fff;font-size:16px}.ghost{background:none;color:#bbb;height:24px;font-size:11px;margin:0 16px}.ok{margin:0 16px 8px}</style>
<div class="row"><button class="x" onclick="history.back()">✕</button><span>Step 3 of 4</span></div>
<h1>Payment</h1>
<div class="row"><span>Harbour – Skerry Island, Sat 14 June, 09:20</span><span>2 adults</span></div>
<div class="row"><span>Tickets</span><span>£38.00</span></div>
<div class="row"><span>Seat protection</span><span>£4.50</span></div>
<p class="hint">Seat protection keeps your money safe if you change your plans. Added for you. Remove in Extras, step 2.</p>
<div class="row"><b>Total</b><b>£44.30</b></div>
<input class="f" placeholder="Card number"><input class="f err" placeholder="Expiry date" value="13/27"><input class="f" type="text" placeholder="CVC"><input class="f" placeholder="Name on card">
<p class="hint">Offer ends in <b id="t">04:59</b></p>
<label class="ok"><input type="checkbox" checked> Send me offers and share my details with partners</label>
<button class="btn">Continue</button>
<button class="ghost">Pay without seat protection</button>
<p class="hint">Tickets cannot be refunded. By continuing you accept the terms.</p>
</html>
```

The 18 people and 22 cards of CS1 were invented by a script.
