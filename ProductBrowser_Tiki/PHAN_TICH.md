# PHÂN TÍCH – ProductBrowser

## 1. Phân tích lỗi của mã Legacy

Quy ước: phần tử bên phải của mỗi danh sách là đỉnh ngăn xếp (phần tử được `pop()` tiếp theo).

Ký hiệu:
- `B`: ngăn quay lại (`_back`)
- `F`: ngăn tiến tới (`_forward`)
- `C`: trang đang xem (`_current`)

### Chạy tay mã cũ

| Thao tác | C | B | F | Nhận xét |
|---|---|---|---|---|
| Khởi tạo | Trang chủ | `[]` | `[]` | |
| `visit("Điện thoại")` | Điện thoại | `[Trang chủ]` | `[]` | |
| `visit("iPhone 15")` | iPhone 15 | `[Trang chủ, Điện thoại]` | `[]` | |
| `visit("Ốp lưng")` | Ốp lưng | `[Trang chủ, Điện thoại, iPhone 15]` | `[]` | |
| `back()` lần 1 | iPhone 15 | `[Trang chủ, Điện thoại]` | `[Ốp lưng]` | |
| `back()` lần 2 | Điện thoại | `[Trang chủ]` | `[Ốp lưng, iPhone 15]` | |
| `forward()` | iPhone 15 | `[Trang chủ]` | `[Ốp lưng]` | Mã cũ không đưa Điện thoại vào B |
| `back()` | Trang chủ | `[]` | `[Ốp lưng, iPhone 15]` | Sai: lẽ ra phải về Điện thoại |

**Vì sao dòng thứ tư sai?** Trong `forward()` cũ, chương trình chỉ `pop()` trang từ `_forward` rồi gán vào `_current`. Trang đang xem trước khi chuyển (Điện thoại) bị bỏ mất, không được đưa vào `_back`. Vì vậy lần `back()` sau đó lấy Trang chủ thay vì Điện thoại.

### Sửa `forward()` và chạy lại đoạn này

Trước khi lấy trang từ `_forward`, cần đưa trang hiện tại vào `_back`:

```python
def forward(self):
    if not self._forward:
        return self._current
    self._back.append(self._current)
    self._current = self._forward.pop()
    return self._current
```

Diễn biến sau khi sửa:
- Trước `forward()`: `C = Điện thoại`, `B = [Trang chủ]`, `F = [Ốp lưng, iPhone 15]`.
- `forward()` cất Điện thoại vào B, rồi lấy iPhone 15 từ F.
- Sau `forward()`: `C = iPhone 15`, `B = [Trang chủ, Điện thoại]`, `F = [Ốp lưng]`.
- `back()` tiếp theo lấy Điện thoại ra. Kết quả đúng.

## 2. Vì sao mở trang mới vẫn tiến tới được? Sửa `visit()`

Khi người dùng đã quay lại một trang rồi mở một trang mới, họ đã rẽ sang một nhánh lịch sử khác. Các trang ở ngăn tiến tới thuộc nhánh cũ nên phải bị xóa.

Thêm dòng `self._forward.clear()` vào cuối `visit()`:

```python
def visit(self, page):
    self._back.append(self._current)
    self._current = page
    self._forward.clear()
```

Sau khi mở `Sạc dự phòng`, `_forward` rỗng. Vì vậy bấm `forward()` không thể quay về iPhone 15 mà phải giữ nguyên `Sạc dự phòng`.

## 3. Vì sao quay lại ở Trang chủ báo lỗi? Sửa `back()`

Mã cũ gọi `self._back.pop()` mà không kiểm tra ngăn xếp. Khi `_back` rỗng, Python phát sinh `IndexError: pop from empty list`.

Theo đặc tả, hết trang để quay lại thì phải giữ nguyên trang hiện tại. Do đó kiểm tra `_back` trước khi `pop()`:

```python
def back(self):
    if not self._back:
        return self._current
    self._forward.append(self._current)
    self._current = self._back.pop()
    return self._current
```

## 4. Kết quả chạy tay với cả ba phương thức đã sửa

