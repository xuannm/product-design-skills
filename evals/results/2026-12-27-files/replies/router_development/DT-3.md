**Bộ token này không sai cả chục chỗ. Mình không tìm thấy token nào sai, và chỉ có một token nên bỏ: `shape.pill-radius`.** Phần lớn những cái "cùng một màu" là cố ý, gộp lại sẽ làm hỏng theme tối đang chạy thật.

Mình đã rà cả 4 file: mọi tham chiếu đều trỏ đúng, hai theme có đủ 43 token cùng tên, thang màu và khoảng cách đều đặn. Mọi cặp chữ/nền trong danh sách component đạt từ 4,5:1 ở cả hai theme (trừ chữ của nút bị tắt, vốn không bắt buộc).

## Việc cần làm

| | Ở đâu | Làm gì | Màn hình có đổi không |
|---|---|---|---|
| 1 | `shape.pill-radius` (cả hai theme) | Đã được ghi là sắp bỏ, thay bằng `shape.chip-radius`. Tuần này: tìm trong code và Figma, chỗ nào còn dùng thì đổi sang `shape.chip-radius`. Xoá khỏi cả hai file ở bản 4.0 như ghi chú, đừng xoá trước khi tìm xong | Không, cùng giá trị |
| 2 (nên làm) | `components.csv`, Button secondary, border, default | Đang dùng `color.border.strong`, còn trạng thái hover dùng `color.action.secondary.border`. Đổi default sang `color.action.secondary.border` để sau này sửa một chỗ là đủ | Không, cùng màu |

## Trùng màu nhưng phải giữ

**Giống ở theme sáng, khác ở theme tối. Gộp là hỏng theme tối:**

| Cặp token | Nếu gộp |
|---|---|
| `color.surface.default` / `color.surface.raised` | Thẻ và sheet mất độ nổi trên nền tối |
| `color.text.link` / `color.action.primary.default` | Link trên nền tối tụt từ 7,8:1 xuống 2,8:1, khó đọc |
| `color.action.danger.hover` / `color.status.danger.text` | Chữ báo lỗi trên nền đỏ tối còn khoảng 2:1, gần như không đọc được |
| `color.action.danger.default` / `color.status.danger.border` | Viền lỗi ở theme tối bị chìm (5,3:1 xuống 2,8:1) |
| `color.border.focus` / `color.status.info.border` | Viền focus đổi màu theo banner thông tin |

**Giống ở cả hai theme, nhưng khác việc:**

| Cặp token | Vì sao giữ |
|---|---|
| `color.text.on-action` / `color.text.on-danger` | File ghi rõ: tách ra vì màu đỏ có thể đổi riêng |
| `color.action.primary.hover` / `color.action.primary.focus` | File ghi rõ: giống nhau có chủ ý |
| `color.border.strong` / `color.action.secondary.border` | Cái sau chỉ trỏ về cái trước, không phải màu chép lại |
| `color.surface.raised` / `color.action.secondary.default` | Một cái là nền thẻ, một cái là nền nút |
| `color.border.subtle` / `color.action.primary.disabled` | Một cái là đường kẻ, một cái là nút bị tắt |
| `color.surface.default` / `color.text.inverse`, `color.surface.inverse` / `color.text.default` | Một cái là nền, một cái là chữ |

`color.surface.overlay` có giá trị giống hệt nhau ở hai theme cũng là đúng, file có ghi chú. Các số trùng trong core (`space.2` và `radius.md` đều 8px) cũng vậy: một cái là khoảng cách, một cái là góc bo.

## Đừng xoá chỉ vì không thấy trong danh sách
`color.border.default`, `color.action.primary.focus`, `color.action.secondary.pressed` và viền của info, success, warning không có trong `components.csv`. Danh sách chỉ có 47 dòng nên chưa chắc là không ai dùng. Muốn bỏ thì phải tìm trong code trước.

## Gửi trưởng nhóm
> Em đã rà cả bộ. Nhiều token cùng màu ở theme sáng nhưng khác nhau ở theme tối, gộp lại là hỏng theme tối. Không có token nào sai. Chỉ có `shape.pill-radius` cần bỏ, theo đúng kế hoạch ở bản 4.0. Nếu anh/chị thấy màn hình nào sai màu thì gửi em, em kiểm tra chỗ đó.

Nếu trưởng nhóm có ví dụ cụ thể thì nên xin ngay: mình chỉ xem được file token, nên lỗi do code hay Figma dùng sai token sẽ không hiện ở đây. Một chỗ đáng nhìn bằng mắt là nút chính ở theme tối: chữ trên nút đọc tốt (5,0:1), nhưng nền nút hơi chìm so với nền trang (2,8:1). Đây là lựa chọn thiết kế, không phải token sai.
