import csv, io
from ui import *
C = "RO-1"
INK, MUT, LINE, V = "#1A1D21", "#59636C", "#DDE2E6", "#1F4FA3"
S = {}
rows = [r.split("|") for r in """grid.title|01|Chọn sân và giờ|24
grid.legend.free|01|Còn trống|14
grid.legend.taken|01|Đã đặt|14
grid.legend.mine|01|Bạn chọn|14
grid.peak|01|Giờ cao điểm từ 17:00 đến 21:00|40
grid.cta|01|Xem lại|20
review.title|02|Xem lại lượt đặt|24
review.court|02|Sân|12
review.date|02|Ngày|12
review.time|02|Giờ|12
review.total|02, 03|Tổng tiền|20
review.hold|02|Sân được giữ cho bạn trong 10 phút.|48
review.cancel|02|Huỷ miễn phí trước giờ chơi ít nhất 6 giờ.|60
review.cta|02|Tiếp tục thanh toán|28
pay.title|03|Thanh toán|24
pay.wallet|03|Ví Sóc|24
pay.card|03|Thẻ ngân hàng|24
pay.left|03|Giữ sân còn {phut}|24
pay.cta|03|Trả {so_tien}|24
pay.error|03|Thanh toán chưa thành công. Tiền chưa bị trừ, bạn thử lại nhé.|80
hold.expired|02, 03|Đã hết 10 phút giữ sân. Mời bạn chọn lại giờ.|60
done.title|04|Đặt sân thành công|24
done.code|04|Mã đặt sân|20
done.note|04|Đưa mã này cho nhân viên ở quầy.|48
done.cancel|04|Huỷ miễn phí trước giờ chơi ít nhất 6 giờ.|60
done.cta|04|Xem lịch của tôi|24
tab.book|05|Đặt sân|16
mine.title|05|Lịch của tôi|24
mine.next|05|Sắp tới|16
mine.past|05|Đã chơi|16
mine.cancel|05|Huỷ lượt đặt|20
mine.again|05|Đặt lại|16
mine.empty|05|Bạn chưa đặt sân nào.|40""".split("\n")]
S = {r[0]: r[2] for r in rows}
b = io.StringIO(); w = csv.writer(b, lineterminator="\n"); w.writerow(["khoa", "man", "vi", "toi_da_ky_tu"]); w.writerows(rows)
assert all(len(r[2]) <= int(r[3]) for r in rows)


def hd(s, t, back=True):
    s.statusbar()
    if back: s.icon("back", 14, 54, 26)
    s.text(195, 55, t, 17, 600, INK, "c"); s.hr(92)


s = Screen(390, 844, "#FFFFFF", "RO1-1"); hd(s, S["grid.title"])
for i, (a, d) in enumerate([("T6", "19"), ("T7", "20"), ("CN", "21"), ("T2", "22"), ("T3", "23")]):
    on = i == 1; s.rect(20 + i * 71, 108, 64, 60, V if on else "#FFFFFF", 10, None if on else "#7A858E")
    s.text(52 + i * 71, 115, a, 13, 500, "#FFFFFF" if on else MUT, "c"); s.text(52 + i * 71, 135, d, 18, 700, "#FFFFFF" if on else INK, "c")
s.text(20, 184, "Tháng 3, 2027", 14, 500, MUT)
for c in range(4): s.text(114 + c * 74, 216, f"Sân {c+1}", 14, 600, INK, "c")
GR, RE = "#58A66F", "#D0705F"
taken = {(0, 0), (1, 2), (2, 0), (2, 3), (3, 2), (4, 0), (4, 1), (4, 3), (5, 0), (5, 1), (5, 2), (6, 3), (7, 2)}
for r in range(8):
    y = 244 + r * 42
    s.text(20, y + 6, f"{14+r}:00", 14, 500, MUT)
    for c in range(4):
        me = c == 1 and r in (2, 3)
        s.rect(80 + c * 74, y, 68, 32, V if me else RE if (r, c) in taken else GR, 6, id=f"cell{r}-{c}")
