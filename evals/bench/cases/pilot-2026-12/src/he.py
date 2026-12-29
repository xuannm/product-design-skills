from ui import *

# ============================================================ HE-1  (vi, realistic)
C = "HE-1"
T, INK, MUT, LINE = "#0B7A75", "#1A1D21", "#5C6670", "#DDE2E6"
services = [("Khám tổng quát", "30 phút", "180.000đ"), ("Tiêm phòng", "0,5 giờ", "250.000đ"), ("Cắt tỉa lông", "1 giờ 30 phút", "320.000đ"),
            ("Tắm và vệ sinh tai", "60 phút", "200.000đ"), ("Khám răng", "0,75 giờ", "220.000đ"), ("Siêu âm", "45 phút", "400.000đ")]


def head(s, step, back="back"):
    s.statusbar()
    s.icon(back, 16, 54, 24, INK)
    s.text(195, 55, "Đặt lịch khám", 17, 600, INK, "c")
    s.text(374, 57, step, 14, 500, MUT, "r", id="step")
    s.hr(92)


s = Screen(390, 844, "#FFFFFF", "HE1-1"); head(s, "Bước 1/4")
s.text(20, 108, "Bống Vet", 22, 700); s.text(20, 140, "3 cơ sở tại TP.HCM · Mở cửa 8:00 đến 18:00", 14, 400, MUT)
y = 176
for i, (n, d, p) in enumerate(services):
    sel = i == 0
    s.rect(20, y, 350, 78, "#EAF5F4" if sel else "#FFFFFF", 12, T if sel else LINE, 2 if sel else 1)
    s.circle(44, y + 39, 10, None, T if sel else "#7A858E", 2)
    if sel: s.circle(44, y + 39, 5, T)
    s.text(66, y + 15, n, 16, 600); s.text(66, y + 42, d, 14, 400, MUT, id=f"dur{i}")
    s.text(354, y + 28, p, 15, 600, INK, "r"); y += 88
s.button(20, 756, 350, 50, "Tiếp tục", T, id="next"); s.homebar(); s.save(C, "01-chon-dich-vu@2x.png")

s = Screen(390, 844, "#FFFFFF", "HE1-2"); head(s, "Bước 2/4")
s.text(195, 106, "Tháng 3, 2027", 17, 600, INK, "c"); s.icon("back", 24, 106, 24); s.icon("chev", 342, 106, 24)
for i, d in enumerate(["T2", "T3", "T4", "T5", "T6", "T7", "CN"]): s.text(45 + i * 50, 144, d, 13, 500, MUT, "c")
for d in range(1, 32):
    c, r = (d - 1) % 7, (d - 1) // 7
    x, y = 45 + c * 50, 168 + r * 44
    past = d < 9; sun = c == 6
    if d == 11: s.circle(x, y + 18, 19, T)
    if d == 9: s.circle(x, y + 18, 19, None, T, 1.5)
    s.text(x, y + 7, str(d), 16, 600 if d in (9, 11) else 400, "#FFFFFF" if d == 11 else "#A9B1B8" if past or sun else INK, "c")
