import pytest

from chong_phieu import SlipStack


def test_one_slip():
    stack = SlipStack()
    stack.push("PX10")
    assert stack.size() == 1
    assert stack.peek() == "PX10"
    assert stack.pop() == "PX10"
    assert stack.is_empty() is True
    assert stack.size() == 0


def test_pop_empty_raises_exact_error():
    stack = SlipStack()
    with pytest.raises(IndexError, match="^ngăn xếp rỗng$"):
        stack.pop()


def test_push_after_stack_becomes_empty():
    stack = SlipStack()
    stack.push("PX10")
    assert stack.pop() == "PX10"
    stack.push("PX11")
    assert stack.peek() == "PX11"
    assert stack.size() == 1
    assert stack.pop() == "PX11"


def test_peek_twice_does_not_remove_slip():
    stack = SlipStack()
    stack.push("PX20")
    assert stack.peek() == "PX20"
    assert stack.peek() == "PX20"
    assert stack.size() == 1
    assert stack.pop() == "PX20"
