**Bộ token này không sai chỗ nào, và chưa có token nào nên gộp hay xoá ngay trong tuần này.** Trưởng nhóm nhìn đúng là có nhiều cái cùng màu, nhưng cùng màu không có nghĩa là trùng: mỗi token giữ một vai trò riêng, và nhiều cặp chỉ giống nhau ở theme sáng.

Mình đã dò hết 43 token của mỗi theme và đo tương phản mọi cặp màu trong danh sách component:

- Hai theme có đủ và đúng cùng một bộ tên.
- Không token nào trỏ vào chỗ không tồn tại.
- Component không dùng thẳng màu core hay mã màu gõ tay.
- Chữ đều đạt từ 4,5 trở lên ở cả hai theme (thấp nhất 4,68 ở sáng, 4,98 ở tối). Riêng chữ trên nút bị tắt thì mờ hơn, nhưng loại này không có mức bắt buộc.

## Việc có thể làm

| Token / chỗ | Làm gì | Khi nào |
|---|---|---|
| `shape.pill-radius` | Xoá. Đã đánh dấu bỏ, thay bằng `shape.chip-radius`, và không component nào trong danh sách dùng | **Ở bản 4.0**, như ghi chú trong file. Trước đó tìm trong code xem còn chỗ nào gọi không |
| Danh sách component: Button secondary, border, default | Đổi `color.border.strong` thành `color.action.secondary.border`, cho giống dòng hover | Tuỳ chọn. Màu không đổi; chỉ để sau này sửa viền nút thì cả hai trạng thái đổi cùng nhau |

## Nhìn giống trùng, nhưng giữ nguyên

| Token | Vì sao giống | Vì sao giữ |
|---|---|---|
| `color.surface.default`, `color.surface.raised` | Sáng: cùng trắng | Tối: hai màu khác nhau (`#2E2B29`, `#44413D`). Gộp là thẻ chìm mất vào nền ở theme tối |
| `color.text.link`, `color.action.primary.default` | Sáng: cùng `#B3532A` | Tối: link phải sáng hơn. Gộp thì link chỉ còn 2,80, khó đọc |
| `color.text.on-action`, `color.text.on-danger` | Trắng ở cả hai theme | File ghi rõ: tách ra vì màu đỏ có thể đổi riêng |
| `color.action.primary.hover`, `color.action.primary.focus` | Cùng màu ở cả hai theme | File ghi là giống có chủ ý. Danh sách chưa có component nào dùng `focus`, nên hỏi dev trước khi nghĩ tới chuyện bỏ |
| `color.border.strong`, `color.action.secondary.border` | Cái sau trỏ vào cái trước | Một cái là viền chung, một cái là viền riêng của nút phụ |
| `color.surface.raised`, `color.action.secondary.default` | Cùng màu ở cả hai theme | Nền thẻ và nền nút: đổi màu thẻ không nên kéo theo nút |
| `color.border.subtle`, `color.action.primary.disabled` | Cùng màu ở cả hai theme | Đường kẻ và nền nút bị tắt |
| `color.text.default`, `color.surface.inverse` | Cùng màu ở cả hai theme | Một cái là chữ, một cái là nền tooltip |
| `color.surface.default`, `color.text.inverse` | Cùng màu ở cả hai theme | Một cái là nền trang, một cái là chữ trên tooltip |
| `color.surface.overlay` | Cùng giá trị ở hai theme, ghi thẳng mã màu | Có chủ ý theo ghi chú. Màu này trong suốt 56%, core không có màu tương ứng |
| `space.3`, `radius.lg`, `font.size.xs` và các số giống nhau khác trong core | Cùng 12px | Khoảng cách, bo góc và cỡ chữ là ba thang khác nhau |

Hai theme đang chạy thật, nên gộp bây giờ là phải sửa code mà người dùng không được lợi gì, lại dễ hỏng theme tối.

## Gửi trưởng nhóm

> Em đã rà hết: không có token sai. Các màu giống nhau là do nhiều vai trò cùng trỏ về một màu gốc, để sau này đổi từng vai trò mà không ảnh hưởng chỗ khác. Chỉ có `shape.pill-radius` là thừa, và đã có lịch bỏ ở bản 4.0.

Nếu vẫn muốn dùng tuần này cho bộ token, việc đáng làm nhất là viết mô tả ngắn cho các cặp ở bảng trên chưa có ghi chú, ví dụ `color.action.secondary.default`: "Nền nút phụ. Không dùng cho thẻ." Người sau nhìn vào sẽ không tưởng là trùng nữa.

Nếu trưởng nhóm đã thấy lỗi cụ thể trên màn hình, gửi mình ảnh. Khi đó khả năng cao là code không khớp với token, còn trong bốn file này thì không có lỗi.

*Mình chỉ xem file, chưa xem app và code. Có áp dụng phần chung của gói thương mại điện tử; gói này không có mục riêng cho token.*
