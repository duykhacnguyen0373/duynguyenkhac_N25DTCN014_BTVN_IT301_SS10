# PHÂN TÍCH LỖI – SlipStack

## 1. Chuỗi nút sau ba lần `push`

`push` chèn nút mới vào đầu chuỗi. Sau khi lần lượt push `PX01`, `PX02`, `PX03`, cấu trúc là:

```text
head
 |
 v
[PX03 | next] -> [PX02 | next] -> [PX01 | None]
```

`PX03` là phiếu trên cùng vì được in sau cùng.

Trong mã cũ, `pop()` chỉ đọc `self.head.value` rồi trả về, không thay đổi `head`. Vì vậy sau lần `pop` đầu tiên, `head` vẫn trỏ vào nút `PX03`. Lần `pop` tiếp theo lại đọc đúng nút đó nên tiếp tục trả về `PX03`. `_size` cũng không giảm nên luôn báo 3.

## 2. Sửa `pop` đúng thứ tự

```python
value = self.head.value
self.head = self.head.next
self._size -= 1
return value
```

Thứ tự quan trọng:
1. Đọc và giữ giá trị của nút đầu.
2. Chuyển `head` sang nút kế tiếp.
3. Giảm `_size`.
4. Trả giá trị đã lưu.

Nếu chuyển `head` trước rồi mới đọc `self.head.value`, chương trình sẽ đọc giá trị của nút kế tiếp (trả nhầm `PX02` thay vì `PX03`). Nếu vừa chuyển `head` rồi mới cố đọc nút cũ thông qua `self.head`, ta đã mất đường truy cập trực tiếp đến nút cần lấy.

## 3. Nút PX03 cũ sau `pop`

Sau khi `head = self.head.next`, chuỗi còn được truy cập từ `head` bắt đầu ở `PX02`. Nếu không còn biến hay đối tượng nào khác giữ tham chiếu tới nút `PX03`, nút đó trở thành đối tượng không còn được tham chiếu. Bộ thu gom rác của Python có thể thu hồi bộ nhớ của nó. Giá trị `PX03` vẫn được giữ trong biến cục bộ `value` đủ lâu để `pop()` trả về.

## 4. Vì sao `peek()` không được trả `None` khi rỗng?

Đặc tả yêu cầu chồng rỗng phải báo `IndexError("ngăn xếp rỗng")`. `None` có thể bị hiểu nhầm là một kết quả hợp lệ. Ví dụ, màn hình quầy nhận `None` rồi hiển thị “phiếu: None” hoặc coi đó là mã phiếu chưa đồng bộ, thay vì thông báo rõ rằng chồng đã hết phiếu. Vì vậy `peek()` phải kiểm tra rỗng và raise đúng lỗi.

## 5. Độ phức tạp

| Phương thức | Big-O | Lý do |
|---|---:|---|
| `push` | O(1) | Tạo một nút, nối vào `head`, tăng bộ đếm |
| `pop` | O(1) | Đọc nút đầu, dời `head`, giảm bộ đếm |
| `peek` | O(1) | Đọc trực tiếp giá trị ở `head` |
| `size` | O(1) | Trả về `_size`, không duyệt chuỗi |

Cần `_size` để lấy số phiếu trong O(1). Nếu mỗi lần gọi `size()` phải đi qua toàn bộ chuỗi để đếm nút thì thao tác đó là O(n), gây chậm khi chồng có nhiều phiếu.

## 6. Bốn bộ dữ liệu kiểm thử

1. **Chồng có một phiếu:** push `PX10`; `size()` là 1, `peek()` là `PX10`; `pop()` trả `PX10`; sau đó `is_empty()` là `True`, `size()` là 0.
2. **Pop trên chồng rỗng:** `pop()` phát sinh `IndexError` với nội dung `ngăn xếp rỗng`; trạng thái vẫn rỗng, size vẫn 0.
3. **Push sau khi pop hết:** push `PX10`, pop lấy `PX10`, sau đó push `PX11`; `peek()` trả `PX11`, size là 1, pop tiếp trả `PX11`.
4. **Peek hai lần liên tiếp:** push `PX20`; hai lần `peek()` đều trả `PX20`; size vẫn là 1 và lần `pop()` sau đó vẫn trả `PX20`.

## 7. So sánh với `ArrayStack` (list, đỉnh ở cuối)

| Tiêu chí | `SlipStack` (chuỗi nút) | `ArrayStack` (list, đỉnh cuối) |
|---|---|---|
| `push` | O(1) | O(1) khấu hao; đôi lúc O(n) khi list tăng dung lượng |
| `pop` | O(1) | O(1) |
| `peek` | O(1) | O(1) |
| `size` | O(1) nếu lưu bộ đếm | O(1) với `len(list)` |
| Bộ nhớ thêm | Mỗi nút có `value` và tham chiếu `next`; có chi phí đối tượng/tham chiếu cho từng phiếu | Lưu các tham chiếu trong mảng liên tục; có thể có dung lượng dự phòng khi cấp phát |
| Đặc điểm | Không cần dời phần tử; cấp phát từng nút | Truy cập cuối nhanh, thường gọn và thân thiện cache hơn; có thể cấp phát lại mảng |

Cả hai cách đều có các thao tác ngăn xếp O(1) theo cách cài đặt phù hợp. Bài này yêu cầu dùng chuỗi nút nên không dùng list để lưu phiếu.