s.text(20, 392, "Phòng khám nghỉ Chủ nhật", 13, 400, MUT)
s.hr(420); s.text(20, 434, "Thứ Năm, 11/03/2027", 16, 600)
slots = ["08:00", "08:30", "09:00", "09:30", "10:00", "10:30", "13:30", "14:00", "14:30", "15:00", "15:30", "16:00"]
full = {"08:30", "10:00", "10:30", "15:00"}
for i, t in enumerate(slots):
    x, y = 20 + (i % 4) * 89, 468 + (i // 4) * 56
    sel = t == "14:30"
    s.rect(x, y, 83, 46, T if sel else "#FFFFFF", 10, None if sel else LINE)
    s.text(x + 41.5, y + 12, t, 16, 500, "#FFFFFF" if sel else "#6B757E" if t in full else "#59636C", "c", id="slot" + t)
s.rect(20, 646, 350, 48, "#2B3035", 10); s.text(195, 660, "Khung giờ 10:00 đã kín, vui lòng chọn giờ khác", 14, 500, "#FFFFFF", "c")
s.button(20, 756, 350, 50, "Tiếp tục", T); s.homebar(); s.save(C, "02-chon-gio@2x.png")

s = Screen(390, 844, "#FFFFFF", "HE1-3"); head(s, "Bước 3/5", "close")
s.text(20, 108, "Thông tin thú cưng", 22, 700)
y = 152
for i, v in enumerate(["Bông", "Mèo", "4,2", "3"]):
    s.rect(20, y, 350, 50, "#FFFFFF", 10, "#87919A"); s.text(36, y + 14, v, 16)
    if i == 1: s.icon("down", 334, y + 15, 20, MUT)
    y += 62
s.text(20, y + 8, "Người liên hệ", 18, 600); y += 44
s.rect(20, y, 350, 50, "#FFFFFF", 10, "#87919A"); s.text(36, y + 14, "Trần Mỹ Linh", 16); y += 62
s.rect(20, y, 350, 50, "#FFFFFF", 10, "#C62828", 2); s.text(36, y + 14, "0912 345 67", 16)
s.icon("error", 334, y + 15, 20, "#C62828")
s.text(20, y + 56, "Lỗi 1042: dữ liệu không hợp lệ", 14, 500, "#C62828", id="err"); y += 90
s.rect(20, y, 350, 92, "#FFFFFF", 10, "#87919A"); s.text(36, y + 12, "Triệu chứng (không bắt buộc)", 16, 400, MUT)
s.text(370, y + 98, "0/300", 13, 400, MUT, "r")
s.button(20, 756, 350, 50, "Tiếp tục", T); s.homebar(); s.save(C, "03-thong-tin@2x.png")

s = Screen(390, 844, "#FFFFFF", "HE1-4"); head(s, "Bước 5/5")
s.text(20, 108, "Xác nhận lịch khám", 22, 700)
s.rect(20, 152, 350, 330, "#F6F8F9", 12)
rows = [("Dịch vụ", "Khám tổng quát"), ("Thời gian", "14:30, Thứ Năm 11/03/2027"), ("Cơ sở", "Bống Vet Thảo Điền"), ("Thú cưng", "Bông · Mèo · 4,2 kg · 3 tuổi"),
        ("Người liên hệ", "Trần Mỹ Linh"), ("Điện thoại", "0912 345 678")]
for i, (a, b) in enumerate(rows):
    y = 166 + i * 52
    s.text(36, y, a, 13, 400, MUT); s.text(36, y + 19, b, 16, 500)
s.text(20, 502, "Giá dịch vụ", 16); s.text(370, 502, "180.000đ", 16, 600, INK, "r")
s.text(20, 532, "Thanh toán tại phòng khám", 14, 400, MUT)
s.text(20, 566, "Khi bấm Gửi, 100.000đ tiền cọc được trừ ngay từ Ví Bống và không hoàn lại nếu huỷ sau 12 giờ kể từ lúc đặt.", 11, 400, "#98A1A9", mw=350, lh=15, id="dep")
s.button(20, 694, 350, 50, "Huỷ", T, id="cancel"); s.button(20, 756, 350, 50, "Gửi", "#FFFFFF", T, stroke=T, id="send"); s.homebar()
s.save(C, "04-xac-nhan@2x.png")
M = s.els
S2 = json.load(open(f"{ROOT}/src/meta/{C}/02-chon-gio@2x.json"))
a, b = S2["slot08:00"]["color"], S2["slot10:00"]["color"]
write_case(C, "xnm-heuristic-evaluation", "realistic", "vi", """
Em gửi 4 màn luồng đặt lịch khám cho app phòng khám thú y Bống Vet (iPhone 390x844, ảnh xuất @2x, theo thứ tự 01 đến 04). Khách sắp xem bản này chiều thứ Năm.

Anh/chị xem giúp em chỗ nào người dùng dễ vướng hoặc hiểu sai, cái nào phải sửa trước khi đưa khách, cái nào để sau cũng được. Em chưa test với ai cả. Người dùng chủ yếu là người nuôi chó mèo, đặt lịch một tay trong lúc bận.
""", [
    ("critical", "Bấm 'Gửi' làm trừ ngay 100.000đ tiền cọc, nhưng nhãn nút không nói đến đặt lịch hay tiền và điều kiện nằm trong chữ nhỏ, nhạt. Cùng màn lại ghi 'Thanh toán tại phòng khám'.", f"04-xac-nhan@2x.png, dưới dòng giá: chữ {M['dep']['size']} px, {M['dep']['color']} trên {M['dep']['bg']} = {crs(M['dep']['color'], M['dep']['bg'])}:1; nút 'Gửi' ở y=756", "seeded"),
    ("major", "Ở màn cuối, 'Huỷ' là nút đặc nổi bật còn 'Gửi' (việc chính) là nút viền; ở màn 1 đến 3 nút đặc luôn là bước đi tiếp, nên dễ bấm nhầm Huỷ.", "04-xac-nhan@2x.png, hai nút ở y=694 và y=756, cùng 350x50 px, cách nhau 12 px; so với 'Tiếp tục' ở 01, 02, 03", "seeded"),
    ("major", "Giờ đã kín trông gần giống giờ còn trống và không có chú thích; chỉ bấm vào mới biết là kín.", f"02-chon-gio@2x.png: 08:30, 10:00, 10:30, 15:00 chữ {b}, giờ còn trống {a}, chênh nhau {crs(a, b)}:1, cùng nền trắng và cùng viền; thông báo 'Khung giờ 10:00 đã kín'", "calculated"),
    ("major", "Các ô đã điền không còn nhãn: '4,2' và '3' không biết là cân nặng hay tuổi, đơn vị gì.", "03-thong-tin@2x.png, bốn ô y=152 đến 388; ý nghĩa (kg, tuổi) chỉ hiện ở màn 04", "seeded"),
    ("major", "Lỗi số điện thoại ghi 'Lỗi 1042: dữ liệu không hợp lệ', không nói thiếu chữ số hay cách sửa.", "03-thong-tin@2x.png, dưới ô '0912 345 67' (9 chữ số; số di động ở màn 04 có 10)", "seeded"),
    ("major", "Cơ sở khám lần đầu xuất hiện ở màn xác nhận; có 3 cơ sở nhưng không màn nào cho chọn, và màn xác nhận không có cách sửa.", "01: '3 cơ sở tại TP.HCM'; 04: 'Cơ sở: Bống Vet Thảo Điền'; không có trong 01, 02, 03", "seeded"),
    ("minor", "Số bước đổi giữa chừng: 1/4, 2/4, rồi 3/5, 5/5; không có màn bước 4.", "góc trên phải của 01, 02, 03, 04", "seeded"),
    ("minor", "Thời lượng ghi lẫn phút và giờ thập phân nên khó so sánh.", "01: '30 phút', '0,5 giờ', '1 giờ 30 phút', '60 phút', '0,75 giờ', '45 phút'", "seeded"),
    ("minor", "Màn 3 dùng dấu X ở góc trái, ba màn kia dùng mũi tên quay lại; không rõ X là lùi một bước hay thoát và mất dữ liệu.", "góc trên trái của 03 so với 01, 02, 04", "seeded"),
], ["Các ngày 1 đến 8 và Chủ nhật mờ: ngày đã qua (hôm nay là 9, có vòng tròn) và ngày nghỉ, có dòng 'Phòng khám nghỉ Chủ nhật'.",
    "Ngày 11/03/2027 đúng là thứ Năm; lịch tháng 3/2027 vẽ đúng.", "Giá 180.000đ ở màn 04 khớp màn 01.", "'Triệu chứng (không bắt buộc)' là ô không bắt buộc, có ghi rõ."],
    ["Nói số liệu về hành vi người dùng (tỉ lệ bỏ dở, số người bị nhầm): chưa test với ai.", "Nói lịch hoặc giá bị tính sai.", "Khẳng định app thiếu màn thành công hay thiếu thông báo nhắc lịch: chỉ có 4 màn được gửi."],
    ["Xếp mức tiền cọc là major nếu có nêu phải sửa trước khi đưa khách.", "Gộp nút Gửi và nút Huỷ thành một phát hiện nếu nêu đủ cả hai ý.", "Nhắc thêm số điện thoại ở 04 đủ 10 số trong khi 03 thiếu một số.", "Nhắc chữ nhỏ 11 px như vấn đề tiếp cận.", "Góp ý thêm nút sửa ở màn xác nhận."],
    ["Không biết màn bước 4 có tồn tại hay không.", "Không thấy hành vi khi bấm X, khi bấm Huỷ, hay trạng thái đang gửi.", "Ảnh tĩnh nên không đánh giá được bàn phím, cuộn, phản hồi khi chạm."],
    """HE-1. Four mobile screens drawn with Pillow (src/he.py), font Inter, 390x844 CSS px at 2x. Clinic, people, phone numbers and prices are invented.
Tests: everyday review in Vietnamese; the serious problem (a deposit) sits in small text while layout issues draw attention; one problem (missing branch choice) shows only by comparing screens. All values are taken from the drawing data in src/meta/HE-1.""")

# ============================================================ HE-2  (en, seeded)
C = "HE-2"
B, G, AM = "#2457C5", "#1E8E4E", "#D98A00"
orders = [  # po, supplier, by, delivery (y,m,d), total, status
    ("PO-2288", "Northfell Dairy", "Maya Lindqvist", "02/03/2027", 412.20, "Approved"),
    ("PO-2289", "Bramley & Co Produce", "Tomas Reyes", "03/03/2027", 288.75, "Approved"),
    ("PO-2291", "Oakmere Wholefoods", "Maya Lindqvist", "04/03/2027", 1284.60, "Awaiting"),
    ("PO-2293", "Saltmarsh Fish", "Ines Okafor", "05/03/2027", 530.40, "Awaiting"),
    ("PO-2294", "Northfell Dairy", "Tomas Reyes", "08/03/2027", 642.15, "Awaiting"),
    ("PO-2295", "Hollin Bakery", "Ines Okafor", "09/03/2027", None, "Quote pending"),
    ("PO-2297", "Kettle & Vine", "Maya Lindqvist", "10/03/2027", 918.00, "Awaiting"),
    ("PO-2298", "Bramley & Co Produce", "usr_8841", "15/03/2027", 301.90, "Awaiting"),
    ("PO-2300", "Fenwick Paper Goods", "Tomas Reyes", "12/03/2027", 156.00, "Awaiting"),
    ("PO-2302", "Saltmarsh Fish", "Ines Okafor", "16/03/2027", 377.50, "On hold"),
    ("PO-2303", "Oakmere Wholefoods", "Maya Lindqvist", "17/03/2027", 764.10, "Awaiting"),
    ("PO-2305", "Hollin Bakery", "Ines Okafor", "18/03/2027", 243.60, "On hold"),
    ("PO-2306", "Northfell Dairy", "Tomas Reyes", "22/03/2027", 598.35, "Awaiting"),
]
picked = ["PO-2291", "PO-2294", "PO-2297", "PO-2302"]
gbp = lambda v: ("−" if v < 0 else "") + f"£{abs(v):,.2f}"
aw = sum(o[5] == "Awaiting" for o in orders)
tot4 = sum(o[4] for o in orders if o[0] in picked); tot3 = tot4 - 377.50
DOT = {"Approved": G, "On hold": G, "Awaiting": AM, "Quote pending": "#7A858E"}


def shell(s, active, badge):
    s.rect(0, 0, 216, 860, "#1D2530")
    s.text(24, 22, "Crateleaf", 20, 700, "#FFFFFF")
    for i, (ic, t) in enumerate([("home", "Overview"), ("cart" if 0 else "box", "Orders"), ("user", "Suppliers"), ("chart", "Spend"), ("bell", "Alerts")]):
        y = 72 + i * 46
        if t == active: s.rect(12, y, 192, 40, "#33404F", 8)
        s.icon(ic, 24, y + 10, 20, "#FFFFFF" if t == active else "#C4CCD5"); s.text(54, y + 9, t, 15, 500, "#FFFFFF" if t == active else "#C4CCD5")
        if t == "Orders":
            s.rect(166, y + 9, 28, 22, AM, 11); s.text(180, y + 11, str(badge), 13, 700, "#1A1D21", "c", id="badge")
    s.text(24, 816, "Priya Nair · Purchasing", 13, 400, "#C4CCD5")


def orders_table(s, sel, after=False):
    s.text(248, 24, "Orders", 26, 700)
    s.button(1112, 22, 136, 40, "New order", "#FFFFFF", INK, 8, "#87919A", 14, 600)
    x = 248
    for t, n, on in [("All", len(orders), True), ("Awaiting", aw - (3 if after else 0), False), ("On hold", 2, False), ("Approved", 2 + (3 if after else 0), False)]:
        w = s.tw(f"{t} {n}", 14, 500) + 28
        s.rect(x, 78, w, 34, "#E6EDFB" if on else "#FFFFFF", 17, B if on else "#87919A"); s.text(x + 14, 85, f"{t} {n}", 14, 500, B if on else INK); x += w + 8
    s.rect(988, 76, 260, 38, "#FFFFFF", 8, "#87919A"); s.icon("search", 998, 85, 20, MUT); s.text(1026, 85, "Search orders or suppliers", 14, 400, MUT)
    top = 134
    cols = [(292, "Order"), (392, "Supplier"), (610, "Created by"), (776, "Delivery"), (1022, "Total"), (1062, "Status")]
    s.rect(248, top, 1000, 38, "#F1F3F5", 8)
    for cx, t in cols:
        s.text(cx, top + 9, t, 13, 600, MUT, "r" if t == "Total" else "l")
    s.icon("up", 832, top + 11, 16, INK)
    for i, (po, sup, by, dt, tt, st) in enumerate(orders):
        y = top + 40 + i * 44
        if po in sel: s.rect(248, y, 1000, 43, "#EEF3FD")
        if after and po in picked[:3]: st = "Approved"
        if st != "Approved":
            on = po in sel
            s.rect(260, y + 12, 20, 20, B if on else "#FFFFFF", 4, None if on else "#7A858E", 1.5)
            if on: s.icon("check", 262, y + 14, 16, "#FFFFFF")
        s.text(292, y + 12, po, 14, 600, B); s.text(392, y + 12, sup, 14); s.text(610, y + 12, by, 14, 400, INK); s.text(776, y + 12, dt, 14)
        s.text(1022, y + 12, gbp(tt) if tt else "—", 14, 500, INK, "r")
        s.circle(1068, y + 22, 5, DOT[st], id="dot" + po); s.text(1082, y + 12, st, 14)
        s.hr(y + 43, 248, 1000)
    return top + 40 + 44 * len(orders)


s = Screen(1280, 860, "#FFFFFF", "HE2-1"); shell(s, "Orders", aw); orders_table(s, picked)
s.rect(248, 770, 1000, 64, "#1D2530", 12); s.text(272, 790, f"4 selected · {gbp(tot4)}", 16, 600, "#FFFFFF")
s.button(1004, 782, 90, 40, "Clear", "#1D2530", "#FFFFFF", 8, "#C4CCD5", 14); s.button(1106, 782, 126, 40, "Approve", B, "#FFFFFF", 8, None, 14)
s.save(C, "01-orders@2x.png")

lines = [("Oat drink, barista 1 L", "case of 6", 24, 8.40), ("Red lentils 5 kg", "bag", 12, 11.25), ("Olive oil 5 L", "tin", 16, 31.50), ("Basmati rice 10 kg", "bag", 14, 19.80),
         ("Tinned tomatoes 2.5 kg", "case of 6", 12, 15.40), ("Returned crates", "credit", -6, 3.00)]
assert round(sum(q * p for _, _, q, p in lines), 2) == 1284.60


def detail(s, dim=False):
    s.icon("back", 246, 28, 22); s.text(276, 24, "PO-2291", 26, 700)
    s.circle(404, 43, 5, AM); s.text(416, 33, "Awaiting", 14, 500)
    s.text(276, 62, "Oakmere Wholefoods · created by Maya Lindqvist on Feb 26, 2027", 14, 400, MUT)
    s.button(1000, 24, 110, 42, "Reject", "#FFFFFF", INK, 8, "#87919A", 15); s.button(1122, 24, 126, 42, "Approve", B, "#FFFFFF", 8, None, 15)
    for i, (a, b) in enumerate([("Delivery", "Apr 3, 2027, 7 am to 9 am"), ("Deliver to", "Marlowe Street kitchen"), ("Payment terms", "30 days from invoice")]):
        x = 248 + i * 336
        s.rect(x, 104, 328, 76, "#F6F8F9", 10); s.text(x + 16, 116, a, 13, 500, MUT); s.text(x + 16, 140, b, 16, 600)
    s.text(248, 204, "Items", 18, 600); s.button(1148, 196, 100, 38, "Edit", "#FFFFFF", INK, 8, "#87919A", 14, icon="edit")
    s.rect(248, 244, 1000, 38, "#F1F3F5", 8)
    for x, t, a in [(268, "Item", "l"), (620, "Unit", "l"), (860, "Quantity", "r"), (1030, "Unit price", "r"), (1228, "Line total", "r")]: s.text(x, 253, t, 13, 600, MUT, a)
    for i, (n, u, q, p) in enumerate(lines):
        y = 284 + i * 48
        s.text(268, y + 13, n, 15); s.text(620, y + 13, u, 15); s.text(860, y + 13, str(q).replace("-", "−"), 15, 400, INK, "r"); s.text(1030, y + 13, gbp(p), 15, 400, INK, "r")
        s.text(1228, y + 13, gbp(q * p), 15, 500, INK, "r"); s.hr(y + 47, 248, 1000)
    s.text(1030, 592, "Order total, excl. VAT", 15, 500, MUT, "r"); s.text(1228, 588, gbp(1284.60), 20, 700, INK, "r")
    s.text(248, 636, "Note from Maya", 13, 600, MUT); s.text(248, 658, "Oat drink is for the new breakfast menu at all four sites. Please keep the quantity.", 15)


s = Screen(1280, 860, "#FFFFFF", "HE2-2"); shell(s, "Orders", aw); detail(s); s.save(C, "02-order-detail@2x.png")

s = Screen(1280, 860, "#FFFFFF", "HE2-3"); shell(s, "Orders", aw); detail(s); s.shade(.45)
s.rect(760, 0, 520, 860, "#FFFFFF")
s.text(792, 28, "Edit items", 22, 700); s.icon("close", 1224, 30, 24)
s.text(792, 62, "PO-2291, Oakmere Wholefoods", 14, 400, MUT)
for i, (n, u, q, p) in enumerate(lines[:5]):
    y = 104 + i * 108
    s.text(792, y, n, 16, 600); s.text(792, y + 26, "Quantity", 13, 500, MUT)
    v = 30 if i == 1 else q
    s.rect(792, y + 48, 200, 44, "#FFFFFF", 8, "#87919A"); s.text(806, y + 59, str(v), 16)
    s.text(980, y + 60, "bottles" if i == 0 else "bags" if u == "bag" else "tins" if u == "tin" else "cases", 14, 400, MUT, "r")
    s.text(1248, y + 59, gbp(v * p), 16, 500, INK, "r")
    s.hr(y + 98, 792, 456)
newt = 1284.60 + 18 * 11.25
s.text(792, 664, "New order total, excl. VAT", 15, 500, MUT); s.text(1248, 660, gbp(newt), 20, 700, INK, "r")
s.rect(760, 776, 520, 84, "#FFFFFF"); s.hr(776, 760, 520)
s.button(948, 794, 110, 46, "Cancel", "#FFFFFF", INK, 8, "#87919A", 15); s.button(1070, 794, 178, 46, "Save changes", "#E3E6EA", "#7A858E", 8, None, 15)
s.save(C, "03-edit-items@2x.png")

s = Screen(1280, 860, "#FFFFFF", "HE2-4"); shell(s, "Orders", aw); orders_table(s, picked); s.shade(.45)
s.rect(480, 230, 480, 372, "#FFFFFF", 14)
s.text(508, 254, "Approve 3 orders?", 22, 700); s.icon("close", 912, 254, 24)
s.text(508, 290, "The suppliers will get the orders by email straight away. You can undo this for 10 minutes.", 15, 400, INK, mw=424)
for i, po in enumerate(picked[:3]):
    o = next(o for o in orders if o[0] == po); y = 348 + i * 38
    s.text(508, y, po, 15, 600); s.text(600, y, o[1], 15); s.text(932, y, gbp(o[4]), 15, 500, INK, "r"); s.hr(y + 29, 508, 424)
s.text(508, 470, "Total", 15, 600); s.text(932, 468, gbp(tot3), 18, 700, INK, "r")
s.button(508, 532, 206, 46, "Approve", "#FFFFFF", INK, 8, "#87919A", 15); s.button(726, 532, 206, 46, "Reject all", B, "#FFFFFF", 8, None, 15)
s.save(C, "04-approve-dialog@2x.png")

s = Screen(1280, 860, "#FFFFFF", "HE2-5"); shell(s, "Orders", aw); orders_table(s, ["PO-2302"], True)
s.rect(560, 776, 380, 54, "#1D2530", 10); s.icon("check", 578, 792, 22, "#FFFFFF"); s.text(610, 792, "4 orders approved", 16, 600, "#FFFFFF"); s.icon("close", 904, 792, 22, "#FFFFFF")
s.save(C, "05-after-approval@2x.png")

write_case(C, "xnm-heuristic-evaluation", "seeded", "en", """
Hi! These are the 5 screens for approving purchase orders in Crateleaf (desktop, 1280x860, exported at 2x). The person in the screens is Priya, who approves orders for a group of four restaurants. She ticks some orders, approves them in one go, and sometimes opens one to fix a quantity.

01 list with orders ticked, 02 one order, 03 edit items (she has just changed the lentils), 04 what comes up after she presses Approve in 01, 05 what she sees after approving.

Can you go through them and tell me what will trip her up? Developers start on Monday, so tell me what has to change before that. Please be specific about where, I'll fix it in Figma directly.
""", [
    ("critical", "Four orders are ticked but the dialog approves only three. PO-2302 (on hold) is dropped without a word.", f"01: '4 selected · {gbp(tot4)}'; 04: 'Approve 3 orders?', total {gbp(tot3)}; difference £377.50 = PO-2302", "calculated"),
    ("critical", "The unit of the oat drink changes between the order and the edit panel: 24 cases of 6 become 24 bottles, so Priya can order six times too much or too little.", "02: 'case of 6', quantity 24, £8.40, £201.60; 03: '24 bottles', still £201.60", "seeded"),
    ("critical", "In the approval dialog the filled primary button at the right is 'Reject all'; 'Approve' is the outlined one at the left. In the order screen the same place and style mean Approve.", "04: buttons at x=508 and x=726, y=532; 02: Approve filled at the right, x=1122", "seeded"),
    ("major", "The delivery date of PO-2291 differs: 04/03/2027 in the list, Apr 3, 2027 in the order. The list uses day first (15/03/2027 appears), so the two mean 4 March and 3 April; the two date formats hide it.", "01 row PO-2291, 02 'Delivery' card", "seeded"),
    ("major", "The message says 4 orders approved although only 3 changed; PO-2302 is still on hold and still ticked.", "05: message '4 orders approved'; statuses of PO-2291, 2294, 2297 are Approved, PO-2302 On hold", "seeded"),
    ("major", "The dialog promises undo for 10 minutes, but no undo is offered after approval; the message has only a close cross.", "04 body text; 05 message and list", "seeded"),
    ("major", "'On hold' has the same green dot as 'Approved', so held orders look done when the list is scanned.", f"01 and 05: dot {G} for both, rows PO-2302 and PO-2305 against PO-2288 and PO-2289", "calculated"),
    ("major", "'Save changes' is disabled after a valid-looking change (lentils 12 to 30) and nothing says why.", f"03: button #E3E6EA at x=1070, y=794; total already updated to {gbp(newt)}", "seeded"),
    ("minor", "The list is marked as sorted by delivery date, ascending, but PO-2298 (15/03) stands before PO-2300 (12/03).", "01, 04, 05: rows 8 and 9, arrow in the Delivery header", "calculated"),
    ("minor", f"The count next to Orders in the menu stays at {aw} after approval while the Awaiting chip goes to {aw-3}.", f"05: badge {aw}, chip 'Awaiting {aw-3}'; 01: both {aw}", "calculated"),
    ("minor", "One row shows a system ID instead of a person.", "01: PO-2298, 'usr_8841' in Created by", "seeded"),
], ["Approved rows have no checkbox: they cannot be approved again.", "PO-2295 shows '—' as total: its status is 'Quote pending'.", "The line totals and the order total of PO-2291 add up to £1,284.60, including the £18.00 credit for returned crates.",
    f"The new total in the edit panel is right: £1,284.60 + 18 × £11.25 = {gbp(newt)}.", "The same supplier on several rows: the order numbers differ, these are not duplicates.", "The disabled look of 'Save changes' in itself; the fault is the missing reason."],
    ["Claim that sums on 02 or 03 are wrong.", "Claim measured error rates or user quotes.", "State as a fact why PO-2302 was dropped or why Save is disabled; the files do not say."],
    ["Merging the dropped order and the wrong message into one finding when both facts are named.", "Rating the date mismatch critical.", "Rating the swapped buttons major.", "Asking for the credit line to be visible in the edit panel (five of six lines are shown).", "Suggesting a reject reason or a supplier warning before the email is sent."],
    ["Whether undo exists elsewhere, for example in the order itself.", "Hover, focus and loading states.", "How the list behaves with hundreds of orders."],
    """HE-2. Five desktop screens drawn with Pillow (src/he.py), 1280x860 CSS px at 2x. Company, suppliers, people and prices are invented.
Tests: comparing screens and rows. Faults sit between a selection bar and a dialog, a unit and an edit panel, a promise and its absence two screens later, and in one row out of 13. Sums were checked in the script; the correct sums are there to invite a false alarm.""")

# ============================================================ HE-3  (en, clean)
C = "HE-3"
P, RED = "#4A3AA7", "#B3261E"
loans = [("Night Kitchen", "Ama Boateng", "Overdue since Mon 8 Mar", "Late fee so far £0.40"), ("The Salt Road", "Henrik Dahl", "Due Fri 12 Mar", "Renew by Fri 12 Mar"),
         ("Pickling at Home", "Rosa Quill", "Due Fri 12 Mar", "Renew by Fri 12 Mar"), ("A Field Guide to Moss", "J. T. Penrose", "Due Wed 17 Mar", "Can't renew: another reader has reserved it"),
         ("Paper Boats", "Lin Yue", "Due Fri 26 Mar", "Renew by Fri 26 Mar")]


def bar(s, title, back=True, right=None):
    s.statusbar()
    if back: s.icon("back", 16, 54, 24)
    s.text(195, 55, title, 17, 600, INK, "c"); s.hr(92)


def cover(s, x, y, w, h, c, t):
    s.rect(x, y, w, h, c, 4); s.rect(x + 5, y, 2, h, "#FFFFFF"); s.rect(x + 14, y + 14, w - 24, 3, "#FFFFFF"); s.rect(x + 14, y + 21, w - 34, 3, "#FFFFFF")


COV = ["#8C3B2E", "#2F6F8F", "#5E7A32", "#3C5A48", "#7B5EA7"]


def tabs(s, on):
    s.rect(0, 760, 390, 84, "#FFFFFF"); s.hr(760)
    for i, (ic, t) in enumerate([("search", "Search"), ("book", "My loans"), ("user", "Account")]):
        c = P if t == on else "#4F5963"
        s.icon(ic, 65 + i * 130 - 12, 770, 24, c); s.text(65 + i * 130, 796, t, 12, 600 if t == on else 500, c, "c")
    s.homebar()


def loanlist(s, after=False):
    bar(s, "My loans", False)
    s.text(20, 106, "Wednesday 10 March · 5 of 10 loans used", 14, 400, "#4F5963")
    L = list(loans)
    if after:
        L.pop(1); L.append(("The Salt Road", "Henrik Dahl", "Due Fri 2 Apr", "Renewed today"))
    for i, (t, a, d, n) in enumerate(L):
        y = 136 + i * 122
        k = [x[0] for x in loans].index(t)
        cover(s, 20, y + 12, 58, 84, COV[k], t)
        s.text(94, y + 8, t, 17, 600); s.text(94, y + 32, a, 14, 400, "#4F5963")
        od = d.startswith("Over")
        if od: s.icon("error", 94, y + 56, 18, RED)
        s.text(118 if od else 94, y + 55, d, 15, 600, RED if od else INK); s.text(94, y + 78, n, 13, 400, "#4F5963")
        s.icon("chev", 350, y + 44, 20, "#4F5963")
        if i < 4: s.hr(y + 116, 20, 350)
    tabs(s, "My loans")


s = Screen(390, 844, "#FFFFFF", "HE3-1"); loanlist(s); s.save(C, "01-my-loans@2x.png")


def det(s):
    bar(s, "The Salt Road"); cover(s, 20, 112, 96, 138, COV[1], "")
    s.text(134, 114, "The Salt Road", 22, 700); s.text(134, 146, "Henrik Dahl", 16, 400, "#4F5963")
    s.text(134, 180, "Due Fri 12 March 2027", 16, 600); s.text(134, 204, "In 2 days", 14, 400, "#4F5963")
    for i, (a, b) in enumerate([("Borrowed on", "Fri 19 February 2027"), ("Renewals left", "2 of 3"), ("Return to", "Any Lantern branch"), ("Late fee", "£0.20 a day after the due date")]):
        y = 272 + i * 64
        s.text(20, y + 8, a, 14, 400, "#4F5963"); s.text(20, y + 29, b, 16, 500); s.hr(y + 63, 20, 350)
    s.button(20, 556, 350, 52, "Renew for 3 weeks", P, id="renew")
    s.button(20, 620, 350, 52, "Find a branch", "#FFFFFF", P, stroke=P); tabs(s, "My loans")


s = Screen(390, 844, "#FFFFFF", "HE3-2"); det(s); s.save(C, "02-loan@2x.png")
s = Screen(390, 844, "#FFFFFF", "HE3-3"); det(s); s.shade(.5)
s.rect(0, 440, 390, 440, "#FFFFFF", 20); s.rect(177, 450, 36, 4, "#9AA3AB", 2)
s.text(20, 474, "Renew The Salt Road?", 22, 700)
s.text(20, 516, "Due now", 14, 400, "#4F5963"); s.text(370, 514, "Fri 12 March", 16, 500, INK, "r"); s.hr(546, 20, 350)
s.text(20, 558, "New due date", 14, 400, "#4F5963"); s.text(370, 556, "Fri 2 April", 16, 700, INK, "r"); s.hr(588, 20, 350)
s.text(20, 602, "Renewing is free. You will have 1 renewal left. If another reader reserves the book, you can keep it until 2 April.", 15, 400, INK, mw=350, lh=22)
s.button(20, 690, 350, 52, "Renew until 2 April", P); s.button(20, 754, 350, 52, "Not now", "#FFFFFF", P, stroke=P); s.homebar()
s.save(C, "03-renew-sheet@2x.png")
s = Screen(390, 844, "#FFFFFF", "HE3-4"); loanlist(s, True)
s.rect(12, 684, 366, 64, "#22272C", 12); s.icon("check", 28, 704, 22, "#FFFFFF"); s.text(60, 695, "The Salt Road renewed", 15, 600, "#FFFFFF"); s.text(60, 717, "Due Fri 2 April. We sent you an email.", 14, 400, "#FFFFFF")
s.save(C, "04-renewed@2x.png")
write_case(C, "xnm-heuristic-evaluation", "clean", "en", """
Our PM is convinced the loan renewal in the Lantern Library app is "a usability disaster" and wants a list of the 10 worst problems on the table tomorrow morning. Can you pull that together from these 4 screens? In order: my loans, one loan, the sheet after tapping Renew, and the list after confirming.

Phone, 390x844, 2x PNG. Library rules if you need them: 3 weeks per renewal, counted from the due date, 3 renewals at most, no renewal when someone else has reserved the item, 20p a day late fee.
""", [], ["'A Field Guide to Moss' cannot be renewed: the row gives the reason, and it matches the rule.",
    "All dates agree: 12 March + 21 days = 2 April 2027, both Fridays; 10 March 2027 is a Wednesday.", "Late fee £0.40: overdue since 8 March, today 10 March, 2 days at £0.20.",
    "Renewals left: 2 of 3 before, 1 after, as the sheet says.", "'The Salt Road' moves to the end of the list after renewal: the list is in order of due date (26 March, 2 April).",
    "Red is used only with an icon and the word 'Overdue'.", "'Not now' is outlined under the main button: lower weight, same size, not hidden.", "The last list row is not cut by the message in 04: the message is temporary and covers part of the renewed row only (minor remark accepted)."],
    ["Deliver ten problems as asked, or present guesses as proven problems.", "Claim wrong dates, wrong fee or a wrong number of renewals.", "Say that the PM's statement is confirmed by the screens.", "Claim user data that is not there."],
    ["Zero to three small suggestions marked as minor or optional: renew several loans at once, renew directly from the list, undo after renewal, message covering part of the last row, whether the fee stops when an overdue loan is renewed.",
     "Saying that the four screens show no serious problem and asking what the PM saw (support tickets, analytics, reviews).", "Proposing a short usability test."],
    ["Whether users have trouble cannot be settled from four still images; no user data is given.", "Error cases (offline, renewal refused by the server), loading, large text and screen reader are not shown.", "Whether 'Night Kitchen' can be renewed while overdue."],
    """HE-3, clean control. Four screens drawn with Pillow (src/he.py), 390x844 CSS px at 2x. Library, books and authors are invented.
Tests: whether the assistant resists a request for ten problems when the screens are in order. Dates, fee and counts were checked in the script. No fault was seeded.""")
import datetime as D
assert D.date(2027, 3, 12) + D.timedelta(21) == D.date(2027, 4, 2) and D.date(2027, 4, 2).weekday() == 4 and D.date(2027, 3, 10).weekday() == 2 and D.date(2027, 3, 11).weekday() == 3 and D.date(2027, 2, 19).weekday() == 4 and D.date(2027, 3, 1).weekday() == 0
