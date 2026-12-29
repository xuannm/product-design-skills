# Sân Nhà Kho, đặt sân cầu lông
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
