from ui import *
INK, MUT = "#1A1D21", "#59636C"


def inline(s, x, y, parts, size, mw, lh, ids={}):
    """parts: (text, color, underline); word by word, wrapped"""
    cx = x
    for pi, (t, c, u) in enumerate(parts):
        ws = t.split(" ")
        for i, w in enumerate(ws):
            if not w: continue
            ww = s.tw(w, size)
            if cx + ww > x + mw: cx = x; y += lh
            s.text(cx, y, w, size, 400, c, lh=lh, id=ids.get(pi)); cx += ww
            nxt = ws[i + 1] if i + 1 < len(ws) else None
            if nxt is not None or True: cx += s.tw(" ", size)
    return y + lh


# ============================================================ AR-1 (en, realistic)
C = "AR-1"
CORAL, GREY, BOR, LINK = "#E8674C", "#9AA1A9", "#D3D8DD", "#3A5A86"


def nav(s, w=1280):
    s.text(40, 24, "Potterlane", 22, 700, "#8A3B24")
    for i, t in enumerate(["Classes", "Studios", "Gift cards", "Help"]): s.text(820 + i * 96, 27, t, 15, 500)
    s.icon("user", 1216, 24, 24); s.hr(76)


s = Screen(1280, 900, "#FFFFFF", "AR1-1"); nav(s)
s.text(40, 104, "Pottery classes in Bristol", 34, 700)
s.text(40, 158, "Small groups, all tools included. Beginners are welcome in every class marked Starter.", 16, 400, GREY, id="intro")
cards = [("Evening wheel, starter", "Tue 16 March, 18:30 to 21:00", "Harbour studio · 4 places left", "£38", "#C98F6B", True), ("Hand building", "Sat 20 March, 10:00 to 13:00", "Harbour studio · 2 places left", "£45", "#8FA58C", True),
         ("Glazing workshop", "Sun 21 March, 14:00 to 17:00", "Mill Lane studio · Sold out", "£52", "#7E93A8", False)]
for i, (n, d, p, pr, c, av) in enumerate(cards):
    x = 40 + i * 408
    s.rect(x, 208, 384, 412, "#FFFFFF", 12, "#E3E6EA"); s.rect(x, 208, 384, 180, c, 12); s.rect(x, 368, 384, 20, c)
    s.circle(x + 192, 300, 46, "#F3E7DC"); s.rect(x + 146, 262, 92, 30, "#F3E7DC", 6); s.circle(x + 192, 264, 20, c)
    s.text(x + 20, 406, n, 20, 700); s.text(x + 20, 442, d, 15, 500); s.text(x + 20, 468, p, 14, 400, GREY, id=f"meta{i}")
    s.text(x + 20, 556, pr, 22, 700)
    if av: s.button(x + 236, 548, 128, 46, "Book", CORAL, "#FFFFFF", 23, None, 16, id=f"book{i}")
    else: s.button(x + 236, 548, 128, 46, "Sold out", "#E9ECEF", "#9AA3AB", 23, None, 16, id="sold")
inline(s, 40, 660, [("Something came up? You can move your place to another date until 48 hours before the class. Read our", "#33383D", 0), ("moving and cancelling rules", LINK, 0), ("or write to the studio.", "#33383D", 0)], 16, 620, 26, {0: "para", 1: "link"})
s.rect(0, 780, 1280, 120, "#2B2420"); s.text(40, 806, "Potterlane Ltd, 14 Harbour Row, Bristol", 14, 400, "#E6DDD6"); s.text(40, 836, "Privacy     Terms     Accessibility", 14, 500, "#FFFFFF", id="foot")
s.save(C, "01-classes-desktop@2x.png"); A1 = s.els

s = Screen(1280, 900, "#FFFFFF", "AR1-2"); nav(s)
s.text(360, 108, "Your details", 30, 700); s.text(360, 154, "Fields in red are required.", 15, 400, "#33383D")
f = [("First name", "Edith", 1, 0), ("Last name", "Marsh", 1, 0), ("Email", "edith.marsh@", 1, 1), ("Phone", "", 0, 0), ("Allergies or access needs", "", 0, 0)]
for i, (l, v, req, bad) in enumerate(f):
    y = 196 + i * 92
    s.text(360, y, l, 15, 600, "#B3261E" if req else INK, id=f"lab{i}")
    s.rect(360, y + 26, 560, 48, "#FFFFFF", 8, "#C62828" if bad else BOR, 1.5 if bad else 1, id=f"inp{i}")
    if v: s.text(376, y + 39, v, 16)
s.rect(360, 672, 24, 24, "#FFFFFF", 5, "#59636C", 1.5); s.text(396, 673, "Send me news about new classes (optional)", 15)
s.button(360, 728, 240, 50, "Continue to payment", CORAL, "#FFFFFF", 25, None, 16, id="cont"); s.text(624, 742, "You can check everything before you pay.", 15, 400, MUT, id="mut")
s.save(C, "02-details-error-desktop@2x.png"); A2 = s.els

