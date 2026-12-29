# Nhà Kho, xem trước khi bàn giao (bản mô tả 1.3)

**Chưa giao được.** Có 11 điểm phải sửa trước. Bốn điểm đầu làm khách trả sai tiền, hiểu sai hạn huỷ hoặc không đọc được lưới giờ. Điểm tốn công nhất là 8 trạng thái chưa vẽ. Riêng phần huỷ còn chờ kế toán trả lời.

Nếu lịch 15/03 không dời được: sửa điểm 1 đến 5 và 8, 9 trước, giao phần đặt sân, ghi rõ "phần huỷ và các trạng thái giao sau" kèm ngày.

## Danh sách

| # | Mức | Chỗ | Hiện tại | Phải là | Căn cứ |
|---|---|---|---|---|---|
| | | **SỬA TRƯỚC KHI GIAO** | | | |
| 1 | Nghiêm trọng | Màn 02 và 03, Tổng tiền | 240.000đ cho 16:00 đến 18:00. Khách bị tính cả hai giờ theo giá cao điểm. | **200.000đ**: 80.000đ (16:00) + 120.000đ (17:00). Nên hiện hai dòng này trên màn 02 để khách tự hiểu. | Q1 |
| 2 | Nghiêm trọng | Màn 04, dòng về huỷ | "ít nhất **12** giờ", trong khi màn 02 ghi 6 giờ. | "Huỷ miễn phí trước giờ chơi ít nhất 6 giờ." | Q5, `done.cancel` |
| 3 | Nghiêm trọng | Màn 03, lựa chọn thứ ba | Có "Trả tại sân". | Bỏ. Chỉ còn Ví Sóc và Thẻ ngân hàng. Lựa chọn này cũng không có trong strings. | Q3 |
| 4 | Nghiêm trọng | Màn 01, ô trong lưới và chú thích | Trống, đã đặt, bạn chọn chỉ khác nhau bằng màu. Xanh #58A66F và đỏ #D0705F gần như sáng bằng nhau (1,15:1), nên người mù màu dễ thấy hai loại ô như một. | Ô trống: nền trắng, viền đậm, ghi giá "80" hoặc "120". Đã đặt: nền xám, có dấu gạch chéo. Bạn chọn: nền xanh dương, có dấu tích. Chú thích vẽ y như ô. | Mục 6; WCAG 1.4.1 |
| 5 | Lớn | Màn 01, ô trong lưới | Mỗi ô 68 x **32** px. Khách lớn tuổi dễ bấm nhầm giờ. | Cao ít nhất 44 px. Lưới sẽ dài hơn khoảng 100 px với 8 hàng này, nên phải cho cuộn. | Mục 6 |
| 6 | Lớn | Màn 01, các hàng giờ | Lưới bắt đầu từ 14:00, không có dấu hiệu gì là còn buổi sáng. Người chơi buổi sáng có thể tưởng sân mở từ 14:00. | Có đủ 06:00 đến 21:00 (16 hàng), cuộn được, hàng cuối lộ một nửa. Hoặc thêm lối chọn Sáng, Chiều, Tối. | Q7, mục 1 |
| 7 | Lớn | Màn 01, 02, 03, 05 | Mục 5 đòi 13 trạng thái, mới vẽ 5. | Vẽ thêm 8. **01**: ngày đã kín sân, đang tải. **02**: hết giờ giữ sân. **03**: đang xử lý, trả tiền không thành công, hết giờ giữ sân. **05**: chưa có lịch, xác nhận huỷ. Làm trước ba trạng thái của màn 03 vì liên quan đến tiền. | Mục 5, Q2, Q4 |
| 8 | Lớn | Màn 03, nút chính | "Thanh toán", không có số tiền. | "Trả 200.000đ" | `pay.cta` |
| 9 | Nhỏ | Màn 04, nhãn trên mã | "Booking ID" | "Mã đặt sân". Sửa trong một phút nên làm luôn. | Mục 6, `done.code` |
| 10 | Lớn | Màn 05, Huỷ lượt đặt | Chưa có màn xác nhận, và chưa biết tiền trả về đâu, bao lâu. Lập trình không làm được nút này. | Hỏi kế toán ngay. Màn xác nhận cần: lượt nào, được hoàn bao nhiêu, về đâu, khi nào. Khi còn dưới 6 giờ: "Lượt này không được hoàn tiền." | Mục 8, Q5 |
| 11 | Lớn | Tệp strings.csv | Thiếu chữ cho trạng thái phải vẽ và cho vài chỗ đã có trên màn, nên lập trình sẽ phải tự gõ. | Thêm khoá cho: ngày đã kín, đang tải, đang xử lý, nút "Chọn lại giờ", màn xác nhận huỷ, thẻ dưới "Lịch của tôi", và mẫu có biến như "Sân {so}", "{tu} đến {den}", "({n} giờ)", "Mã {ma}". | Mục 6 |
| | | **GHI LẠI, SỬA SAU** | | | |
| 12 | Nhỏ | Màn 01, dòng "Giờ cao điểm từ 17:00 đến 21:00" | Không cho biết đắt hơn bao nhiêu. Khách chỉ thấy giá ở màn 02. | "Giờ thường 80.000đ, cao điểm (17:00 đến 21:00) 120.000đ", và tạm tính cạnh "Sân 2 · 16:00 đến 18:00". | Q1; dễ hiểu |
| 13 | Nhỏ | Màn 01 | Không có thanh dưới như màn 05. Khách mở app ở đây để huỷ sẽ không thấy lối sang Lịch của tôi. | Thêm thanh dưới vào màn 01, nếu đây là màn mở đầu. | Dễ hiểu |
| 14 | Nhỏ | Màn 05, thẻ Sắp tới | Không nói huỷ miễn phí được đến lúc nào, khách phải tự tính. | "Huỷ miễn phí đến 10:00, 20/03/2027". Màn 04 cũng nên ghi kiểu này. | Q5 |
| 15 | Nhỏ | Màn 05, hai chữ Đặt lại | Chữ chỉ cao 15 px. Ảnh không cho thấy vùng chạm. | Ghi vào bản giao: vùng chạm ít nhất 44 x 44. Làm tương tự với mũi tên quay lại. | Mục 6 |
| 16 | Nhỏ | Màn 03, hình của Ví Sóc | Trùng với hình thẻ ngân hàng. | Dùng logo Ví Sóc hoặc hình ví. | Dễ hiểu |

