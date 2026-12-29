**Chưa giao được.** Có 8 mục phải sửa trước. Phần lớn sửa nhanh trong Figma; việc tốn công nhất là vẽ 8 trạng thái còn thiếu. Có một câu phải hỏi kế toán, nhưng lập trình không cần chờ: cứ bắt đầu từ màn 01 đến 04, phần huỷ sân làm sau.

Mình đã đối chiếu cả 5 màn với mô tả 1.3 và `strings.csv`, tính lại tiền, đo kích thước và màu.

## Phải sửa trước khi giao

| # | Ở đâu | Đang là | Phải là |
|---|---|---|---|
| 1 | Màn 02 và 03, Tổng tiền | 240.000đ | **200.000đ**. Giờ 16:00 đến 17:00 là 80.000đ, giờ 17:00 đến 18:00 là 120.000đ (Q1). Màn đang tính cả hai giờ theo giá cao điểm. |
| 2 | Màn 03, lựa chọn thứ ba | "Trả tại sân" | Bỏ. Q3 chỉ cho Ví Sóc và thẻ ngân hàng, và tệp chữ cũng không có dòng này. |
| 3 | Màn 04, dòng về huỷ | "…ít nhất **12** giờ" | "Huỷ miễn phí trước giờ chơi ít nhất **6** giờ." (Q5, `done.cancel`). Màn 02 đang ghi đúng. |
| 4 | Màn 01, lưới giờ | Trống, đã đặt, đang chọn chỉ khác nhau ở màu. Xanh lá với đỏ là cặp khó phân biệt nhất với người mù màu, mà mô tả mục 6 đã nhắc có khách như vậy. | Thêm dấu hiệu thứ hai trong ô và trong chú thích. Ví dụ: trống là nền trắng có viền; đã đặt là nền xám có dấu ×; đang chọn là nền xanh dương có dấu ✓. |
| 5 | Màn 01, ô trong lưới | Cao 32 px | Cao ít nhất 44 px (mục 6). Lưới sẽ dài hơn và phải cuộn, nên giữ hàng "Sân 1 đến 4" và nút "Xem lại" luôn hiện. |
| 6 | Màn 03, nút chính | "Thanh toán" | "Trả 200.000đ" (`pay.cta` là "Trả {so_tien}") |
| 7 | Màn 04, nhãn trên mã | "Booking ID" | "Mã đặt sân" (`done.code`) |
| 8 | Trạng thái (mục 5 của mô tả) | Mới có 5 trên 13 | Vẽ thêm 8 trạng thái, xem ngay dưới đây |

**Chi tiết mục 8:**

| Màn | Còn thiếu hình | Chữ trong `strings.csv` |
|---|---|---|
| 01 | ngày đã kín sân; đang tải | chưa có cả hai |
| 02 | hết giờ giữ sân | có `hold.expired`, thiếu chữ cho nút chọn lại |
| 03 | đang xử lý; trả tiền không thành công; hết giờ giữ sân | có `pay.error` và `hold.expired`, thiếu "đang xử lý" |
| 05 | chưa có lịch; xác nhận huỷ | có `mine.empty`, thiếu toàn bộ chữ của xác nhận huỷ |

Chữ đề xuất:
- Ngày kín sân: "Ngày này đã kín sân. Bạn chọn ngày khác nhé."
- Đang tải: "Đang tải lịch sân"
- Đang xử lý: "Đang thanh toán, bạn chờ một chút."
- Nút chọn lại: "Chọn lại giờ"

**Câu phải hỏi kế toán ngay (mô tả mục 8):** khi huỷ, tiền về Ví Sóc hay về đúng nơi đã trả, và sau bao lâu? Chưa có câu trả lời thì chưa viết được màn xác nhận huỷ. Màn đó cũng phải nói rõ khi khách huỷ muộn hơn 6 giờ: "Bạn sẽ không được hoàn tiền."

## Hỏi Tuấn, một câu là đủ

9. **Khách bấm quay lại từ màn 02 thì sân có còn giữ không?** Mô tả chỉ nói bắt đầu giữ khi mở màn 02. Lập trình sẽ phải đoán.
10. **Dòng "trong 10 phút" ở màn 02:** nếu khách sang màn 03 rồi quay lại, câu này sai. Nên hiện thời gian còn lại giống màn 03.
11. **`pay.left` dùng `{phut}`, còn màn 03 hiện 08:24.** Chốt là phút và giây, rồi đổi tên thành `{thoi_gian}` để khỏi hiểu là "8".

## Ghi lại, sửa sau được

12. **Màn 01 không cho biết giá.** Khách sang màn 02 mới thấy tiền. Nên ghi "Giờ thường 80.000đ, cao điểm 120.000đ", và cộng tạm tính cạnh "Sân 2 · 16:00 đến 18:00". Đáng làm sớm vì khách thường so giờ theo giá.
13. **Màn 01 bắt đầu từ 14:00.** Sân mở từ 06:00 và nhiều khách lớn tuổi chơi buổi sáng, nhưng không có gì báo là phía trên còn giờ. Nên có nút "Sáng / Chiều / Tối" hoặc mở từ giờ trống đầu tiên.
14. **Màn 01 có mũi tên quay lại, còn màn 05 có thanh "Đặt sân / Lịch của tôi".** Từ màn 01 không thấy đường sang lịch. Nên thêm thanh này vào màn 01 và bỏ mũi tên.
15. **Màn 03, Ví Sóc và thẻ ngân hàng dùng cùng một hình.** Đổi hình cho ví.
16. **Chữ nhỏ cho người lớn tuổi:** thứ trong ô ngày, "Tháng 3, 2027", dòng ngày ở "Đã chơi", nhãn thanh dưới. Màu xám đạt tương phản (6,1:1) nhưng cỡ chữ nên tăng lên khoảng 16 px. Cần thử với cỡ chữ lớn của máy.
17. **Chữ ghép chưa có trong tệp:** "16:00 đến 18:00", "(2 giờ)", "Mã NK-20387". Thêm khoá để lập trình khỏi gõ tay.

## Nhờ lập trình lưu ý khi làm

- Mỗi ô lưới cần tên đọc được, ví dụ "Sân 2, 16:00, còn trống". Trình đọc màn hình không đọc được màu.
- Thông báo lỗi và hết giờ phải được đọc lên khi xuất hiện.
- Vùng chạm của mũi tên quay lại và "Đặt lại" ít nhất 44 x 44 px.

## Đã khớp, không cần xem lại

Ngày và thứ, giờ, sân thống nhất trên cả 5 màn. Mã NK-20387 đúng dạng. Định dạng tiền và ngày đúng. Không câu nào trong tệp chữ vượt số ký tự. Chữ trên cả 5 màn đạt tương phản 4,5:1. Các nút chính cao trên 44 px.
