Chưa giao được. Có 11 chỗ phải sửa trước, nặng nhất là số tiền tính sai và màn thanh toán còn cho trả tại sân. Phần lớn là sửa chữ và sửa số, làm nhanh. Tốn công nhất là lưới giờ (4, 5) và 8 trạng thái chưa vẽ (8).

Ngoài ra có một câu phải hỏi Tuấn và kế toán ngay hôm nay: huỷ thì tiền trả về đâu (mục 9).

## Phải sửa trước khi giao

| # | Ở đâu | Đang là | Phải là | Căn cứ |
|---|---|---|---|---|
| 1 | Màn 02 và 03, Tổng tiền | 240.000đ cho Sân 2, 16:00 đến 18:00 | **200.000đ**: 16:00 giờ thường 80.000đ + 17:00 cao điểm 120.000đ. Màn đang tính cả hai giờ là cao điểm, khách bị thu thừa 40.000đ. | Q1 |
| 2 | Màn 03, lựa chọn thứ ba | "Trả tại sân" | Bỏ. Chỉ còn Ví Sóc và Thẻ ngân hàng. | Q3, và strings không có chữ này |
| 3 | Màn 04, dòng huỷ | "…ít nhất **12** giờ" | "…ít nhất **6** giờ", như màn 02 | Q5, `done.cancel` |
| 4 | Màn 01, lưới giờ và chú thích | Trống, đã đặt, bạn chọn chỉ khác nhau ở màu. Xanh và đỏ gần như cùng độ sáng (1,13:1), nên người mù màu đỏ-lục khó phân biệt. | Thêm dấu trong ô: đã đặt có gạch chéo hoặc "Đã đặt" trên nền xám, bạn chọn có dấu ✓, trống để nền trắng có viền. Chú thích vẽ y như ô. | Mục 6: không dùng màu làm dấu hiệu duy nhất |
| 5 | Màn 01, ô trong lưới | 68 × 32 px | Cao ít nhất 44 px. Lưới sẽ dài hơn khoảng 80 px, nên phần lưới cần cuộn được, nút "Xem lại" giữ cố định ở dưới. | Mục 6: tối thiểu 44 × 44 |
| 6 | Màn 01, các giờ buổi sáng | Lưới chỉ có 14:00 đến 21:00, không có gì cho thấy còn giờ khác | Vẽ rõ cách xem từ 06:00: cuộn, hoặc chia Sáng / Chiều / Tối. Khách lớn tuổi chơi buổi sáng sẽ tưởng không có giờ. | Q7, mục 1 |
| 7 | Màn 02 và 04, quy tắc huỷ | Chỉ nói huỷ miễn phí, không nói sau đó mất tiền | "Huỷ trước ít nhất 6 giờ: miễn phí. Sau đó: không hoàn tiền." (59 ký tự, giới hạn 60). Sửa cả `review.cancel` và `done.cancel`. | Q5 |
| 8 | Các trạng thái mục 5 yêu cầu | Chưa có 8 trạng thái | **01:** ngày đã kín sân, đang tải. **02:** hết giờ giữ sân. **03:** đang xử lý, trả tiền không thành công, hết giờ giữ sân. **05:** chưa có lịch, xác nhận huỷ. | Mục 5, Q2, Q4 |
| 9 | Màn 05, xác nhận huỷ | Chưa biết tiền trả về Ví Sóc hay nơi đã trả, và sau bao lâu | Tuấn chốt với kế toán, rồi mới vẽ và viết chữ cho màn này. | Mục 8, còn mở |
| 10 | strings.csv | Thiếu chữ cho các trạng thái ở mục 8 | Thêm: ngày đã kín sân, đang tải, đang xử lý thanh toán, nút "Chọn lại giờ", và cả màn xác nhận huỷ (câu hỏi, số tiền hoàn, hai nút). Đã có sẵn: `pay.error`, `hold.expired`, `mine.empty`. | Mục 6: chữ lấy từ strings |
| 11 | Màn 03 và 04, hai chữ gõ tay | Nút "Thanh toán"; nhãn "Booking ID" | Nút **"Trả 200.000đ"** (`pay.cta`); nhãn **"Mã đặt sân"** (`done.code`) | Mục 6: lấy từ strings, toàn tiếng Việt |

Nếu ngày 15/03 kế toán vẫn chưa trả lời, bạn vẫn giao được phần còn lại, miễn là ghi rõ trên bản giao rằng màn xác nhận huỷ chưa làm.

## Ghi lại, sửa sau

| # | Ở đâu | Vấn đề | Nên là |
|---|---|---|---|
| 12 | Màn 01 | Không thấy giá ở đâu. Khách chỉ biết giờ cao điểm đắt hơn khi sang màn 02. | Hiện tạm tính cạnh "Sân 2 · 16:00 đến 18:00", và ghi giá cạnh dòng giờ cao điểm. Nên làm sớm nhất trong nhóm này. |
| 13 | Màn 02 | "Sân được giữ cho bạn trong 10 phút" đứng yên, trong khi thời gian đã chạy từ lúc mở màn. Quay lại từ màn 03 vẫn thấy 10 phút. | Hiện thời gian còn lại như màn 03 |
| 14 | `pay.left` | Biến tên là {phut} nhưng màn hiện 08:24 | Đổi thành {thoi_gian}, ghi dạng phút:giây |
| 15 | Màn 03 | Ví Sóc và Thẻ ngân hàng dùng chung một biểu tượng thẻ | Biểu tượng riêng cho Ví Sóc |
| 16 | strings.csv | Chưa có khoá cho "(2 giờ)" ở màn 02, "Mã" và tab "Lịch của tôi" ở màn 05 | Thêm khoá; tab có thể dùng lại `mine.title` nếu ghi rõ |

## Hỏi Tuấn, lập trình chắc chắn sẽ hỏi

- Hai khách cùng chọn một ô, người sau bấm "Xem lại" thì thấy gì? Đây chính là chuyện trùng sân mà app cần giải quyết.
- Khách chọn quá 3 giờ, hoặc các giờ không liền nhau, thì sao?
- Khách bấm quay lại từ màn 02 thì sân được nhả ngay hay giữ hết 10 phút?
- Còn dưới 6 giờ thì nút "Huỷ lượt đặt" vẫn hiện, và có báo trước là mất tiền không?

## Đã khớp, không cần xem lại

- Sân, ngày, giờ và mã NK-20387 giống nhau ở các màn. Thứ trong tuần đúng với ngày.
- Mã đúng dạng ở Q6. Ngày và tiền viết đúng dạng ở mục 6.
- Các chữ còn lại khớp strings, không chữ nào quá giới hạn.
- Chữ mình đo trên các màn đều đạt 4,5:1. Các nút chính và nút "Huỷ lượt đặt" cao trên 44 px.

## Chưa kiểm được trên ảnh

- Vùng chạm của chữ "Đặt lại" ở màn 05 (cần 44 × 44).
- Tên cho trình đọc màn hình. Mỗi ô lưới nên đọc được: "Sân 2, 16:00, còn trống".
- Phóng chữ 200%. Nên thử sớm, vì một phần ba khách quen trên 55 tuổi.
- Tin nhắn mã đặt sân và lời nhắc, vì nhóm vận hành viết riêng.

Sửa xong nhóm trên, bạn gửi lại màn 01, 02, 03, 04, các trạng thái mới và strings để mình soát lại đúng những chỗ đó.