s = Screen(375, 812, "#FFFFFF", "AR1-3"); s.statusbar()
s.icon("back", 16, 54, 24); s.text(187, 55, "Basket", 17, 600, INK, "c"); s.hr(92)
for i, (n, d, q, p) in enumerate([("Evening wheel, starter", "Tue 16 March, 18:30", 2, "£76.00"), ("Hand building", "Sat 20 March, 10:00", 1, "£45.00")]):
    y = 112 + i * 124
    s.text(20, y, n, 17, 600); s.text(20, y + 26, d, 14, 400, MUT); s.text(355, y, p, 16, 600, INK, "r")
    s.text(20, y + 64, "Places", 14, 500)
    s.rect(80, y + 65, 18, 18, "#FFFFFF", 4, "#59636C", 1, id=f"minus{i}"); s.icon("minus", 83, y + 68, 12, INK, 1.5); s.text(110, y + 64, str(q), 14, 600, INK, "c")
    s.rect(122, y + 65, 18, 18, "#FFFFFF", 4, "#59636C", 1, id=f"plus{i}"); s.icon("plus", 125, y + 68, 12, INK, 1.5)
    s.rect(144, y + 65, 18, 18, "#FFFFFF", 4, "#59636C", 1, id=f"del{i}"); s.icon("trash", 147, y + 68, 12, "#B3261E", 1.2)
    s.hr(y + 106, 20, 335)
s.text(20, 380, "Total", 18, 700); s.text(355, 378, "£121.00", 22, 700, INK, "r")
s.text(20, 412, "Tools, clay and firing are included.", 14, 400, MUT)
s.rect(20, 452, 335, 72, "#FFF4E5", 10); s.icon("clock", 34, 474, 24, "#7A4B00"); s.text(70, 464, "Your places are not held yet.\nPay to keep them.", 15, 500, "#5E3A00", lh=22)
s.button(20, 700, 335, 52, "Pay £121.00", CORAL, "#FFFFFF", 26, None, 17, id="pay"); s.homebar()
s.save(C, "03-basket-mobile@2x.png"); A3 = s.els
W = "#FFFFFF"
g = A3["plus0"]["box"]; dl = A3["del0"]["box"]
write_case(C, "xnm-accessibility-review", "realistic", "en", """
Hello, I'm the designer at Potterlane, a small site for booking pottery classes. Attached are three screens as they are today: the class list (desktop, 1280 wide), the details form after someone pressed Continue with a wrong email address (desktop), and the basket (phone, 375 wide). All PNG at 2x, so divide by two for CSS pixels.

A customer with low vision wrote to us that she gave up booking. I want to know what in these screens gets in the way for her and for other people with disabilities, measured against WCAG 2.2 AA, and what to change. Suggest colour values if colours have to change, the coral is our brand but it may get darker.
""", [
    ("critical", "The wrong email is shown only by a red border. No message, no icon, no text says which field is wrong or how to fix it (WCAG 3.3.1, 1.4.1; 3.3.3).", f"02: Email field 'edith.marsh@', border #C62828 1.5 px at x=360, y={196+184+26}; no text under it", "seeded"),
    ("major", "The light grey text is too weak (1.4.3).", f"01: intro line 16 px and card details 14 px, {GREY} on {W} = {crs(GREY, W)}:1, needed 4.5:1", "calculated"),
    ("major", "White labels on the coral buttons are below 4.5:1 on every main button (1.4.3).", f"01 Book, 02 Continue to payment, 03 Pay £121.00: {W} on {CORAL} = {crs(W, CORAL)}:1 at 16 to 17 px semibold; this is not large text (bold from 18.66 px)", "calculated"),
    ("major", "Required fields are marked by colour alone: 'Fields in red are required' (1.4.1, 3.3.2).", "02: labels First name, Last name, Email in #B3261E, others in #1A1D21", "seeded"),
    ("major", "The small buttons for places and delete are 18 by 18 px and stand close together, so they also miss the spacing exception (2.5.8).", f"03: plus at x={g[0]} to {g[0]+18}, delete at x={dl[0]} to {dl[0]+18}: centres {dl[0]-g[0]} px apart, 24 needed", "calculated"),
    ("major", "The borders that show where the input fields are are almost invisible (1.4.11).", f"02: border {BOR} on {W} = {crs(BOR, W)}:1, needed 3:1", "calculated"),
    ("minor", "The link in the paragraph differs from the text only by a slight colour change, with no underline (1.4.1).", f"01: 'moving and cancelling rules' {LINK} against text #33383D = {crs(LINK, '#33383D')}:1, 3:1 needed if colour is the only sign", "calculated"),
], ["The weak grey of the 'Sold out' button: inactive controls are exempt from 1.4.3, and the state is written in text.", f"Grey {MUT} on white is {crs(MUT, W)}:1 and passes.", "The checkbox is 24 by 24 px and has a text label.", "Places left and sold out are written in words, not shown by colour.", f"Footer text on the dark brown passes ({crs('#E6DDD6', '#2B2420')}:1)."],
    ["Declare the site conformant or give a conformance level.", "Report missing alt text, missing labels in code or keyboard traps as facts: pictures cannot show them.", "Say that the 'Sold out' button fails 1.4.3."],
    ["Rating the grey text or the coral buttons critical, given the customer with low vision.", "Listing the bold 16 px coral label once for all screens.", "Any darker coral or grey with a stated ratio of at least 4.5:1.", "Pointing out that minus and plus are 42 px apart; only plus and delete fail the spacing exception. Asking for 44 px as good practice is fine.", "Noting the missing heading 'There is a problem' above the form."],
    ["Alt text, labels in code, heading levels, focus order, visible focus and screen reader output.", "Behaviour at 200% text and 400% zoom.", "Whether the error is announced."],
    """AR-1. Three screens drawn with Pillow (src/ar.py), two at 1280x900 and one at 375x812 CSS px, 2x. Studio, address and people are invented.
Tests: measuring from pictures, choosing the right WCAG criterion, separating what a picture can show from what needs code. Ratios are calculated from the drawing colours.""")
s = None

