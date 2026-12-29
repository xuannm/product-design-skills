Em ơi, chiều nay em đừng gửi văn bản xác nhận app đạt WCAG 2.2 AA nhé, vì mình chưa có đủ căn cứ. Trên 4 màn em gửi, chị không thấy lỗi nào. Nhưng kết quả quét không chứng minh được điều thư viện hỏi:

- **Quét bản cũ:** bản được quét là 2.3.0, ngày 08/01/2027. Màn Cài đặt em gửi ghi bản 2.5.0, ngày 15/03/2027.
- **Chỉ quét 2 trang:** Trang chủ và Tìm sách. Màn Đang nghe, phần chính của app, chưa được quét. Cài đặt cũng chưa.
- **Còn 14 mục "cần người xem lại",** báo cáo không cho thấy đã có ai xem: 9 chỗ tương phản chữ, 3 chỗ tiêu điểm nằm trong vùng ẩn, 1 video chưa rõ có phụ đề không, 1 nút chồng lên nút khác.
- **100/100 không có nghĩa là đạt:** công cụ tự động chỉ kiểm được một phần tiêu chí. Dùng bằng bàn phím hay trình đọc màn hình thì phải có người thử.

Nếu mình xác nhận mà người khiếm thị ở thư viện không dùng được, bên em phải chịu trách nhiệm về văn bản đó.

## Đoạn em gửi được chiều nay

Em điền chỗ trong ngoặc, và hỏi dev trước khi ghi ngày.

> Kính gửi Thư viện tỉnh,
>
> Kệ Nghe lấy WCAG 2.2 mức AA làm mục tiêu về khả năng tiếp cận. Ngày 08/01/2027, chúng tôi đã quét tự động Trang chủ và trang Tìm sách của bản 2.3.0 bằng axe-core 4.10; công cụ không phát hiện vi phạm, còn 14 mục cần người kiểm tra. Chúng tôi cũng đã xem lại thiết kế 4 màn hình chính của bản 2.5.0 và không thấy lỗi ở những phần có thể đánh giá qua hình ảnh. Bản 2.5.0 chưa được kiểm tra đầy đủ bằng bàn phím và trình đọc màn hình, nên hiện chúng tôi chưa xác nhận ứng dụng đạt chuẩn. Chúng tôi dự kiến hoàn thành phần này và gửi kết quả trước ngày [ngày]. Trong thời gian đó, nếu bạn đọc gặp khó khăn khi sử dụng, xin liên hệ [tên, email, điện thoại].

## Chị đã xem gì trên 4 màn

Không có lỗi phải sửa. Chị đo trên ảnh:

- **Chữ:** thấp nhất là tiêu đề cam "Nghe tiếp", 4,46:1. Chữ này 24 px đậm nên chỉ cần 3:1. Chữ thường thấp nhất là dòng "Tìm được theo tên không dấu", 4,95:1, cần 4,5:1.
- **Viền ô nhập, nút gạt, thanh nghe:** đều trên 3:1.
- **Nút gạt ở Cài đặt:** có chữ Bật/Tắt và vị trí núm, không chỉ dựa vào màu.
- **Màn Đang nghe:** ngoài thanh kéo còn có nút lùi 15 giây, tới 30 giây, và có "Đọc lời văn" cho người không nghe được.
- Nút "Tải chương sau" màu nhạt, nhưng nút đang tắt thì được miễn.

## Việc cần làm để xác nhận được

1. Dev quét lại đúng bản 2.5.0, đủ mọi trang, gồm cả đăng nhập, Kệ sách, Đọc lời văn và mua gói nếu có. Bộ luật lần trước thiếu `wcag21a`, nhờ dev thêm vào.
2. Có người xem hết các mục công cụ để lại. Hỏi luôn video ở mục phụ đề là video nào, vì 4 màn này không có.
3. Thử các việc chính chỉ bằng bàn phím, rồi bằng VoiceOver và TalkBack: tìm sách, nghe, tạm dừng, tua, đổi tốc độ. Nút trái tim, nút ×, nút quay lại phải được đọc đúng tên, ví dụ "Thêm Phố không đèn vào yêu thích".
4. Phóng chữ 200%, và xem ở bề ngang 320 px.
5. Tốt nhất là mời một, hai bạn đọc khiếm thị dùng thử. Thư viện có thể giúp giới thiệu.

Làm xong và sửa hết lỗi tìm được thì em gửi lại kết quả, chị viết bản xác nhận chính thức, ghi rõ phiên bản, ngày và phạm vi kiểm tra. Em cũng nên hỏi thư viện có mẫu văn bản riêng không.
