"""Nút Quay lại và Tiến tới khi xem sản phẩm trên ứng dụng Tiki."""


class ProductBrowser:
    # Quản lý lịch sử điều hướng bằng hai ngăn xếp.
    # current() trả trang đang xem; back()/forward() trả trang sau khi bấm.
    # Nếu không còn trang để điều hướng, giữ nguyên trang hiện tại.
    def __init__(self, home):
        self._back = []
        self._forward = []
        self._current = home

    def current(self):
        return self._current

    def visit(self, page):
        # Mở trang mới: lưu trang hiện tại để có thể quay lại.
        self._back.append(self._current)
        self._current = page
        # Khi rẽ sang trang mới, lịch sử Tiến tới không còn hợp lệ.
        self._forward.clear()

    def back(self):
        # Không có trang cũ hơn: giữ nguyên trang hiện tại.
        if not self._back:
            return self._current

        # Chuyển trang hiện tại sang ngăn Tiến tới rồi lấy trang cũ ra.
        self._forward.append(self._current)
        self._current = self._back.pop()
        return self._current

    def forward(self):
        # Không có trang mới hơn: giữ nguyên trang hiện tại.
        if not self._forward:
            return self._current

        # Chuyển trang hiện tại sang ngăn Quay lại rồi lấy trang kế tiếp ra.
        self._back.append(self._current)
        self._current = self._forward.pop()
        return self._current


if __name__ == "__main__":
    b = ProductBrowser("Trang chủ")
    for page in ("Điện thoại", "iPhone 15", "Ốp lưng"):
        b.visit(page)
    print("Quay lại 2 lần:", b.back(), "->", b.back())
    print("Tiến tới:", b.forward())
    print("Quay lại:", b.back())
    b.visit("Sạc dự phòng")
    print("Mở trang mới rồi tiến tới:", b.forward())
    for _ in range(4):
        b.back()
    print("Quay lại 4 lần:", b.current())