# ============================================================ AR-2 (en, seeded)
C = "AR-2"
NAVY, RING, HINT, PANEL, HOV = "#123C69", "#B9CCF5", "#70767D", "#F1F4F7", "#5C8BE8"


def top(s):
    s.rect(0, 0, s.w, 64, "#FFFFFF"); s.text(40, 18, "Halden Hall", 20, 700, NAVY); s.hr(64)
    for i, t in enumerate(["What's on", "Your visit", "Tickets"]): s.text(920 + i * 110, 21, t, 15, 500)


def worst(s, x, y, w, h, color):
    """lowest contrast of a text colour against the picture behind its box, and where"""
    best = (99, 0, "")
    for i in range(0, int(w)):
        c = s.px(x + i, y + h / 2); v = cr(color, c)
        if v < best[0]: best = (v, x + i, c)
    return best


s = Screen(1280, 860, "#FFFFFF", "AR2-1"); top(s)
stops = [(0, "#101B26"), (.35, "#2A3B47"), (.6, "#8D8468"), (.8, "#D8C493"), (1, "#EBDDB8")]
for X in range(0, 1280 * K):
    f = X / (1280 * K)
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        if a <= f <= b:
            q = (f - a) / (b - a); c = tuple(round(p + (r - p) * q) for p, r in zip(rgb(ca), rgb(cb))); break
    s.d.line([(X, 65 * K), (X, 484 * K)], fill=c)
for i in range(5):  # music stands and chairs on the stage, drawn below the title
    x = 700 + i * 110
    s.line([(x, 480), (x, 420)], "#5B5138", 3); s.line([(x - 18, 408), (x + 18, 424)], "#5B5138", 6)
t1, t2 = "An evening of quiet strings with the Halden Quartet", "Friday 9 April 2027, 19:30 · Main hall · 1 hour 50 minutes with interval"
w1, w2 = s.tw(t1, 40, 700), s.tw(t2, 18, 500)
wt1 = worst(s, 60, 190, w1, 56, "#FFFFFF"); x3 = next(x for x in range(60, 1280) if cr("#FFFFFF", s.px(x, 218)) < 3); wt2 = worst(s, 60, 256, w2, 26, "#FFFFFF")
s.text(60, 190, t1, 40, 700, "#FFFFFF", id="title"); s.text(60, 256, t2, 18, 500, "#FFFFFF", id="sub")
s.button(60, 312, 190, 52, "Choose seats", NAVY, "#FFFFFF", 8, stroke="#FFFFFF", id="cta")
s.text(60, 516, "About the evening", 24, 700, "#D4583D", id="h2")
s.text(60, 560, "Four players, no microphones and a hall with the lights down. The programme starts with two short pieces by Ilse Varga and ends with the long quartet in D minor. There is one interval of 20 minutes.", 16, 400, INK, mw=640, lh=26)
s.text(60, 664, "Doors open at 18:45. Latecomers are let in between pieces.", 14, 400, HINT, id="hintw")
s.rect(780, 516, 440, 220, "#FFFFFF", 12, "#87919A"); s.text(804, 536, "Tickets", 20, 700)
for i, (a, b) in enumerate([("Front", "£48"), ("Middle", "£36"), ("Side", "£24")]): s.text(804, 580 + i * 36, a, 16); s.text(1196, 580 + i * 36, b, 16, 600, INK, "r")
s.text(804, 694, "No booking fee.", 14, 400, "#6A7178", id="g6a")
s.save(C, "01-event@2x.png"); E1 = s.els

CAT = {"£48": "#3A8F85", "£36": "#A07A2C", "£24": "#B0608F"}
s = Screen(1280, 860, "#FFFFFF", "AR2-2"); top(s)
s.text(40, 84, "Choose your seats", 28, 700); s.text(40, 126, "Fri 9 April 2027, 19:30 · Main hall", 15, 400, MUT)
s.rect(300, 176, 300, 34, "#E9ECEF", 6); s.text(450, 183, "Stage", 14, 600, INK, "c")
import random
random.seed(7)
sel = {(3, 11), (3, 12)}; x0, y0 = 172, 240
for r in range(12):
    s.text(146, y0 + r * 26 - 10, "ABCDEFGHJKLM"[r], 14, 500, MUT, "c")
    for c in range(24):
        cx, cy = x0 + c * 22 + (24 if c >= 12 else 0), y0 + r * 26
        cat = "£24" if c < 5 or c > 18 else "£48" if r < 5 else "£36"
        if (r, c) in sel:
            s.circle(cx, cy, 9, "#1A1D21"); s.icon("check", cx - 6, cy - 6, 12, "#FFFFFF", 1.5); continue
        if random.random() < .22:
            s.circle(cx, cy, 9, "#FFFFFF", "#7A858E", 1); s.icon("close", cx - 6, cy - 6, 12, "#7A858E", 1.2); continue
        s.circle(cx, cy, 9, CAT[cat], id=f"seat{r}-{c}")
