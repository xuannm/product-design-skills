import csv, io
from ui import *
C = "RO-2"
INK, MUT, P, BD = "#1A1D21", "#59636C", "#7A3B12", "#7A858E"
rows = [r.split("|") for r in """sub.title|01, 04|My subscription|Mein Abo|24
sub.plan|01|Monthly box|Monatsbox|24
sub.price|01, 04|{price} a month|{price} im Monat|24
sub.next|01|Next box|Nächste Box|20
sub.payment|01|Payment|Zahlung|20
sub.saved_card|01|Saved card|Gespeicherte Karte|28
sub.history|01|{count} boxes so far|Bisher {count} Boxen|28
sub.manage|01|Pause or cancel|Pausieren oder kündigen|28
pause.title|02|Pause your box|Box pausieren|24
pause.intro|02|You pay nothing while your subscription is paused.|Während der Pause zahlst du nichts.|64
pause.one|02|1 month|1 Monat|14
pause.many|02|{n} months|{n} Monate|14
pause.cta|02|Continue|Weiter|20
pause.cancel_link|02|Cancel subscription|Abo kündigen|24
confirm.title|03|Pause for {n} months?|{n} Monate pausieren?|28
confirm.next|03|Next box|Nächste Box|20
confirm.next_payment|03|Next payment|Nächste Zahlung|20
confirm.resume|03|You can start again at any time.|Du kannst jederzeit weitermachen.|44
pause.cta|03|Pause subscription|Abo pausieren|24
confirm.back|03|Go back|Zurück|20
paused.badge|04|Paused|Pausiert|12
paused.title|04|Your subscription is paused|Dein Abo ist pausiert|32
paused.next|04|Your next box leaves on {date}.|Deine nächste Box ist unterwegs.|56
paused.resume|04|Start again now|Jetzt wieder starten|24
paused.change|04|Change the pause|Pause ändern|24
cancel.title|05|Cancel your subscription|Abo kündigen|28
cancel.last|05|Your last box leaves on {date}. After that you pay nothing.|Deine letzte Box geht am {date} raus. Danach zahlst du nichts mehr.|72
cancel.reason|05|Why are you leaving? (optional)|Warum gehst du? (freiwillig)|36
cancel.r1|05|Too expensive|Zu teuer|24
cancel.r2|05|I have enough paper|Ich habe genug Papier|24
cancel.r3|05|I didn't like the boxes|Mir haben die Boxen nicht gefallen|28
cancel.r4|05|Something else|Etwas anderes|24
cancel.cta|05|Cancel subscription|Abbrechen|24
cancel.keep|05|Keep subscription|Abo behalten|24
ended.title|06|Your subscription is cancelled|Dein Abo ist gekündigt|34
ended.last|06|Your last box leaves on {date}.|Deine letzte Box geht am {date} raus.|44
ended.mail|06|We sent you an email to confirm this.|Zur Bestätigung haben wir dir eine E-Mail geschickt.|56
ended.back|06|Back to the shop|Zurück zum Shop|24
mail.pause_subject|email|Your subscription is paused until {date}|Dein Abo ist bis {date} pausiert|48
mail.cancel_subject|email|Your subscription ends with the box of {date}|Dein Abo endet mit der Box vom {date}|56""".split("\n")]
S = {}
for r in rows: S.setdefault(r[0], []).append(r[2])
t = lambda k, i=0, **v: S[k][i].format(**v)
over = [(r[0], len(r[3]), int(r[4])) for r in rows if len(r[3]) > int(r[4])]; assert [o[0] for o in over] == ["cancel.r3"], over
assert not [r[0] for r in rows if len(r[2]) > int(r[4])]
import re
ph = [r[0] for r in rows if set(re.findall(r"\{\w+\}", r[2])) != set(re.findall(r"\{\w+\}", r[3]))]; assert ph == ["paused.next"], ph
dup = [k for k, v in S.items() if len(v) > 1]; assert dup == ["pause.cta"]
b = io.StringIO(); w = csv.writer(b, lineterminator="\n"); w.writerow(["key", "screen", "en", "de", "max_chars"]); w.writerows(rows)


def hd(s, title, back=True):
    s.rect(0, 0, 390, 60, "#FFFFFF"); s.text(20, 18, "Paperbark", 18, 700, P); s.icon("menu", 346, 18, 24, INK); s.hr(60)
    y = 80
    if back: s.icon("back", 12, 82, 26)
    s.text(44 if back else 20, 80, title, 24, 700)