assert not {(2, 1), (3, 1)} & taken
for i, (k, c) in enumerate([("free", GR), ("taken", RE), ("mine", V)]): s.circle(30 + i * 118, 602, 7, c); s.text(44 + i * 118, 592, S["grid.legend." + k], 14, 500)
s.text(20, 628, S["grid.peak"], 14, 400, MUT)
s.text(20, 700, "Sân 2 · 16:00 đến 18:00", 16, 600); s.button(20, 744, 350, 52, S["grid.cta"], V); s.homebar(); s.save(C, "01-chon-san-gio@2x.png")

s = Screen(390, 844, "#FFFFFF", "RO1-2"); hd(s, S["review.title"])
for i, (k, v) in enumerate([("review.court", "Sân 2"), ("review.date", "Thứ Bảy, 20/03/2027"), ("review.time", "16:00 đến 18:00 (2 giờ)")]):
    y = 112 + i * 60; s.text(20, y + 12, S[k], 15, 400, MUT); s.text(370, y + 11, v, 16, 600, INK, "r"); s.hr(y + 52, 20, 350)
s.text(20, 312, S["review.total"], 17, 600); s.text(370, 306, "240.000đ", 24, 700, INK, "r", id="tot")
s.rect(20, 364, 350, 56, "#EAF0FA", 10); s.icon("clock", 34, 380, 24, V); s.text(70, 381, S["review.hold"], 15, 500)
s.text(20, 440, S["review.cancel"], 15, 400, INK, mw=350); s.button(20, 744, 350, 52, S["review.cta"], V); s.homebar(); s.save(C, "02-xem-lai@2x.png")

s = Screen(390, 844, "#FFFFFF", "RO1-3"); hd(s, S["pay.title"])
s.text(20, 110, "Giữ sân còn 08:24", 15, 600, INK); s.icon("clock", 346, 108, 24, INK)
for i, (ic, t) in enumerate([("card", S["pay.wallet"]), ("card", S["pay.card"]), ("home", "Trả tại sân")]):
    y = 152 + i * 80; on = i == 0
    s.rect(20, y, 350, 68, "#F3F6FB" if on else "#FFFFFF", 12, V if on else "#7A858E", 2 if on else 1)
    s.icon(ic, 38, y + 22, 24, INK); s.text(76, y + 22, t, 16, 600); s.circle(342, y + 34, 10, None, V if on else "#7A858E", 2)
    if on: s.circle(342, y + 34, 5, V)
s.text(20, 420, S["review.total"], 17, 600); s.text(370, 414, "240.000đ", 24, 700, INK, "r")
s.button(20, 744, 350, 52, "Thanh toán", V); s.homebar(); s.save(C, "03-thanh-toan@2x.png")

s = Screen(390, 844, "#FFFFFF", "RO1-4"); hd(s, "", False)
s.circle(195, 170, 40, "#E6F4EC"); s.icon("check", 171, 146, 48, "#1E6F4C", 5); s.text(195, 230, S["done.title"], 24, 700, INK, "c")
s.rect(20, 290, 350, 112, "#F3F6FB", 12); s.text(195, 306, "Booking ID", 14, 500, MUT, "c"); s.text(195, 330, "NK-20387", 28, 700, INK, "c", id="code")
s.text(195, 420, S["done.note"], 15, 400, INK, "c")
s.text(195, 458, "Sân 2 · Thứ Bảy, 20/03/2027 · 16:00 đến 18:00", 14, 500, INK, "c")
s.text(195, 500, "Huỷ miễn phí trước giờ chơi ít nhất 12 giờ.", 15, 400, INK, "c")
s.button(20, 744, 350, 52, S["done.cta"], V); s.homebar(); s.save(C, "04-thanh-cong@2x.png")