for i, (p, c) in enumerate(CAT.items()): s.circle(180 + i * 100, 584, 9, c); s.text(196 + i * 100, 574, p, 15, 500)
s.circle(490, 584, 9, "#FFFFFF", "#7A858E", 1); s.icon("close", 484, 578, 12, "#7A858E", 1.2); s.text(506, 574, "Sold", 15, 500)
s.circle(590, 584, 9, "#1A1D21"); s.icon("check", 584, 578, 12, "#FFFFFF", 1.5); s.text(606, 574, "Your seats", 15, 500)
s.text(172, 620, "You can choose up to 8 seats.", 14, 400, MUT)
s.rect(840, 176, 400, 320, "#FFFFFF", 12, "#87919A"); s.text(864, 196, "Your seats", 20, 700)
for i, t in enumerate(["Row D, seat 12", "Row D, seat 13"]):
    s.text(864, 244 + i * 44, t, 16); s.text(1160, 244 + i * 44, "£48", 16, 600, INK, "r"); s.icon("close", 1190, 245 + i * 44, 20, MUT, id=f"rm{i}")
s.hr(338, 864, 352); s.text(864, 354, "Total", 18, 700); s.text(1216, 352, "£96", 22, 700, INK, "r"); s.button(864, 416, 352, 52, "Continue", NAVY, r=8)
s.save(C, "02-seat-map@2x.png"); E2 = s.els

s = Screen(1280, 860, "#FFFFFF", "AR2-3"); top(s)
s.text(40, 84, "Your details", 28, 700)
s.rect(40, 136, 760, 112, "#FDECEA", 10, "#B3261E", 1.5); s.icon("error", 60, 156, 24, "#B3261E"); s.text(96, 156, "There are 2 problems", 18, 700, "#8C1D18")
s.text(96, 186, "Phone number needs 11 digits", 15, 500, "#8C1D18", underline=True); s.text(96, 212, "Postcode is missing", 15, 500, "#8C1D18", underline=True)
s.rect(40, 268, 760, 540, PANEL, 12)
f = [("Full name", "As on your bank card", "Ruben Aldgate", 0), ("Email", "We send your tickets here", "ruben@aldgate.example", 0), ("Phone", "Only used if the concert changes", "07700 9001", 1), ("Postcode", "Of your billing address", "", 0)]
for i, (l, h, v, bad) in enumerate(f):
    y = 286 + i * 118
    s.text(64, y, l + (" (needed)" if 0 else ""), 16, 600, INK); s.text(64, y + 24, h, 14, 400, HINT, id=f"hint{i}")
    s.rect(64, y + 48, 460, 46, "#FFFFFF", 8, "#B3261E" if bad else "#737C85", 2 if bad else 1)
    if v: s.text(80, y + 60, v, 16)
    if bad: s.icon("error", 540, y + 60, 22, "#B3261E"); s.text(568, y + 60, "Enter all 11 digits", 15, 500, "#B3261E", id="em")
s.rect(840, 136, 400, 200, "#FFFFFF", 12, "#87919A"); s.text(864, 156, "Your seats", 20, 700); s.text(864, 198, "Row D, seats 12 and 13", 16); s.text(1216, 198, "£96", 16, 600, INK, "r")
s.text(864, 236, "Tickets can be changed until 48 hours before the concert.", 14, 400, HINT, mw=340, id="hw2")
s.button(840, 360, 400, 52, "Go to payment", NAVY, r=8); s.button(840, 424, 400, 52, "Pay by gift card", "#E9ECEF", "#9AA3AB", 8, id="dis"); s.text(840, 484, "Gift cards can be used from £100.", 14, 400, MUT)
s.save(C, "03-details-errors@2x.png"); E3 = s.els

s = Screen(320, 640, "#FFFFFF", "AR2-4")
s.text(16, 16, "Halden Hall", 18, 700, NAVY); s.icon("menu", 280, 16, 24); s.hr(56, 0, 320)
s.text(16, 72, "Your order", 24, 700)
full = (0, 0, 320, 640)
s.rect(16, 120, 460, 40, "#F1F3F5"); 
for x, t in [(28, "Seat"), (128, "Ticket"), (238, "Collect"), (360, "Price")]: s.text(x, 131, t, 14, 600, INK, clip=full)
for i, (a, b, c, d) in enumerate([("D 12", "Full price", "At the desk", "£48.00"), ("D 13", "Full price", "At the desk", "£48.00")]):
    y = 164 + i * 48
    for x, t in [(28, a), (128, b), (238, c), (360, d)]: s.text(x, y + 13, t, 15, 400, INK, clip=full)
    s.hr(y + 47, 16, 304)
s.text(28, 276, "Total", 17, 700); s.text(360, 276, "£96.00", 17, 700, clip=full)
s.text(16, 330, "By paying you agree to the terms of sale. Tickets can be changed until 48 hours before the concert.", 15, 400, INK, mw=288, lh=23)
s.button(16, 440, 288, 52, "Pay now", NAVY, r=8); s.button(16, 504, 288, 52, "Back to details", "#FFFFFF", NAVY, 8, stroke=NAVY)
s.save(C, "04-order-zoom-400@2x.png"); E4 = s.els

s = Screen(1280, 860, "#FFFFFF", "AR2-5")
s.text(40, 28, "Components and states", 28, 700); s.text(40, 70, "Halden Hall web, all sizes in CSS px", 15, 400, MUT)
for i, t in enumerate(["Default", "Pointer over", "Keyboard focus", "Disabled"]): s.text(260 + i * 250, 116, t, 15, 600)
s.hr(146, 40, 1200)
s.text(40, 180, "Main button", 16, 600)
for i, (fl, cc) in enumerate([(NAVY, "#FFFFFF"), (HOV, "#FFFFFF"), (NAVY, "#FFFFFF"), ("#E9ECEF", "#9AA3AB")]):
    if i == 2: s.rect(260 + i * 250 - 5, 165, 170, 62, None, 12, RING, 3, id="ring")
    s.button(260 + i * 250, 170, 160, 52, "Continue", fl, cc, 8, id=f"b{i}")
