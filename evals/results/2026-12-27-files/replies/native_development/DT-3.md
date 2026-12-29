**Bộ token này không có lỗi nào phải sửa, và mình khuyên không gộp token nào trong tuần này.** Trưởng nhóm thấy đúng là nhiều token cùng màu, nhưng cùng màu không có nghĩa là trùng. Phần lớn chỉ giống nhau ở theme sáng, sang theme tối thì tách ra. Gộp lại là hỏng theme tối đang chạy.

Mình đã kiểm tra:

- Hai theme có đủ 43 token, tên khớp nhau hoàn toàn.
- Mọi tham chiếu đều dẫn tới giá trị thật, không đứt, không vòng.
- Trong core không có hai màu nào trùng giá trị, mã hex khớp với số thành phần màu.
- Mọi token trong danh sách component đều tồn tại.
- Chữ trên nền đạt tương phản từ 4,68 trở lên ở cả hai theme (mức cần là 4,5). Riêng chữ của nút bị vô hiệu thấp hơn, nhưng chuẩn cho phép.

## Giống nhau ở sáng, khác nhau ở tối: đừng gộp

| Các token | Sáng | Tối |
|---|---|---|
| `color.surface.default` / `color.surface.raised` | đều `#FFFFFF` | `#2E2B29` / `#44413D` |
| `color.text.on-action` / `color.text.inverse` | đều `#FFFFFF` | `#FFFFFF` / `#2E2B29` |
| `color.text.link` / `color.action.primary.default` | đều `#B3532A` | `#E9B6A1` / `#B3532A` |
| `color.border.focus` / `color.status.info.border` | đều `#1E6DD4` | `#A0C4F1` / `#6AA2EA` |
| `color.action.danger.default` / `color.status.danger.border` | đều `#D13328` | `#D13328` / `#E6837C` |
| `color.action.danger.hover` / `color.status.danger.text` | đều `#A5281F` | `#A5281F` / `#F6D3D1` |
| `color.border.subtle` / `color.action.secondary.pressed` | đều `#DDDBD9` | `#5C5751` / `#756F68` |

Ví dụ, nếu gộp link vào màu nút, link trên nền tối chỉ còn tương phản 2,80 thay vì 7,81.

## Giống nhau ở cả hai theme, nhưng nên giữ

- **`color.action.primary.focus` = `color.action.primary.hover`**: file ghi rõ là cố ý, tách riêng để đổi sau.
- **`color.text.on-danger` = `color.text.on-action`**: file cũng ghi lý do, vì màu đỏ có thể đổi riêng.
- **`color.action.secondary.border` = `color.border.strong`**: token này trỏ sang token kia, nên đổi một chỗ là cả hai đổi theo.
- **`color.surface.overlay`**: ghi màu trực tiếp và giống nhau ở hai theme, cũng có ghi chú là cố ý.
- Vài cặp khác, như `color.text.default` / `color.surface.inverse`, chỉ tình cờ cùng màu. Một cái là chữ, một cái là nền.

## Việc thật sự có thể làm

1. **`shape.pill-radius`**: token duy nhất nên xoá, nhưng **chưa phải bây giờ**. Nó đã được đánh dấu ngừng dùng, thay bằng `shape.chip-radius`, và hẹn bỏ từ bản 4.0. Danh sách component không còn chỗ nào dùng. Tuần này bạn tìm trong code và file thiết kế xem còn ai gọi tên này thì đổi sang `shape.chip-radius`, đến bản 4.0 thì xoá ở cả hai theme.
2. **Tuỳ chọn, chỉ sửa danh sách:** viền của Button secondary dùng `color.border.strong` ở trạng thái thường nhưng `color.action.secondary.border` khi hover. Có thể đổi dòng thường sang `color.action.secondary.border` cho thống nhất. Màu không đổi.

Có sáu token khác chưa xuất hiện trong danh sách, ví dụ `color.border.default` và `color.action.secondary.pressed`. Đừng vội xoá: danh sách còn thiếu một số trạng thái, nên không thấy ở đó chưa chắc là không ai dùng.

## Gửi trưởng nhóm

> Em đã rà cả bốn file. Không có token sai. Các màu trùng phần lớn chỉ trùng ở theme sáng, sang theme tối là khác nhau, nên gộp sẽ làm hỏng theme tối. Vài cặp trùng ở cả hai theme thì có vai trò khác nhau hoặc file đã ghi là cố ý. Chỉ có `shape.pill-radius` cần bỏ, đúng kế hoạch ở bản 4.0. Tuần này em kiểm tra xem còn chỗ nào dùng nó.

Nếu trưởng nhóm đã thấy chỗ nào hiển thị sai trên app, bạn hỏi xin màn hình cụ thể. Mình chỉ xem được file token, nên lỗi do code dùng nhầm token sẽ không hiện ra ở đây.