## Hỏi anh Tuấn (mô tả chưa nói)

1. Hai người cùng mở màn 02 cho một ô thì ai giữ được, và người kia thấy gì? Đây chính là chuyện trùng sân mà app phải giải quyết. Ô người khác đang giữ hiện trên lưới thế nào?
2. Khách chọn quá 3 giờ, hoặc hai giờ không liền nhau, thì sao?
3. Đặt trước được bao nhiêu ngày? Màn 01 chỉ thấy 5 ngày.
4. Đặt lúc còn dưới 6 giờ là đến giờ chơi thì câu "Huỷ miễn phí…" không còn đúng. Có đổi câu không?
5. Lời nhắc trước 7 giờ, với lượt 06:00, sẽ gửi lúc 23:00 đêm hôm trước, và chỉ còn đến 00:00 để huỷ. Có gửi sớm hơn cho lượt sáng không?

## Đã xem và ổn

- Trừ điểm 2, 3, 8, 9 và những chỗ chưa có khoá ở điểm 11, chữ trên màn khớp với strings, và không câu nào vượt số ký tự tối đa.
- Sân, ngày, giờ và mã NK-20387 thống nhất từ màn 01 đến 05. Các thứ trong tuần đều đúng ngày.
- Chữ thường trên nền đều đạt, thấp nhất 5,7:1.
- Đếm ngược giữ sân ở màn 03, mã đặt sân cỡ lớn: đúng mô tả.

## Chưa kiểm tra được qua ảnh

Trình đọc màn hình, phóng chữ 200%, và cách đọc đồng hồ đếm ngược (không nên đọc từng giây). Mỗi ô cần được đọc đủ, ví dụ "Sân 2, 16:00, còn trống, 80.000đ". Nên cho 3 khách quen, trong đó có anh bị mù màu và một người trên 55 tuổi, đặt thử trước khi chạy.

*Cách làm: đối chiếu từng màn với mô tả và strings, soát luồng, trạng thái thiếu, tiếp cận, câu chữ và phần thanh toán. Số đo lấy trên ảnh, tính theo px của khung 390 x 844. Điều kiện hoàn tiền nên nhờ người phụ trách pháp lý xem qua.*