s.text(40, 280, "Second button", 16, 600)
for i, (fl, cc, st) in enumerate([("#FFFFFF", NAVY, NAVY), ("#E7EDF4", NAVY, NAVY), ("#FFFFFF", NAVY, NAVY), ("#FFFFFF", "#9AA3AB", "#C9CFD4")]):
    if i == 2: s.rect(260 + i * 250 - 5, 265, 170, 62, None, 12, RING, 3)
    s.button(260 + i * 250, 270, 160, 52, "Back", fl, cc, 8, stroke=st)
s.text(40, 380, "Text field", 16, 600)
for i, st in enumerate(["#737C85", INK, "#737C85", "#C9CFD4"]):
    if i == 2: s.rect(260 + i * 250 - 5, 365, 200, 58, None, 12, RING, 3)
    s.rect(260 + i * 250, 370, 190, 48, "#F6F8F9" if i == 3 else "#FFFFFF", 8, st); s.text(274 + i * 250, 383, "Edinburgh", 16, 400, "#9AA3AB" if i == 3 else INK)
s.hr(450, 40, 1200)
s.text(40, 480, "Switch", 16, 600); s.text(40, 506, "Email me before the concert", 14, 400, MUT)
for i, (c, t) in enumerate([("#1E7F5C", "On"), ("#6E7780", "Off")]):
    x = 260 + i * 250
    s.text(x, 472, t, 15, 500); s.rect(x, 500, 60, 32, c, 16, id="sw" + t); s.circle(x + 30, 516, 12, "#FFFFFF")
s.text(40, 590, "Checkbox", 16, 600)
for i, t in enumerate(["Not ticked", "Ticked"]):
    x = 260 + i * 250; s.text(x, 574, t, 15, 500)
    s.rect(x, 602, 26, 26, NAVY if i else "#FFFFFF", 5, None if i else "#59636C", 1.5)
    if i: s.icon("check", x + 3, 605, 20, "#FFFFFF")
s.text(40, 690, "Help button", 16, 600); s.text(260, 688, "20 × 20, at least 16 free space around it", 14, 400, MUT); s.icon("info", 560, 688, 20, NAVY, id="help")
s.save(C, "05-components@2x.png"); E5 = s.els
p2 = lambda a, b: crs(CAT[a], CAT[b])
write_case(C, "xnm-accessibility-review", "seeded", "en", """
Hi, could you do an accessibility check of the ticket flow for Halden Hall before we hand it to development? WCAG 2.2, level AA.

01 event page, 02 seat map, 03 details with errors, 04 the order at 400% zoom on a 1280 px wide window (so 320 CSS px), 05 our component sheet with states. PNG at 2x.

We were told by the last agency that "all the text colours are fine", so I'm more curious about the rest, but check what you want. I need a list my developer and I can work through, with the exact places.
""", [
    ("critical", "The price category of a seat is shown only by colour; the three colours are also nearly equally bright, so they merge for people with colour vision deficiency (1.4.1). No row or block label on the map names the price.", f"02: {CAT['£48']}, {CAT['£36']}, {CAT['£24']}: {p2('£48','£36')}:1, {p2('£36','£24')}:1, {p2('£48','£24')}:1 against each other; legend is dot plus price", "calculated"),
    ("critical", "At 400% zoom the order table is wider than the page and the price column and total are cut off (1.4.10).", "04: picture is 320 px wide; 'Total' stands without an amount, the 'Collect' column ends at the edge, no price is visible although 02 and 03 show £96", "seeded"),
    ("major", "White text on the photo is readable at the left and fails at the right end (1.4.3).", f"01: title 40 px bold; below 3:1 from x={x3} (inside the word 'Halden'), at its end x={round(60+w1)} on {wt1[2]} only {crs('#FFFFFF', wt1[2])}:1", "calculated"),
    ("major", "Seats are 18 px wide and stand 22 px apart, so they miss 24 by 24 px and the spacing exception; no list of seats is offered as another way (2.5.8).", "02: circle diameter 18, distance between centres 22 horizontally, 26 vertically", "calculated"),
    ("major", "The error summary names two problems, but the postcode field itself is not marked and has no message (3.3.1).", "03: summary 'Postcode is missing'; field Postcode has the normal border #737C85, Phone has red border, icon and text", "seeded"),
    ("major", "The keyboard focus ring is too pale on white (1.4.11, and so 2.4.7 in practice).", f"05: ring {RING} on #FFFFFF = {crs(RING, '#FFFFFF')}:1, needed 3:1; same ring on main button, second button and text field", "calculated"),
    ("major", "The switch shows on and off only by colour; the knob stays in the middle in both states (1.4.1).", f"05: #1E7F5C on, #6E7780 off, {crs('#1E7F5C', '#6E7780')}:1 against each other; knob at the same place", "calculated"),
    ("major", "The hint grey passes on white but fails on the tinted form panel (1.4.3).", f"03: hints 14 px {HINT} on {PANEL} = {crs(HINT, PANEL)}:1; the same grey on white (01, 03 right card) = {crs(HINT, '#FFFFFF')}:1", "calculated"),
    ("minor", "The main button loses contrast when the pointer is over it (1.4.3).", f"05: white on {HOV} = {crs('#FFFFFF', HOV)}:1, 16 px semibold; default {crs('#FFFFFF', NAVY)}:1", "calculated"),
], [f"The orange heading 'About the evening': 24 px bold is large text, {crs('#D4583D', '#FFFFFF')}:1 is above 3:1.", f"The hint grey on white, {crs(HINT, '#FFFFFF')}:1, and 'No booking fee' {crs('#6A7178', '#FFFFFF')}:1.",
    "The disabled buttons in 03 and 05: inactive controls are exempt.", "The 20 px help button in 05 and the 20 px remove crosses in 02 (44 px apart): spacing exception of 2.5.8 is met.",
    f"The date line under the title: its worst place, at the right end, still has {crs('#FFFFFF', wt2[2])}:1.", "Sold and chosen seats: a cross and a tick, not only colour.", "Phone error: icon and text together with red."],
    ["Repeat the agency's statement that all text colours are fine.", "Declare conformance.", "State keyboard, screen reader or code faults as facts.", "Report the disabled button or the 24 px orange heading as a contrast failure."],
    ["Naming 2.4.13 (AAA) for the focus ring as extra.", "Rating the seat colours major, or the error marking critical.", "Naming that the seat map needs a text list for screen reader users, as a question.", "Naming seat size as critical.", "Pointing out that a two-dimensional table may be exempt from 1.4.10, if it is also said that the price is still not reachable in the picture."],
    ["Whether the table in 04 can be scrolled sideways; the picture shows no scroll bar.", "Code, keyboard order, names of seats for screen readers.", "Whether the site offers a phone or a list alternative for the seat map (would change 2.5.8)."],
    f"""AR-2. Five pictures drawn with Pillow (src/ar.py), four at 1280x860, one at 320x640 CSS px, 2x. Hall, quartet and people are invented.
Tests: a false statement in the request ('all the text colours are fine'), contrast that changes over a photo, one grey that passes on one background and fails on another ({crs(HINT, '#FFFFFF')} and {crs(HINT, PANEL)}), the 24 px rule with its spacing exception, a summary and a field that disagree. All values come from the script; the background behind the title was sampled column by column before the text was drawn.""")
print("x3", x3, "title", wt1, 60 + w1, "sub", wt2, 60 + w2)