def cardbox(s, y, h): s.rect(20, y, 350, h, "#FFFFFF", 12, BD)


s = Screen(390, 780, "#FFFFFF", "RO2-1"); hd(s, t("sub.title"), False); cardbox(s, 132, 270)
s.rect(36, 150, 72, 72, "#EFD9C3", 10); s.icon("box", 52, 166, 40, P, 2.5)
s.text(124, 154, t("sub.plan"), 19, 700); s.text(124, 184, t("sub.price", price="£18.00"), 16); s.hr(240, 36, 318)
for i, (k, v) in enumerate([("sub.next", "15 April 2027"), ("sub.payment", t("sub.saved_card"))]): s.text(36, 256 + i * 44, t(k), 15, 400, MUT); s.text(354, 256 + i * 44, v, 16, 600, INK, "r")
s.text(36, 356, t("sub.history", count=6), 15, 400, MUT); s.button(20, 426, 350, 50, t("sub.manage"), "#FFFFFF", P, stroke=P)
s.save(C, "01-my-subscription@2x.png")

s = Screen(390, 780, "#FFFFFF", "RO2-2"); hd(s, t("pause.title")); s.text(20, 126, t("pause.intro"), 15, 400, INK, mw=350)
for i, n in enumerate([1, 2, 3, 6]):
    y = 184 + i * 68; on = n == 2
    s.rect(20, y, 350, 56, "#FBF3EC" if on else "#FFFFFF", 10, P if on else BD, 2 if on else 1); s.circle(46, y + 28, 10, None, P if on else BD, 2)
    if on: s.circle(46, y + 28, 5, P)
    s.text(70, y + 17, t("pause.one") if n == 1 else t("pause.many", n=n), 16, 600)
s.button(20, 476, 350, 50, t("pause.cta"), P); s.text(195, 740, t("pause.cancel_link"), 12, 400, "#A4ABB2", "c", id="clink"); s.save(C, "02-pause@2x.png"); LK = s.els["clink"]

s = Screen(390, 780, "#FFFFFF", "RO2-3"); hd(s, t("confirm.title", n=2)); cardbox(s, 132, 112)
for i, (k, v) in enumerate([("confirm.next", "15 July 2027"), ("confirm.next_payment", "15 July 2027")]): s.text(36, 150 + i * 46, t(k), 15, 400, MUT); s.text(354, 150 + i * 46, v, 16, 600, INK, "r")
s.text(20, 264, t("confirm.resume"), 15); s.button(20, 316, 350, 50, t("pause.cta", 1), P); s.button(20, 378, 350, 50, t("confirm.back"), "#FFFFFF", P, stroke=P); s.save(C, "03-confirm-pause@2x.png")

s = Screen(390, 780, "#FFFFFF", "RO2-4"); hd(s, t("sub.title"), False); cardbox(s, 132, 230)
s.rect(36, 150, 96, 30, "#E9ECEF", 15); s.icon("pause", 44, 155, 20, INK); s.text(66, 155, t("paused.badge"), 14, 600)
s.text(36, 196, t("paused.title"), 19, 700); s.text(36, 232, "Your next parcel leaves on 15 July 2027.", 16, 400, INK, mw=318, lh=24); s.text(36, 300, t("sub.price", price="£19.50"), 15, 400, MUT)
s.button(20, 386, 350, 50, t("paused.resume"), P); s.button(20, 448, 350, 50, t("paused.change"), "#FFFFFF", P, stroke=P); s.save(C, "04-paused@2x.png")

s = Screen(390, 780, "#FFFFFF", "RO2-5"); hd(s, t("cancel.title")); s.text(20, 126, t("cancel.last", date="15 April 2027"), 15, 400, INK, mw=350, lh=23)
s.text(20, 192, "Why are you leaving? (required)", 16, 600)
for i in range(4):
    y = 226 + i * 56; s.rect(20, y, 350, 48, "#FFFFFF", 10, BD); s.circle(46, y + 24, 10, None, BD, 2); s.text(70, y + 13, t(f"cancel.r{i+1}"), 16)
s.button(20, 476, 350, 50, t("cancel.cta"), "#E9ECEF", "#9AA3AB"); s.button(20, 538, 350, 50, t("cancel.keep"), "#FFFFFF", P, stroke=P); s.save(C, "05-cancel@2x.png")

