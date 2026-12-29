**Không có token nào sai, và tuần này không nên gộp hay xoá token nào.** Đúng là nhiều token cùng một màu, nhưng đó là cùng giá trị chứ không cùng việc. Gộp lại sẽ làm hỏng theme tối đang chạy.

Mình đã rà cả bốn file:
- Mọi tham chiếu đều ra giá trị, đúng loại. Hai theme có cùng 43 tên, không thiếu bên nào.
- Trong core không có hai màu nào trùng nhau.
- Mọi cặp chữ và nền trong danh sách component đều đạt tương phản 4.5:1 ở cả hai theme (thấp nhất 4.68 ở sáng, 4.98 ở tối). Riêng chữ nút bị khoá thấp hơn, và chuẩn tương phản cho phép điều đó.

## Chỉ trùng ở theme sáng: gộp là hỏng (các cặp dễ nhầm nhất)

| Token | Theme sáng | Theme tối |
|---|---|---|
| `color.surface.default` / `color.surface.raised` | đều trắng | `neutral.900` / `neutral.800`. Gộp thì thẻ và sheet chìm vào nền |
| `color.text.link` / `color.action.primary.default` | đều `brand.600` | `brand.300` / `brand.600`. Gộp về màu nút thì chữ link còn 2.80, khó đọc |
| `color.border.focus` / `color.status.info.border` | đều `blue.600` | `blue.300` / `blue.400` |
| `color.action.danger.default` / `color.status.danger.border` | đều `red.600` | `red.600` / `red.400` |

## Trùng ở cả hai theme: vẫn giữ

| Token | Vì sao giữ |
|---|---|
| `color.text.on-action` / `color.text.on-danger` | File ghi rõ: tách vì màu đỏ có thể đổi riêng |
| `color.action.primary.hover` / `color.action.primary.focus` | File ghi rõ: giống nhau có chủ ý |
| `color.border.strong` / `color.action.secondary.border` | Token sau trỏ vào token trước, đổi một chỗ là đủ |
| `color.surface.raised` / `color.action.secondary.default` | Nền thẻ và nền nút phụ |
| `color.border.subtle` / `color.action.primary.disabled` | Đường kẻ và nền nút bị khoá |
| `color.surface.inverse` / `color.text.default` | Một bên là nền, một bên là chữ |
| `color.surface.default` / `color.text.inverse` | Một bên là nền, một bên là chữ |
| `shape.chip-radius` / `shape.pill-radius` | `pill-radius` là tên cũ, đã đánh dấu bỏ từ bản 4.0 |

`color.surface.overlay` ghi màu trực tiếp và giống nhau ở hai theme. File cũng ghi là có chủ ý, nên để nguyên.

## Token duy nhất sẽ xoá, nhưng chưa phải bây giờ

`shape.pill-radius`: xoá ở bản 4.0 như đã hẹn. Trước đó, tìm trong code xem còn chỗ nào dùng thì đổi sang `shape.chip-radius`. Danh sách component không còn dòng nào dùng nó, nhưng mình không thấy code nên chưa chắc được.

Tương tự, đừng xoá token chỉ vì nó vắng mặt trong danh sách component (ví dụ `color.border.default`, `color.action.secondary.pressed`). Code đang chạy có thể vẫn dùng.

## Nếu muốn làm gì đó trong tuần này (không bắt buộc)

Thêm `$description` một dòng cho các cặp trùng chưa có ghi chú, ví dụ `color.border.subtle`: "Đường kẻ nhẹ. Không dùng làm nền nút bị khoá." Không đổi giao diện, và lần sau người khác nhìn vào sẽ không tưởng là lỗi.

## Gửi trưởng nhóm

> Em đã rà hết hai theme: không có token sai. Các token cùng màu là cố ý, vì mỗi cái một việc và nhiều cặp chỉ giống nhau ở theme sáng. Ví dụ gộp màu link với màu nút thì link ở theme tối sẽ khó đọc. Chỉ có `shape.pill-radius` là tên cũ, sẽ bỏ ở bản 4.0 như đã hẹn.