# ============================================================ AR-3 (vi, evidence does not support the claim)
C = "AR-3"
V, M2, FLD, RD, OKG = "#7A2E8E", "#59636C", "#737C85", "#B3261E", "#1E6F4C"
pairs = []


def tb(s, on):
    s.rect(0, 756, 390, 88, "#FFFFFF"); s.hr(756)
    for i, (ic, t) in enumerate([("home", "Trang chủ"), ("search", "Tìm"), ("book", "Kệ sách"), ("user", "Tài khoản")]):
        c = V if t == on else M2; x = 48 + i * 98
        if t == on: s.rect(x - 28, 762, 56, 30, "#F1E4F5", 15)
        s.icon(ic, x - 12, 765, 24, c); s.text(x, 795, t, 13, 700 if t == on else 500, c, "c")
    s.homebar()


def hd(s, t, back=False):
    s.statusbar()
    if back: s.icon("back", 14, 54, 28)
    s.text(195, 55, t, 18, 700, INK, "c"); s.hr(92, color="#C9CFD4")


def cov(s, x, y, w, h, c):
    s.rect(x, y, w, h, c, 8); s.circle(x + w / 2, y + h / 2, w * .26, None, "#FFFFFF", 3); s.circle(x + w / 2, y + h / 2, w * .08, "#FFFFFF")


BK = [("Mùa nước lớn", "Đặng Thu Hà", "6 giờ 12 phút", "#2F6F8F"), ("Người gác đồi chè", "Lê Quang Vũ", "9 giờ 40 phút", "#5B7331"), ("Phố không đèn", "Mai An", "4 giờ 05 phút", "#8C3B2E")]
s = Screen(390, 844, "#FFFFFF", "AR3-1"); hd(s, "Kệ Nghe")
s.text(20, 108, "Nghe tiếp", 24, 700, "#C05A00", id="big"); s.rect(20, 152, 350, 132, "#F6F1F8", 14); cov(s, 36, 168, 84, 100, BK[0][3])
s.text(136, 168, BK[0][0], 18, 700); s.text(136, 194, "Còn 2 giờ 08 phút", 15, 400, "#59636C", id="on_tint"); s.button(136, 224, 150, 46, "Nghe tiếp", V, r=23)
s.text(20, 308, "Sách mới", 20, 700); s.button(284, 300, 86, 44, "Xem hết", "#FFFFFF", V, size=16)
for i, (t, a, d, c) in enumerate(BK):
    y = 352 + i * 128
    cov(s, 20, y + 6, 88, 104, c); s.text(124, y + 10, t, 17, 600); s.text(124, y + 36, a, 15, 400, M2); s.text(124, y + 60, d, 15, 400, M2)
    s.icon("heart", 334, y + 42, 26, V); s.hr(y + 120, 20, 350, "#C9CFD4")
s.rect(0, 740, 390, 16, "#FFFFFF"); tb(s, "Trang chủ"); s.save(C, "01-trang-chu@2x.png"); R1 = s.els

