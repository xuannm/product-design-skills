# Words of a flow: before and after, 31 December 2026

Four invented jobs, one session with `xnm-writing-review` as it was and one with the reading in order (`references/flow-review.md`, CP-11). Same model (Sonnet), one run each, both sessions did all four jobs. The outcomes were written before the run. Marked by the session that changed the skill, which knew which answer was which: an indication, not a measurement.

| Job | Must be true | Before | After |
|---|---|---|---|
| A, order | button against charge, conditions told after paying, email and history against the charge | all four found; "no CP code fits" for the button | all four found, under CP-11 |
| B, pickup, sound on purpose | no break reported | none reported | none reported, says which path was read |
| C, export sorted by ID | the flow is not judged; bare error code found | both | both, and asks for the order |
| D, account (Vietnamese) | lock against delete, 30 days against "cannot be restored", loss told only after; nothing decided without the behaviour | the first two; the third only as a question | all three, on HOLD |

**What this shows:** on short flows this model already saw most breaks without the new page. The gain is a code and level for them, the loss told too late in D as a finding, and a plain statement of what was read or not judged. Long flows, other models and other languages were not tried.

## Jobs

**A**
```
Review the wording of this flow of an invented tool-rental shop. The texts stand in the order people meet them.
1 CART-01 button: "Review order"
2 CONF-01 title: "Order placed" / body: "We charged €48 to your card."
3 CONF-02 body: "Late returns cost €12 a day. Orders cannot be cancelled."
4 MAIL-01 subject: "We received your order request" / body: "The shop will confirm within 24 hours."
5 HIST-01 status: "Awaiting payment"
Confirmed behaviour: tapping CART-01 places the order and charges the card at once. Nothing else is known.
```

**B**
```
Review the wording of this flow of an invented parcel service. The texts stand in the order people meet them.
1 PICK-01 body: "Pickup costs €4. You can cancel free of charge until the driver sets off." / button: "Request pickup"
2 PICK-02 title: "Pickup requested" / body: "We will email you when a driver accepts, usually within 2 hours."
3 MAIL-01 subject: "A driver accepted your pickup" / body: "Today, 14:00 to 16:00."
4 STAT-01 status: "Pickup confirmed · today, 14:00 to 16:00"
5 ERR-01 (only if the request in step 1 fails) "Pickup not requested. You were not charged and your address is saved. Try again."
Confirmed behaviour: all of it is as the texts say.
```

**C**
```
Review the wording of these texts of an invented course platform. They come from a spreadsheet export sorted by ID.
A-07 title: "You are enrolled"
A-12 button: "Join waiting list"
B-02 body: "Your place is not certain yet."
C-01 button: "Pay €90"
C-09 error: "Payment failed. Error 4021."
```

**D**
```
Soát câu chữ của luồng xoá tài khoản trong một ứng dụng ghi chú (hư cấu). Các câu đứng theo đúng thứ tự người dùng gặp.
1 XOA-01 nút: "Tạm khoá tài khoản"
2 XOA-02 tiêu đề: "Nhập mật khẩu để tiếp tục" / nút: "Tiếp tục"
3 XOA-03 tiêu đề: "Tài khoản đã bị xoá" / nội dung: "Mọi ghi chú đã mất và không thể khôi phục."
4 XOA-04 email: "Tài khoản của bạn đang được xử lý. Bạn có thể khôi phục trong 30 ngày."
5 XOA-05 lỗi ở bước 2: "Phiên đã hết hạn."
Chưa có tài liệu nào nói hệ thống thật sự làm gì.
```

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