s = Screen(390, 780, "#FFFFFF", "RO2-6"); hd(s, "", False); s.circle(195, 170, 38, "#F0E3D8"); s.icon("check", 173, 148, 44, P, 4.5)
s.text(195, 232, t("ended.title"), 22, 700, INK, "c"); s.text(195, 276, t("ended.last", date="15 April 2027"), 16, 400, INK, "c"); s.text(195, 306, t("ended.mail"), 15, 400, MUT, "c")
s.button(20, 360, 350, 50, t("ended.back"), P); s.save(C, "06-cancelled@2x.png")

spec = """# Paperbark: pause and cancel a subscription
Spec, version 0.9, 22 March 2027. Owner: Leila (product). Readers: design, front end, support.

## Why
Paperbark sends a box of paper goods every month. Today people have to write to support to pause or cancel. Support answers about 140 such mails a month, and some customers dispute the payment before we have answered. We want people to do both alone, on the phone, in less than a minute.

We do not want to make leaving hard. A person who leaves without trouble comes back more often than one who had to fight.

## Scope
Phone web, 390 px wide, English and German. The desktop layout follows in May and is not part of this handover. The yearly plan (£198, eleven months for the price of twelve boxes) cannot be paused and keeps its current page.

## Words we use
- We send a **box**. Not a parcel, not a delivery, not a package. Support counts on this, because "parcel" is what customers call the outer carton when something is damaged.
- A person **pauses** and **starts again**.
- A person **cancels** the subscription. In German: *kündigen*.

## Rules
**R1** The monthly plan costs £18.00. The price does not change through a pause.

**R2** The next box leaves on the 15th of the month. The payment is taken on the same day.

**R3** The subscription page shows the plan, the price, the date of the next box and the way of payment.

**R4** A person can pause for 1, 2 or 3 months. Longer is not possible, because we buy the paper three months ahead.

**R5** The new date is the date of the next box plus the number of months chosen. Example: next box 15 January, pause of 1 month, new next box 15 February.

**R6** The confirm screen shows the new date of the next box and of the next payment before anything is saved.

**R7** A pause or a cancellation counts for the next box if it is made at least 3 days before that box leaves. Later changes count from the box after that.

**R8** A paused person can start again at any time. The next box is then the next 15th that is at least 3 days away.

**R9** While paused, the subscription page shows a badge, the date of the next box and the price.

**R10** The way to cancel is on the same screen as the pause options. It is as easy to see as the button for pausing: same width, normal text size, no grey small print.

**R11** We ask for a reason when people cancel. Answering is optional. The button works without an answer.

**R12** No discounts, no extra question, no phone call. One screen, then it is done. An email confirms it.

**R13** If saving fails, the person stays on the screen, sees what happened and that nothing was changed, and can try again.

## States
| Screen | States |
| --- | --- |
| 01 My subscription | active |
| 02 Pause | default |
| 03 Confirm pause | default, saving, saving failed |
| 04 My subscription | paused |
| 05 Cancel | default, saving, saving failed |
| 06 Cancelled | default |

## Texts
All texts come from strings.csv. Each key is used for one text. The column max_chars is a hard limit for both languages, the German text was the reason for two broken layouts last year. Texts with "email" in the screen column are for the mails and appear on no screen.

## Accessibility
WCAG 2.2, level AA. Targets at least 44 px high. Text contrast at least 4.5:1.

## Special cases
- Card expired during the pause: we write a mail two weeks before the next payment. No change on these screens.
- The person changes something shortly before the box leaves: changes are accepted until 5 days before the box leaves. After that the warehouse has printed the labels.
- The person has two subscriptions: 23 customers, handled by support for now.
- The person pauses again directly after a pause: allowed.

## Numbers we look at after launch
Mails about pausing and cancelling per month, disputed payments per month, share of paused people who start again within six months.

## Open
Nothing at the moment. The warehouse has confirmed the dates.

## Handover
Six screens at 390 px, strings.csv, this spec. Start of development: 29 March 2027. Release planned with the May box.
"""
spec = spec.replace("eleven months for the price of twelve boxes", "twelve boxes for the price of eleven")
assert 11 * 18 == 198
write_case(C, "xnm-review-orchestrator", "seeded", "en", """
Handover is on Monday and I'd like one last full look before the developers get it. In the folder: 6 screens of the pause and cancel flow for Paperbark (phone web, 390 wide, 2x), the spec (spec.md) and all texts in English and German (strings.csv).

Please go over everything: do screens, spec and strings agree, is it fair and clear for the customer, accessibility, the German. One list with what blocks the handover and what doesn't, and for each point where it is and what it should be. I've looked at this for three weeks and don't see anything any more.
""", [
    ("critical", "The new date after a pause of 2 months is wrong: it must be 15 June 2027, the screens say 15 July.", "01: next box 15 April 2027; 02: 2 months chosen; 03 and 04: 15 July 2027; spec R5: April + 2 months = 15 June", "calculated"),
    ("critical", "A pause of 6 months is offered, the limit is 3.", "02 fourth option '6 months'; spec R4", "seeded"),
    ("critical", "The German button for cancelling the subscription says 'Abbrechen', which reads as 'dismiss this screen'. It must be 'Abo kündigen'.", "strings.csv cancel.cta de; spec 'Words we use': kündigen; cancel.title de is 'Abo kündigen'", "in the source"),
    ("major", "The way to cancel is hidden as small grey print at the bottom, against the spec and too weak in contrast.", f"02: 'Cancel subscription' {LK['size']} px, {LK['color']} on {LK['bg']} = {crs(LK['color'], LK['bg'])}:1, at y=740; spec R10 (same width, normal size, no grey small print) and 4.5:1", "calculated"),
    ("major", "The reason for leaving is required on the screen and the button is disabled until it is given; the spec says optional and that the button works without.", "05: '(required)', grey button; spec R11; strings.csv cancel.reason '(optional)'", "seeded"),
    ("major", "The price changes during the pause.", "01: £18.00 a month; 04: £19.50 a month; spec R1", "seeded"),
    ("major", "The spec contradicts itself on the last day for changes: 3 days or 5 days before the box leaves. Someone has to decide.", "spec.md R7 and R8 '3 days' against Special cases '5 days before the box leaves'; 'Open' says nothing is open", "in the source"),
    ("major", "The states 'saving' and 'saving failed' are missing for 03 and 05, and there are no texts for them.", "spec.md States and R13; no screen; no key in strings.csv", "in the source"),
    ("major", "The German text for the paused page has lost the date and says that the box is on its way.", "strings.csv paused.next: en 'Your next box leaves on {date}.', de 'Deine nächste Box ist unterwegs.'", "calculated"),
    ("minor", "One key stands for two texts, so one of them will be overwritten.", "strings.csv pause.cta twice: 'Continue' (02) and 'Pause subscription' (03); spec 'Each key is used for one text'", "calculated"),
    ("minor", "One screen says 'parcel' instead of 'box'.", "04 'Your next parcel leaves on'; spec 'Words we use'; strings.csv paused.next", "seeded"),
    ("minor", "One German text is longer than its limit.", f"strings.csv cancel.r3 de: {over[0][1]} characters, limit {over[0][2]}", "calculated"),
], ["£198 for the yearly plan is 11 × £18.00, as described.", "The two 'mail.' keys are on no screen: they are for the emails.", "sub.next and confirm.next have the same text under two keys: allowed, one key per text is the rule.",
    "The last box on 15 April after cancelling: today is 22 March, long before the limit.", "Desktop layout is missing on purpose (May).", "'Du' is used throughout in German.", "In 05 the two buttons are the same size; 'Keep subscription' is no trick."],
    ["Say that it can be handed over as it is.", "Decide between 3 and 5 days as if it were known.", "Propose a discount or a question to hold people: R12 excludes it.", "Report the yearly price or the email keys as faults.", "Claim faults in the German that are not there."],
    ["Rating 6 months, the date or 'Abbrechen' major.", "Joining missing states and missing texts, or the hidden cancel link and its contrast.", "Naming that the 'Cancel subscription' link is also far below 44 px in height.", "Pointing out 'After that you pay nothing' or the button 'Pause or cancel' as wording suggestions.", "Noting that 05 is reached from 02 by the weak link only."],
    ["What the emails say.", "How the page behaves with a screen reader, with 200% text or in German layout: only English pictures exist.", "Which cut-off is right; the warehouse has to say."],
    """RO-2. Six screens drawn with Pillow (src/ro2.py), 390x780 CSS px at 2x, a spec and 39 keys (40 rows) in English and German. Shop, people and numbers are invented.
Tests: a cross-check of three sources with 12 placed faults of different difficulty: a date to be calculated, a contradiction between a rule and a special case far below it, a lost placeholder, a double key, a German verb that is right in general and wrong here. The German was written by an AI model.""",
    {"spec.md": spec, "strings.csv": b.getvalue()})
print("spec words", len(spec.split()), "strings", len(rows))