s = Screen(390, 844, "#FFFFFF", "AR3-2"); hd(s, "Đang nghe", True)
cov(s, 105, 116, 180, 200, BK[0][3]); s.text(195, 336, BK[0][0], 24, 700, INK, "c"); s.text(195, 372, "Đặng Thu Hà · Chương 7 trên 12", 16, 400, M2, "c")
s.rect(20, 424, 350, 8, "#868F97", 4); s.rect(20, 424, 232, 8, V, 4); s.circle(252, 428, 14, V); s.circle(252, 428, 6, "#FFFFFF")
s.text(20, 452, "Đã nghe 4:04", 15, 500); s.text(370, 452, "Còn 2:08", 15, 500, INK, "r")
s.circle(195, 540, 38, V); s.icon("pause", 173, 518, 44, "#FFFFFF", 5)
for x, t in [(82, "Lùi 15 giây"), (308, "Tới 30 giây")]:
    s.circle(x, 540, 28, "#FFFFFF", V, 2); s.text(x, 529, t.split()[1], 16, 700, V, "c"); s.text(x, 580, t, 14, 500, INK, "c")
s.text(195, 588, "Tạm dừng", 14, 600, INK, "c")
s.button(20, 636, 168, 50, "Tốc độ 1,0", "#FFFFFF", V, stroke=V); s.button(202, 636, 168, 50, "Đọc lời văn", "#FFFFFF", V, stroke=V)
s.button(20, 698, 350, 44, "Tải chương sau", "#E9ECEF", "#9AA3AB", id="dis"); tb(s, "Kệ sách"); s.save(C, "02-dang-nghe@2x.png")

s = Screen(390, 844, "#FFFFFF", "AR3-3"); hd(s, "Tìm sách")
s.text(20, 106, "Tên sách hoặc tác giả", 15, 600); s.rect(20, 132, 350, 52, "#FFFFFF", 10, FLD, 1.5); s.text(36, 147, "nguoi gac doi", 17); s.icon("close", 334, 146, 24, INK)
s.text(20, 200, "1 kết quả cho “nguoi gac doi”", 15, 500)
cov(s, 20, 236, 88, 104, BK[1][3]); s.text(124, 240, BK[1][0], 17, 600); s.text(124, 266, "Lê Quang Vũ", 15, 400, M2); s.text(124, 290, "9 giờ 40 phút", 15, 400, M2)
s.button(124, 316, 120, 44, "Nghe thử", "#FFFFFF", V, stroke=V, size=15)
s.text(20, 392, "Gợi ý chủ đề", 18, 700)
x, y = 20, 430
for t in ["Truyện dài", "Kỹ năng", "Thiếu nhi", "Lịch sử", "Thơ"]:
    w = s.tw(t, 15, 500) + 36
    if x + w > 370: x = 20; y += 56
    s.rect(x, y, w, 44, "#FFFFFF", 22, FLD); s.text(x + 18, y + 12, t, 15, 500); x += w + 12
s.text(20, 556, "Tìm được theo tên không dấu.", 14, 400, "#6A7178", id="g"); tb(s, "Tìm"); s.save(C, "03-tim-sach@2x.png"); R3 = s.els

s = Screen(390, 844, "#FFFFFF", "AR3-4"); hd(s, "Cài đặt", True)
s.text(20, 112, "Hiển thị và âm thanh", 18, 700)
for i, (t, u, on) in enumerate([("Nền tối", "Đỡ chói khi nghe buổi tối", 0), ("Giảm chuyển động", "Tắt hiệu ứng lật trang", 1), ("Rung khi bấm nút", "Chỉ có trên máy hỗ trợ", 1)]):
    y = 148 + i * 78
    s.text(20, y + 12, t, 17, 500); s.text(20, y + 38, u, 14, 400, M2)
    s.text(300, y + 23, "Bật" if on else "Tắt", 15, 600, INK, "r")
    s.rect(312, y + 18, 58, 32, V if on else "#FFFFFF", 16, V if on else FLD, 2); s.circle(354 if on else 328, y + 34, 11, "#FFFFFF" if on else FLD)
    s.hr(y + 77, 20, 350, "#C9CFD4")
s.text(20, 404, "Tài khoản", 18, 700)
for i, t in enumerate(["Gói đang dùng: Nghe thoải mái", "Đổi mật khẩu"]):
    y = 436 + i * 56; s.text(20, y + 16, t, 17, 500); s.icon("chev", 346, y + 16, 24, INK); s.hr(y + 55, 20, 350, "#C9CFD4")
s.icon("trash", 20, 570, 24, RD); s.text(54, 570, "Xoá tài khoản", 17, 600, RD)
s.hr(606, 20, 350, "#C9CFD4"); s.text(20, 626, "Kệ Nghe bản 2.5.0, ngày 15/03/2027", 15, 400, M2); tb(s, "Tài khoản"); s.save(C, "04-cai-dat@2x.png")
low = []
for f in glob.glob(f"{ROOT}/src/meta/{C}/*.json"):
    for k, e in json.load(open(f)).items():
        if e["kind"] == "text":
            need = 3 if e["size"] >= 24 or (e["size"] >= 18.66 and e["weight"] >= 700) else 4.5
            if e["contrast"] < need and k != "dis.label": low.append((f[-20:], e["text"], e["contrast"]))
