import pytest
from calculator import add, multiply, divide

# ─── 덧셈 ───────────────────────────
class TestAdd:
    def test_add_positive(self):
        assert add(2, 3) == 5

    def test_add_negative(self):
        assert add(-1, -2) == -3

    def test_add_zero(self):
        assert add(5, 0) == 5


class TestMultiply:
    def test_multiply_positive(self):
        assert multiply(2, 3) == 6
    def test_multiply_negative(self):
        assert multiply(-1, -2) == 2
    def test_multiply_negative(self):
        assert multiply(3, 0) == 0

class TestDivide:
    def test_divide_basic(self):
        assert divide(10, 2) == 5.0

    def test_divide_float_result(self):
        assert divide(7, 2) == 3.5

    def test_divide_by_zero_raises(self):
        with pytest.raises(ValueError):
            divide(5, 0)