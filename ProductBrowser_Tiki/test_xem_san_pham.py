from xem_san_pham import ProductBrowser


def test_back_when_no_previous_page_keeps_home():
    browser = ProductBrowser("Trang chủ")
    assert browser.back() == "Trang chủ"
    assert browser.current() == "Trang chủ"


def test_forward_when_no_forward_page_keeps_home():
    browser = ProductBrowser("Trang chủ")
    assert browser.forward() == "Trang chủ"
    assert browser.current() == "Trang chủ"


def test_back_and_forward_until_both_histories_are_exhausted():
    browser = ProductBrowser("Trang chủ")
    browser.visit("A")
    browser.visit("B")

    assert browser.back() == "A"
    assert browser.back() == "Trang chủ"
    assert browser.back() == "Trang chủ"

    assert browser.forward() == "A"
    assert browser.forward() == "B"
    assert browser.forward() == "B"


def test_visiting_new_page_clears_forward_history():
    browser = ProductBrowser("Trang chủ")
    browser.visit("A")
    browser.visit("B")
    assert browser.back() == "A"

    browser.visit("C")
    assert browser.forward() == "C"
    assert browser.current() == "C"
    assert browser.back() == "A"
