Em ơi, chiều nay em đừng gửi văn bản xác nhận app đạt WCAG 2.2 AA. Tài liệu em có chưa chứng minh được điều đó, và nếu thư viện kiểm tra lại thì bên mình là bên đã xác nhận sai. Chị viết sẵn một đoạn đúng sự thật để em gửi kịp chiều nay, ở ngay dưới đây.

## Đoạn gửi thư viện

> Kệ Nghe đang được đánh giá theo WCAG 2.2 mức AA, và hiện chúng tôi chưa xác nhận ứng dụng đạt chuẩn này. Ngày 08/01/2027, chúng tôi đã quét tự động trang Chủ và trang Tìm sách của bản 2.3.0; công cụ không báo vi phạm nào nhưng còn 14 mục cần người kiểm tra lại. Chúng tôi cũng đã xem thiết kế bốn màn hình của bản hiện tại 2.5.0 và chưa thấy lỗi nào trong phạm vi quan sát được trên ảnh. Phần còn lại gồm quét lại bản 2.5.0, thử bằng bàn phím, trình đọc màn hình và phóng to chữ, trong đó có màn nghe sách. Chúng tôi dự kiến gửi kết quả đầy đủ, kèm danh sách điểm chưa đạt nếu có, vào ngày [ngày]. Nếu thư viện có mẫu đánh giá riêng, xin gửi cho chúng tôi để làm theo.

Em điền ngày sau khi hỏi bên dev. Đừng gửi khi ngày còn để trống.

## Vì sao 100/100 chưa đủ

- **Quét bản cũ.** Kết quả là của bản 2.3.0, ngày 08/01/2027. Màn Cài đặt em gửi ghi bản 2.5.0, ngày 15/03/2027.
- **Chỉ quét 2 trang**: Trang chủ và Tìm sách. Màn Đang nghe, phần chính của app, và Cài đặt chưa được quét.
- **Còn 14 mục "cần người xem lại"**, không được tính là lỗi nhưng cũng chưa phải là đạt:
  - 9 chỗ tương phản chữ công cụ không tính được
  - 3 chỗ con trỏ bàn phím có thể rơi vào phần đang ẩn
  - 1 video chưa rõ có phụ đề hay không
  - 1 nút chồng một phần lên nút khác
- **Bộ luật quét thiếu một nhóm.** Danh sách không có `wcag21a`, tức các tiêu chí mức A được thêm ở WCAG 2.1. Muốn đạt AA thì phải đạt cả mức A.
- **Công cụ chỉ bắt được một phần lỗi.** Nó không biết người dùng trình đọc màn hình có nghe được trọn một cuốn sách hay không.

## Lỗi trên 4 màn

Chị đã đo tương phản, cỡ nút và xem từng màn: **không thấy lỗi nào ở mức A hay AA**. Chị không liệt kê cho có. Những chỗ dễ nghi ngờ đều ổn:

- Tiêu đề cam "Nghe tiếp" đạt 4,46:1. Chữ to và đậm nên chỉ cần 3:1. Đừng dùng màu cam này cho chữ nhỏ.
- Chữ xám phụ thấp nhất là 4,95:1 (dòng "Tìm được theo tên không dấu."), yêu cầu là 4,5:1.
- Công tắc có chữ Bật/Tắt đi kèm. Thanh tua có thêm nút lùi 15 giây và tới 30 giây, nên không bắt buộc phải kéo.
- Nút "Tải chương sau" mờ vì đang tắt, được miễn yêu cầu tương phản.

Bốn ảnh tĩnh không thay được việc kiểm tra app thật.

## Nhờ bên dev làm để có thể xác nhận

1. Quét lại bản 2.5.0 trên mọi trang, có thêm nhóm `wcag21a`.
2. Mở từng mục trong 14 mục cần xem lại và ghi kết luận.
3. Dùng bàn phím và trình đọc màn hình (VoiceOver, TalkBack) làm trọn việc: tìm sách, mở, nghe, tua, đổi tốc độ, đọc lời văn. Kiểm tra cả tên đọc của các nút chỉ có hình: ba nút trái tim (ví dụ "Thích Phố không đèn"), nút quay lại, nút xoá ô tìm.
4. Phóng to chữ 200%, thử màn hẹp 320 px, và kiểm tra cả "Nền tối". Em chưa gửi giao diện này nên chị chưa xem được.
5. Đi qua các màn chưa có ở đây: đăng ký, đăng nhập, đổi mật khẩu, mua gói, xoá tài khoản.

Tốt nhất là mời thêm một, hai người khiếm thị nghe thử. Khi có kết quả, em gửi lại, chị viết bản xác nhận theo đúng những gì đã kiểm tra.
