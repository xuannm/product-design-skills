Em khoan gửi câu "app đạt WCAG 2.2 mức AA" chiều nay nhé, vì những gì mình đang có chưa chứng minh được điều đó. Chị viết sẵn một đoạn khác để em vẫn trả lời họ kịp, câu nào trong đó cũng đúng với hiện trạng.

## Vì sao điểm 100/100 chưa đủ

- **Quét nhầm bản cũ.** Báo cáo quét bản 2.3.0 ngày 08/01/2027. Màn Cài đặt em gửi ghi bản 2.5.0 ngày 15/03/2027.
- **Mới quét 2 trang:** Trang chủ và Tìm sách. Đang nghe là màn quan trọng nhất của app nghe sách, cùng với Cài đặt, đều chưa quét.
- **Còn 14 mục "cần người xem lại" chưa ai xem.** Điểm 100 chỉ nói là máy không tự tìm ra lỗi. Trong 14 mục đó có 3 chỗ có thể nhận tiêu điểm trong vùng ẩn, 1 video chưa rõ có phụ đề, và 1 nút chồng lên nút khác.
- **Máy chỉ kiểm được một phần tiêu chí.** Dùng được bằng bàn phím hay không, trình đọc màn hình đọc có hiểu không, phóng to 400% có vỡ không đều phải có người thử.

Nếu mình xác nhận "đạt" rồi bạn đọc khiếm thị của thư viện không dùng được, người ký phải chịu trách nhiệm.

## Đoạn gửi thư viện chiều nay

> Kính gửi Thư viện,
>
> Kệ Nghe đang được kiểm tra theo tiêu chuẩn WCAG 2.2 mức AA và hiện chưa đủ căn cứ để xác nhận đạt toàn bộ. Tháng 1/2027, chúng tôi đã quét tự động trang chủ và trang tìm sách trên bản 2.3.0. Công cụ không phát hiện lỗi vi phạm, nhưng còn 14 mục cần người kiểm tra trực tiếp. Bước tiếp theo là kiểm tra bản hiện hành 2.5.0 trên toàn bộ các màn hình chính, gồm thử bằng bàn phím, trình đọc màn hình và phóng to 400%. Chúng tôi sẽ gửi Thư viện kết quả, kèm danh sách những điểm chưa đạt nếu có, trước ngày [ngày bên dev đã chốt]. Nếu Thư viện có mẫu văn bản riêng hoặc yêu cầu đơn vị độc lập đánh giá, xin cho chúng tôi biết để chuẩn bị đúng.

Trước khi gửi, em hỏi dev hai việc: có đồng ý kiểm tra như đoạn trên không, và chốt được ngày nào. Chưa có ngày thì viết "chúng tôi sẽ báo lại thời hạn trong tuần này".

## Lỗi trên 4 màn hình

Em nhìn thấy ổn là đúng: chị đo màu và kích thước trên cả 4 ảnh và **không thấy lỗi WCAG AA nào chắc chắn**. Chữ thường đều từ 4,95:1 trở lên (cần 4,5:1), viền ô nhập và công tắc 4,24:1 (cần 3:1), công tắc có cả chữ Bật/Tắt nên không phụ thuộc vào màu.

Mấy điểm nên để ý, không phải lỗi:

- **Trang chủ, tiêu đề "Nghe tiếp" màu cam `#C05A00`:** 4,46:1. Đạt vì là chữ lớn và đậm, nhưng đừng dùng màu này cho chữ nhỏ. Đổi sang `#B85600` là dùng được mọi cỡ.
- **Đang nghe, nút "Tải chương sau" bị mờ:** nút tắt được miễn yêu cầu tương phản, nhưng người dùng không biết vì sao không bấm được. Nên thêm một dòng lý do.
- **Đang nghe, "Đã nghe 4:04" và "Còn 2:08":** dễ hiểu là 4 phút 4 giây. Nên ghi "4 giờ 04 phút" như ở Trang chủ.

## Việc cần làm để xác nhận được thật

Nhờ dev và một người biết dùng trình đọc màn hình làm trên bản 2.5.0:

1. Quét lại tất cả các màn, kể cả đăng nhập, tài khoản, kệ sách và xoá tài khoản.
2. Xem hết các mục "cần người xem lại", ghi kết quả từng mục.
3. Đi hết luồng tìm sách, nghe, tua, đổi tốc độ chỉ bằng bàn phím. Lúc nào cũng phải thấy rõ đang đứng ở nút nào.
4. Thử với VoiceOver và TalkBack: nút trái tim phải đọc được "Lưu Mùa nước lớn" và đã lưu hay chưa, thanh tua phải đọc được vị trí, kết quả tìm phải được báo.
5. Phóng to 400% và tăng cỡ chữ, xem thanh điều hướng dưới có che nội dung không.
6. Kiểm tra "Đọc lời văn" có đủ cho mọi cuốn không, và video có phụ đề không.
7. Thử cả khi bật Nền tối, vì màu ở đó chưa ai đo.

Khi có kết quả, em gửi lại, chị viết đoạn xác nhận đúng nghĩa: ghi rõ bản nào, kiểm ngày nào, màn nào, ai kiểm.