| Thao tác | C | B | F |
|---|---|---|---|
| Khởi tạo | Trang chủ | `[]` | `[]` |
| Mở Điện thoại | Điện thoại | `[Trang chủ]` | `[]` |
| Mở iPhone 15 | iPhone 15 | `[Trang chủ, Điện thoại]` | `[]` |
| Mở Ốp lưng | Ốp lưng | `[Trang chủ, Điện thoại, iPhone 15]` | `[]` |
| Quay lại lần 1 | iPhone 15 | `[Trang chủ, Điện thoại]` | `[Ốp lưng]` |
| Quay lại lần 2 | Điện thoại | `[Trang chủ]` | `[Ốp lưng, iPhone 15]` |
| Tiến tới | iPhone 15 | `[Trang chủ, Điện thoại]` | `[Ốp lưng]` |
| Quay lại | Điện thoại | `[Trang chủ]` | `[Ốp lưng, iPhone 15]` |
| Mở Sạc dự phòng | Sạc dự phòng | `[Trang chủ, Điện thoại]` | `[]` |
| Tiến tới | Sạc dự phòng | `[Trang chủ, Điện thoại]` | `[]` |
| Quay lại lần 1 | Điện thoại | `[Trang chủ]` | `[Sạc dự phòng]` |
| Quay lại lần 2 | Trang chủ | `[]` | `[Sạc dự phòng, Điện thoại]` |
| Quay lại lần 3 | Trang chủ | `[]` | `[Sạc dự phòng, Điện thoại]` |
| Quay lại lần 4 | Trang chủ | `[]` | `[Sạc dự phòng, Điện thoại]` |

Kết quả in ra:

```text
Quay lại 2 lần: iPhone 15 -> Điện thoại
Tiến tới: iPhone 15
Quay lại: Điện thoại
Mở trang mới rồi tiến tới: Sạc dự phòng
Quay lại 4 lần: Trang chủ
```

## 5. So sánh với `DescriptionEditor` (bài hoàn tác)

Hai lớp đều dùng hai ngăn xếp để chuyển đổi giữa trạng thái hiện tại và trạng thái trước/sau.

| ProductBrowser | DescriptionEditor |
|---|---|
| `visit(page)` | Thực hiện chỉnh sửa mới |
| `back()` | `undo()` – hoàn tác |
| `forward()` | `redo()` – làm lại |
| `_back` | Ngăn lưu lịch sử để hoàn tác |
| `_forward` | Ngăn lưu lịch sử để làm lại |
| `visit()` xóa `_forward` | Chỉnh sửa mới xóa ngăn redo |

Điểm giống nhau: khi chuyển trạng thái, trạng thái hiện tại phải được lưu vào ngăn đối diện trước khi lấy trạng thái đích ra. Khi có thao tác mới sau khi undo/back, lịch sử redo/forward cũ phải bị xóa.

## 6. Bốn bộ dữ liệu kiểm thử

1. **Quay lại khi chưa mở trang nào**
   - Khởi tạo `ProductBrowser("Trang chủ")`.
   - Gọi `back()`.
   - Mong đợi: trả về `"Trang chủ"`; không có ngoại lệ; B và F vẫn rỗng.

2. **Tiến tới khi chưa quay lại**
   - Khởi tạo `ProductBrowser("Trang chủ")`.
   - Gọi `forward()`.
   - Mong đợi: trả về `"Trang chủ"`; không có ngoại lệ; B và F vẫn rỗng.

3. **Quay lại hết rồi tiến tới hết**
   - Mở lần lượt A, B; gọi `back()` hai lần; gọi `back()` thêm lần nữa; gọi `forward()` ba lần.
   - Mong đợi: sau hai lần back đang ở Trang chủ; lần back dư vẫn ở Trang chủ. Hai lần forward lần lượt đến A rồi B; lần forward dư vẫn ở B.

4. **Mở trang mới xen giữa**
   - Mở A, B; back về A; mở C; gọi `forward()`.
   - Mong đợi: vẫn ở C vì `visit("C")` đã xóa lịch sử tiến tới của nhánh cũ.

## 7. Độ phức tạp Big-O

| Phương thức | Độ phức tạp | Giải thích |
|---|---|---|
| `visit(page)` | O(n) trong trường hợp xấu với `list.clear()` | `append` là O(1) khấu hao, gán là O(1), nhưng `clear()` giải phóng n phần tử của ngăn tiến tới nên có thể là O(n). |
| `back()` | O(1) | Kiểm tra rỗng, `append` và `pop` ở cuối list đều O(1) khấu hao. |
| `forward()` | O(1) | Kiểm tra rỗng, `append` và `pop` ở cuối list đều O(1) khấu hao. |

**Lưu ý:** Nếu `_forward` đang rỗng thì `clear()` không có phần tử để xóa; tuy nhiên xét tổng quát theo kích thước ngăn tiến tới, `visit()` có thể tốn O(n). Hai thao tác điều hướng dùng `pop()` ở cuối list nên không cần dịch chuyển các phần tử như `pop(0)`.