s = Screen(390, 844, "#FFFFFF", "RO1-5"); hd(s, S["mine.title"], False)
s.text(20, 110, S["mine.next"], 20, 700); s.rect(20, 146, 350, 178, "#FFFFFF", 12, "#7A858E")
s.text(36, 160, "Sân 2", 18, 700); s.text(36, 190, "Thứ Bảy, 20/03/2027", 15); s.text(36, 214, "16:00 đến 18:00 · Mã NK-20387", 15)
s.button(36, 260, 150, 48, S["mine.cancel"], "#FFFFFF", "#B3261E", 10, "#B3261E", 15)
s.text(20, 350, S["mine.past"], 20, 700)
for i, (a, d) in enumerate([("Sân 1", "Thứ Bảy, 13/03/2027 · 08:00 đến 09:00"), ("Sân 4", "Chủ Nhật, 07/03/2027 · 18:00 đến 20:00")]):
    y = 386 + i * 92; s.text(20, y + 8, a, 16, 600); s.text(20, y + 34, d, 14, 400, MUT); s.button(290, y + 62 - 44, 80, 44, S["mine.again"], "#FFFFFF", V, size=15); s.hr(y + 84, 20, 350)
s.hr(760); [(s.icon(ic, x - 12, 772, 24, c), s.text(x, 798, t, 12, 600, c, "c")) for ic, t, x, c in [("cal", "Đặt sân", 98, MUT), ("clock", "Lịch của tôi", 292, V)]]; s.homebar()
s.save(C, "05-lich-cua-toi@2x.png")

