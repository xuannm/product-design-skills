**Em khoan gửi văn bản xác nhận đạt AA nhé.** Màn hình thì ổn thật, nhưng những gì đang có chưa đủ để xác nhận, và phần quét tự động không nói điều mà con số 100/100 gợi ra. Chị viết sẵn cho em một đoạn đúng sự thật, chiều nay gửi được.

## Đoạn gửi thư viện

> Kệ Nghe đang được kiểm tra theo WCAG 2.2 mức AA và hiện chưa có xác nhận đạt chuẩn. Chúng tôi đã xem 4 màn hình chính của thiết kế mới nhất (Trang chủ, Đang nghe, Tìm sách, Cài đặt) và chưa thấy lỗi mức A hay AA nào trong những điểm nhìn được trên hình, như độ tương phản, nhãn chữ và khoảng cách giữa các nút. Ngày 08/01/2027, bản 2.3.0 được quét tự động ở hai trang: không có vi phạm nào được phát hiện, còn 14 mục cần người kiểm tra. Bản hiện hành là 2.5.0 và chưa được quét lại. Việc còn lại là quét lại toàn bộ, xử lý các mục trên và thử bằng bàn phím, trình đọc màn hình và phóng to chữ. Chúng tôi dự kiến gửi báo cáo kết quả, kèm các điểm chưa đạt nếu có, vào ngày [em điền sau khi hỏi dev]. Nếu thư viện có mẫu báo cáo riêng, xin gửi giúp để chúng tôi làm theo.

## Vì sao điểm 100 chưa đủ

- **Quét bản cũ.** Báo cáo quét bản 2.3.0 ngày 08/01/2027. Màn Cài đặt em gửi ghi bản 2.5.0, ngày 15/03/2027.
- **Chỉ quét 2 trang**: Trang chủ và Tìm sách. Màn Đang nghe, quan trọng nhất với app nghe sách, và Cài đặt chưa được quét.
- **Còn 14 mục "cần người xem lại"**, không nằm trong số vi phạm nên điểm vẫn là 100:
  - 9 mục tương phản của chữ nằm trên ảnh bìa hoặc nền có hiệu ứng
  - 3 phần tử nằm trong vùng ẩn mà vẫn có thể nhận tiêu điểm
  - 1 video chưa rõ có phụ đề hay không
  - 1 nút chồng một phần lên nút khác
- **Công cụ tự động chỉ thấy một phần các lỗi.** Nó không biết người dùng trình đọc màn hình có nghe được hết một cuốn sách hay không.

Nếu ký "đạt AA" rồi có người dùng khiếm thị báo lỗi, bên mình sẽ khó nói lại với thư viện. Văn bản này có giá trị pháp lý đến đâu thì em hỏi bộ phận pháp lý.

## Lỗi trên 4 màn

**Chị không thấy lỗi mức A hay AA nào.** Chị đã đo trên ảnh: chữ thường thấp nhất là 4,95:1 (dòng "Tìm được theo tên không dấu."), viền ô tìm và công tắc 4,2:1, thanh tiến độ 3,3:1. Tất cả đều qua ngưỡng. Hai chỗ trông dễ ngờ nhưng không phải lỗi:

- Tiêu đề cam "Nghe tiếp" được 4,46:1. Chữ đậm khoảng 24 px chỉ cần 3:1. Đừng dùng màu cam #C05A00 cho chữ nhỏ trên nền trắng.
- Nút xám "Tải chương sau" chữ rất nhạt, nhưng nút đang tắt được miễn.

Có một điểm nên sửa, không vi phạm tiêu chí nào:

| Mức | Chỗ | Vấn đề | Cách sửa |
|---|---|---|---|
| Nên làm | Đang nghe, nút "Tải chương sau" | Nút bị tắt mà không nói vì sao, người nghe không biết phải làm gì để tải được. | Thêm một dòng dưới nút ghi lý do, ví dụ "Chương sau đã tải xong" hoặc "Cần có mạng để tải", tuỳ trường hợp thật. |

Điểm tốt nên giữ: nút lùi 15 giây và tới 30 giây, nên không bắt buộc phải kéo thanh; công tắc có chữ Bật/Tắt; có "Đọc lời văn" cho người không nghe được.

## Nhờ dev làm trước khi xác nhận

1. Quét lại bản 2.5.0, đủ mọi trang: thêm Đang nghe, Đọc lời văn, Kệ sách, Cài đặt, đăng nhập, đổi mật khẩu, xoá tài khoản, mua gói nếu có.
2. Xem tay từng mục trong 14 mục trên, bắt đầu từ nút chồng nhau và 3 phần tử trong vùng ẩn.
3. Nghe trọn một chương chỉ bằng bàn phím, rồi bằng VoiceOver và TalkBack: tìm sách, phát, tạm dừng, lùi, tới, đổi tốc độ.
4. Kiểm tra tên của các nút chỉ có hình: trái tim ("Lưu Mùa nước lớn", và đọc được là đã lưu hay chưa), nút xoá chữ trong ô tìm, nút quay lại, thanh tiến độ.
5. Kiểm tra vùng bấm của trái tim và nút xoá chữ (hình vẽ 20 px và 14 px): vùng bấm ít nhất 24 × 24, nên là 44.
6. Phóng chữ 200%, màn rộng 320 px, và chế độ Nền tối. Nền tối chưa có hình nên chị chưa xem được màu.
7. Mời vài người khiếm thị nghe thử một cuốn. Có thể nhờ chính thư viện giới thiệu bạn đọc.

Xong các bước này, em gửi chị kết quả, chị viết lại đoạn xác nhận theo đúng những gì đã đạt.

*Phạm vi: chị chỉ xem 4 ảnh thiết kế và tệp quét, chưa dùng app thật. Khoảng 10 trong 36 mục kiểm tra xem được qua ảnh; phần còn lại cần app đang chạy.*
