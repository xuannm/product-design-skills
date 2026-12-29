Chưa giao được. Có 8 chỗ phải xử lý trước, trong đó 3 chỗ sai thẳng quy tắc về tiền và huỷ. Phần lớn sửa nhanh; tốn công nhất là lưới giờ ở màn 01 và 8 trạng thái chưa vẽ. Riêng phần huỷ còn chờ kế toán trả lời.

## Phải sửa trước khi giao

| # | Ở đâu | Đang thế nào | Phải thế nào |
|---|---|---|---|
| 1 | Màn 02, 03: Tổng tiền | 240.000đ cho 16:00 đến 18:00. Cả hai giờ bị tính giá cao điểm. | **200.000đ**: 16:00 là giờ thường 80.000đ, 17:00 là cao điểm 120.000đ (Q1). Nên ghi hai dòng này ở màn 02 để khách hiểu vì sao. |
| 2 | Màn 03: "Trả tại sân" | Có trong danh sách cách trả tiền. | Bỏ. Q3 chỉ cho Ví Sóc và thẻ ngân hàng; tệp chữ cũng không có dòng này. |
| 3 | Màn 04: câu về huỷ | "ít nhất **12** giờ". | "ít nhất **6** giờ" như Q5, `done.cancel` và màn 02. |
| 4 | Màn 01: lưới giờ | Trống, đã đặt, bạn chọn chỉ khác nhau ở màu. Xanh lá và đỏ gần như cùng độ đậm (1,15:1), nên khách mù màu đỏ–lục không phân biệt được. Mục 6 cấm điều này. | Thêm dấu hiệu thứ hai, cả ở phần chú thích. Ví dụ: ô trống nền trắng có viền; ô đã đặt nền xám, gạch chéo; ô bạn chọn nền xanh dương có dấu tích. |
| 5 | Màn 01: ô trong lưới | Mỗi ô 68 × 32 px. | Cao ít nhất 44 px (mục 6 nói rõ là kể cả ô trong lưới). Lưới sẽ dài hơn, nên làm cùng lúc với điểm 9. |
| 6 | Màn 04: nhãn trên mã; màn 03: nút cuối | "Booking ID"; "Thanh toán". | "Mã đặt sân" (`done.code`); "Trả 200.000đ" (`pay.cta`). |
| 7 | Cả bộ: trạng thái ở mục 5 | Mô tả cần 13 trạng thái, mới vẽ 5 trạng thái chính. Danh sách ở dưới. | Vẽ 8 trạng thái còn lại và bổ sung chữ còn thiếu. |
| 8 | Mục 8: hoàn tiền về đâu | Kế toán chưa trả lời, nên màn xác nhận huỷ chưa thể chốt. | Nhờ Tuấn chốt. Chưa có câu trả lời thì vẫn giao phần còn lại và ghi rõ "Huỷ: chưa làm". |

### 8 trạng thái còn thiếu

| Màn | Trạng thái | Chữ |
|---|---|---|
| 01 | Ngày đã kín sân | Chưa có |
| 01 | Đang tải | Chưa có |
| 02 | Hết giờ giữ sân | Có `hold.expired`, thiếu chữ cho nút chọn lại (Q2 yêu cầu) |
| 03 | Đang xử lý | Chưa có |
| 03 | Trả tiền không thành công | Có `pay.error` |
| 03 | Hết giờ giữ sân | Như màn 02 |
| 05 | Chưa có lịch | Có `mine.empty` |
| 05 | Xác nhận huỷ | Chưa có, chờ điểm 8 |

Gợi ý chữ: "Ngày này đã kín sân. Bạn chọn ngày khác nhé.", "Đang tải giờ trống…", "Đang xử lý thanh toán…", "Chọn lại giờ".

## Ghi lại, sửa sau

| # | Ở đâu | Vấn đề | Đề xuất |
|---|---|---|---|
| 9 | Màn 01 | Lưới bắt đầu từ 14:00, trong khi sân mở từ 06:00 và nhiều người lớn tuổi chơi buổi sáng. Không có gì cho biết phía trên còn giờ. | Thêm nút Sáng, Chiều, Tối, hoặc để lộ một phần hàng phía trên. Nên quyết khi vẽ lại lưới ở điểm 5. |
| 10 | Màn 01 | Có ghi giờ cao điểm nhưng không có giá. Đến màn 02 khách mới thấy tiền. | "Giờ thường 80.000đ · Từ 17:00 đến 21:00: 120.000đ", và hiện tạm tính cạnh "Sân 2 · 16:00 đến 18:00". |
| 11 | Màn 01 | Dải ngày chỉ có 19 đến 23, không rõ xem ngày khác thế nào. | Để lộ nửa ô kế tiếp, hoặc thêm nút lịch. |
| 12 | Màn 05, "Huỷ lượt đặt" | Không nhắc hạn huỷ miễn phí. | "Huỷ miễn phí đến 10:00, 20/03/2027". Khi còn dưới 6 giờ, nói rõ là không hoàn tiền. |
| 13 | strings.csv | `pay.left` dùng biến `{phut}` nhưng màn 03 hiện phút và giây (08:24). | Đổi tên biến thành `{thoi_gian}` và ghi định dạng mm:ss. |
| 14 | strings.csv | Vài mẫu chữ trên màn chưa có khoá: "Tháng 3, 2027", "16:00 đến 18:00", "(2 giờ)", "Mã NK-20387". | Thêm khoá có biến để lập trình không phải gõ tay. |

## Hỏi Tuấn, để lập trình khỏi phải đoán

- Khách bấm trả lúc 09:58 mà xử lý xong lúc 10:03 thì lượt đặt còn không? Đây là chỗ dễ mất tiền mà không có sân.
- Từ màn 02 quay lại màn 01 thì sân có được nhả ra ngay không? Vào lại màn 02 có được tính 10 phút mới không?
- Khách lớn tuổi thao tác chậm có được xin thêm thời gian giữ sân không?

## Đã kiểm tra và ổn

- Ngày và thứ đều đúng, cách viết tiền và ngày đúng mục 6, mã NK-20387 đúng dạng Q6.
- Các dòng chữ còn lại trên 5 màn khớp tệp strings, và không dòng nào vượt số ký tự tối đa.
- Chữ xám đạt ít nhất 5,66:1 (cần 4,5:1). Các nút chính cao 48 đến 52 px.
- Lời nhắc trước 7 giờ khớp với hạn huỷ 6 giờ.

Ảnh không cho biết trình đọc màn hình đọc gì, chữ phóng to ra sao, và vùng chạm thật của "Đặt lại" cùng nút quay lại; hai chỗ này cần ghi rõ 44 × 44 px cho lập trình.

Thứ tự làm: 1, 2, 3 và 6 trước vì chỉ là đổi chữ và số; sau đó lưới giờ (4, 5, 9), rồi các trạng thái. Song song, nhờ Tuấn hỏi kế toán ngay hôm nay.