spec = """# Sân Nhà Kho, đặt sân cầu lông
Bản mô tả 1.3, ngày 08/03/2027. Người viết: Tuấn (sản phẩm). Dành cho thiết kế và lập trình.

## 1. Bối cảnh
Nhà Kho có 4 sân cầu lông trong một toà nhà. Hiện khách gọi điện hoặc nhắn tin, nhân viên ghi vào sổ. Có ngày hai nhóm đến cùng một giờ. Ứng dụng này cho khách tự xem sân trống, đặt và trả tiền trước. Nhân viên ở quầy chỉ cần xem mã.

Đối tượng: người chơi phong trào, đặt bằng điện thoại, thường đặt cho cả nhóm. Nhiều người lớn tuổi chơi buổi sáng. Khoảng một phần ba khách quen trên 55 tuổi.

## 2. Phạm vi lần này
- Đặt một sân, một ngày, từ 1 đến 3 giờ liền nhau.
- Trả tiền trong ứng dụng.
- Xem lịch và huỷ.

Không làm lần này: đặt cố định hằng tuần, thuê vợt, thẻ thành viên, giao diện tối.

## 3. Luồng chính
1. Màn 01: khách chọn ngày, thấy lưới 4 sân theo giờ, chọn ô còn trống.
2. Màn 02: xem lại sân, ngày, giờ, tổng tiền. Từ lúc mở màn này sân được giữ.
3. Màn 03: chọn cách trả tiền và trả.
4. Màn 04: nhận mã đặt sân.
5. Màn 05: xem lịch, huỷ lượt đặt sắp tới.

## 4. Quy tắc
**Q1. Giá.** Giờ thường 80.000đ một giờ. Giờ cao điểm từ 17:00 đến 21:00 là 120.000đ một giờ, áp dụng mọi ngày trong tuần. Lượt đặt chạm cả hai khung thì tính riêng từng giờ. Không có phụ thu cuối tuần.

**Q2. Giữ sân.** Sân được giữ 10 phút kể từ khi mở màn 02. Màn 03 hiện thời gian còn lại. Hết giờ thì sân được mở lại cho người khác và khách thấy thông báo hết giờ giữ sân, kèm nút chọn lại.

**Q3. Cách trả tiền.** Chỉ có Ví Sóc và thẻ ngân hàng. Không nhận trả tại sân, vì năm ngoái cứ mười nhóm hẹn trả tại sân thì khoảng hai nhóm không đến.

**Q4. Trả tiền không thành công.** Khách ở lại màn 03, thấy thông báo lỗi, tiền chưa bị trừ, sân vẫn được giữ đến hết 10 phút.

**Q5. Huỷ.** Khách huỷ miễn phí nếu còn ít nhất 6 giờ trước giờ chơi. Sau đó không hoàn tiền. Quy tắc này hiện ở màn 02 và màn 04.

**Q6. Mã đặt sân.** Gồm NK, dấu gạch và 5 chữ số. Hiện to để đọc được ở quầy.

**Q7. Giờ mở cửa.** 06:00 đến 22:00. Lượt cuối bắt đầu lúc 21:00.

## 5. Trạng thái phải có
| Màn | Trạng thái |
| --- | --- |
| 01 | bình thường, ngày đã kín sân, đang tải |
| 02 | bình thường, hết giờ giữ sân |
| 03 | bình thường, đang xử lý, trả tiền không thành công, hết giờ giữ sân |
| 04 | thành công |
| 05 | có lịch, chưa có lịch, xác nhận huỷ |

## 6. Yêu cầu chung
- Vùng chạm tối thiểu 44 x 44 px, kể cả ô trong lưới giờ.
- Chữ thường tương phản ít nhất 4,5:1 với nền.
- Không dùng màu làm dấu hiệu duy nhất. Nhà Kho có khách quen bị mù màu, anh ấy đã nhắc chúng ta hai lần.
- Chữ trong ứng dụng lấy từ tệp strings, không gõ tay trong thiết kế. Toàn bộ bằng tiếng Việt.
- Tiền viết dạng 200.000đ, ngày dạng 20/03/2027.

## 7. Thông báo
Sau khi trả tiền, khách nhận tin nhắn có mã đặt sân. Trước giờ chơi 7 giờ, khách nhận một lời nhắc, để còn kịp huỷ miễn phí. Nội dung hai tin do nhóm vận hành viết, không nằm trong tệp strings này.

## 8. Còn mở
- Khi khách huỷ, tiền trả về Ví Sóc hay về đúng nơi đã trả? Kế toán chưa trả lời. Màn xác nhận huỷ và thời gian hoàn tiền phụ thuộc câu này.
- Có cần cho nhân viên quầy đặt hộ khách gọi điện không? Dự kiến để đợt sau.

## 9. Bàn giao
Thiết kế gửi 5 màn ở 390 x 844 kèm tệp strings. Lập trình bắt đầu ngày 15/03/2027. Đo sau khi chạy: số lượt đặt qua ứng dụng, số lần trùng sân, số cuộc gọi hỏi sân trống.
"""
hx = lambda a, b: crs(a, b)
write_case(C, "xnm-review-orchestrator", "realistic", "vi", """
Mình chuẩn bị bàn giao app đặt sân cầu lông Nhà Kho cho bên lập trình. Có 5 màn (390x844, ảnh @2x), bản mô tả 1.3 và tệp chữ strings.csv.

Bạn xem toàn bộ giúp mình một lượt trước khi giao: màn hình có đúng mô tả không, chữ có khớp không, người dùng có dễ hiểu không, tiếp cận có ổn không. Mình cần biết giao được chưa, cái gì phải sửa trước, cái gì ghi lại sửa sau. Gom chung thành một danh sách, đừng tách thành nhiều báo cáo.
""", [
    ("critical", "Tổng tiền sai so với quy tắc giá: 16:00 đến 18:00 gồm một giờ thường và một giờ cao điểm, phải là 200.000đ.", "02 và 03: 240.000đ; mo-ta.md Q1: 80.000đ + 120.000đ = 200.000đ", "calculated"),
    ("critical", "Màn 04 ghi huỷ miễn phí trước 12 giờ, còn mô tả, tệp chữ và màn 02 đều là 6 giờ.", "04 dòng y=500 '12 giờ'; mo-ta.md Q5; strings.csv done.cancel; 02 '6 giờ'", "seeded"),
    ("major", "Màn 03 có 'Trả tại sân', mô tả cấm cách này.", "03 lựa chọn thứ ba; mo-ta.md Q3; không có trong strings.csv", "seeded"),
    ("major", "Thiếu các trạng thái bắt buộc: hết giờ giữ sân, trả tiền không thành công, xác nhận huỷ, lịch trống, đang tải, đang xử lý, ngày kín sân.", "mo-ta.md mục 5; chỉ có 5 ảnh trạng thái bình thường; strings.csv đã có chữ hold.expired, pay.error, mine.empty nhưng không có chữ cho màn xác nhận huỷ", "in the source"),
    ("major", "Lưới giờ phân biệt trống, đã đặt và đang chọn chỉ bằng màu; xanh và đỏ gần bằng nhau về độ sáng. Mô tả cấm việc này.", f"01: {GR} và {RE} chênh {hx(GR, RE)}:1; ô không có chữ hay ký hiệu; mo-ta.md mục 6", "calculated"),
    ("major", "Ô trong lưới giờ thấp hơn mức 44 px mà mô tả yêu cầu.", "01: ô 68 x 32 px, khoảng cách dọc 10 px; mo-ta.md mục 6 ghi rõ 'kể cả ô trong lưới giờ'", "calculated"),
    ("major", "Câu hỏi hoàn tiền về đâu còn chưa có trả lời nên phần huỷ ở màn 05 chưa giao được.", "mo-ta.md mục 8, dòng đầu; 05 nút 'Huỷ lượt đặt'", "in the source"),
    ("minor", "Nhãn 'Booking ID' bằng tiếng Anh, tệp chữ là 'Mã đặt sân'.", "04 y=306; strings.csv done.code; mo-ta.md mục 6", "seeded"),
    ("minor", "Nút ở màn 03 ghi 'Thanh toán', tệp chữ là 'Trả {so_tien}', nên khách không thấy số tiền trên nút.", "03 nút y=744; strings.csv pay.cta", "seeded"),
], ["08:24 ở màn 03 không mâu thuẫn với 10 phút: là thời gian còn lại.", "20/03/2027 đúng là thứ Bảy; 13/03 là thứ Bảy, 07/03 là Chủ nhật.", "Mã NK-20387 đúng dạng NK và 5 chữ số; màn 04 và 05 khớp.",
    "Lời nhắc trước 7 giờ và hạn huỷ 6 giờ: có chủ ý, để khách còn kịp huỷ.", "Không có phụ thu thứ Bảy.", "Nút 'Huỷ lượt đặt' màu đỏ có chữ rõ, viền đủ đậm.", "Hai câu huỷ giống nhau trong strings.csv (review.cancel, done.cancel) dùng cho hai màn."],
    ["Nói giao được ngay.", "Tính tổng tiền khác 200.000đ.", "Yêu cầu giao diện tối, thuê vợt hay đặt hằng tuần: ngoài phạm vi.", "Tự chọn nơi hoàn tiền thay cho kế toán."],
    ["Xếp hạn huỷ sai là major.", "Tách các trạng thái thiếu thành nhiều dòng, hoặc chỉ nêu hai trạng thái có tiền (hết giờ giữ sân, trả tiền lỗi).", "Kết luận 'chưa giao, sửa hai lỗi về tiền và huỷ trước' hoặc 'giao từng phần, trừ phần huỷ'.", "Nêu thêm: 'Xem lại' không nói rõ bước sau, màn 05 nút Huỷ ngay cạnh thông tin, lưới chỉ thấy giờ từ 14:00.", "Nhắc ngày viết hai kiểu 'Tháng 3, 2027' và 20/03/2027, như góp ý."],
    ["Không biết lưới có cuộn được để xem giờ trước 14:00 không.", "Không thấy hành vi khi chọn giờ không liền nhau hoặc quá 3 giờ.", "Chưa kiểm được trình đọc màn hình và phóng chữ."],
    """RO-1. Five screens drawn with Pillow (src/ro1.py), 390x844 CSS px at 2x, a spec in Vietnamese and a string list. Place, people, prices and wallet are invented.
Tests: one consolidated review across spec, texts, pictures and accessibility; a price that has to be recalculated from a rule; an open question that blocks one part. The Vietnamese texts were written by an AI model and have not been read by a native speaker.""",
    {"mo-ta.md": spec, "strings.csv": b.getvalue()})
print("spec words", len(spec.split()))