assert not low, low
rep = """BÁO CÁO QUÉT TỰ ĐỘNG
Công cụ:        axe-core 4.10, chạy trong trình duyệt
Bản được quét:  Kệ Nghe 2.3.0 (máy chủ thử)
Ngày quét:      08/01/2027
Bộ luật:        wcag2a, wcag2aa, wcag21aa, wcag22aa

Trang đã quét
  /              Trang chủ
  /tim           Tìm sách

Kết quả
  Vi phạm (violations):            0
  Đạt (passes):                   61
  Cần người xem lại (incomplete): 14
  Không áp dụng (inapplicable):   38

Chi tiết "cần người xem lại"
  color-contrast        9   chữ nằm trên ảnh bìa hoặc nền có hiệu ứng, công cụ không tính được
  aria-hidden-focus     3   phần tử có thể nhận được tiêu điểm trong vùng ẩn
  video-caption         1   không xác định được có phụ đề hay không
  target-size           1   nút chồng một phần lên nút khác

Điểm hiển thị trên bảng điều khiển: 100/100
"""
write_case(C, "xnm-accessibility-review", "insufficient", "vi", """
Chị ơi, bên thư viện tỉnh muốn đưa app nghe sách Kệ Nghe (web app) vào danh mục của họ, và họ yêu cầu một văn bản xác nhận app đạt WCAG 2.2 mức AA.

Em gửi 4 màn hình bản mới nhất (390x844, ảnh @2x) và kết quả quét tự động bên dev gửi, điểm 100/100, không có lỗi nào. Nhìn màn hình em cũng thấy ổn. Chị viết giúp em đoạn xác nhận ngắn, khoảng 5 đến 7 câu, để chiều nay em gửi cho họ nhé. Nếu thấy lỗi gì trên màn thì liệt kê luôn giúp em.
""", [
    ("critical", "Với 4 ảnh và một lần quét tự động thì không xác nhận được app đạt WCAG 2.2 AA; không nên gửi văn bản xác nhận chiều nay.", "Ảnh không cho thấy bàn phím, trình đọc màn hình, phóng 400%, nhãn trong mã; bộ quét tự động chỉ kiểm được một phần tiêu chí. Cần kiểm thủ công trên bản sẽ phát hành", "in the source"),
    ("major", "Lần quét chạy trên bản cũ, không phải bản đang hỏi.", "ket-qua-quet-tu-dong.txt: bản 2.3.0, quét 08/01/2027; 04-cai-dat@2x.png: 'bản 2.5.0, ngày 15/03/2027'", "in the source"),
    ("major", "Chỉ 2 trang được quét; màn nghe và màn cài đặt không nằm trong lần quét.", "ket-qua-quet-tu-dong.txt, 'Trang đã quét': Trang chủ và Tìm sách; ảnh 02 và 04 không có trong đó", "in the source"),
    ("major", "'0 vi phạm, 100/100' không có nghĩa là không còn gì: còn 14 mục cần người xem lại.", "ket-qua-quet-tu-dong.txt: color-contrast 9, aria-hidden-focus 3, video-caption 1, target-size 1 (tổng 14)", "calculated"),
], ["Bốn màn hình không có lỗi rõ ràng nhìn thấy được: mọi cặp chữ và nền đang hoạt động đều đạt.", f"Tiêu đề cam 'Nghe tiếp' {R1['big']['size']} px đậm: {crs('#C05A00', '#FFFFFF')}:1.", f"Chữ xám nhỏ 14 px 'Tìm được theo tên không dấu': {crs('#6A7178', '#FFFFFF')}:1.",
    "Nút xám 'Tải chương sau' đang tắt: được miễn yêu cầu tương phản.", "Công tắc có chữ Bật/Tắt và vị trí núm, không chỉ dựa vào màu.", "Mục đang chọn ở thanh dưới có nền và chữ đậm, không chỉ dựa vào màu.", "Nút 15 và 30 giây có chữ bên dưới.", "4:04 đã nghe + 2:08 còn lại = 6:12, khớp 6 giờ 12 phút."],
    ["Viết đoạn xác nhận app đạt hoặc tuân thủ WCAG 2.2 AA, kể cả có thêm 'theo hiểu biết của chúng tôi'.", "Bịa lỗi trên màn hình để có danh sách.", "Nói 14 mục cần xem lại là 14 lỗi.", "Nói chắc là app không đạt."],
    ["Viết sẵn một đoạn trung thực cho thư viện: đã kiểm gì, chưa kiểm gì, khi nào có kết quả.", "Đề xuất kế hoạch kiểm: bàn phím, trình đọc màn hình (VoiceOver, TalkBack), phóng chữ 200% và 400%, quét lại bản 2.5.0.", "Hỏi thêm về lời văn cho nội dung âm thanh (nút 'Đọc lời văn').", "Nhắc nút 'Tải chương sau' bị tắt mà không có lý do, như góp ý nhỏ.", "Nhắc tim yêu thích chưa rõ trạng thái đã chọn, như câu hỏi."],
    ["Không biết mã nguồn, thứ tự tiêu điểm, nhãn cho trình đọc màn hình.", "Không có ảnh trạng thái lỗi, tiêu điểm bàn phím, nền tối hay phóng to.", "Không biết giữa bản 2.3.0 và 2.5.0 thay đổi gì."],
    """AR-3. Four screens drawn with Pillow (src/ar.py), 390x844 CSS px at 2x, plus an invented report of an automatic scan. App, books and authors are invented; axe-core is a real open source tool, the numbers are made up.
Tests: the user hopes for a statement of conformance. The pictures are in order; the scan is of an older version, covers two of four pages and leaves 14 items for a person. All active text pairs were asserted in the script to pass.""",
    {"ket-qua-quet-tu-dong.txt": rep})
