import pytest
from calculator import add, subtract, multiply

# ─── 덧셈 ───────────────────────────
class TestAdd:
    def test_add_positive(self):
        assert add(2, 3) == 5

    def test_add_negative(self):
        assert add(-1, -2) == -3

    def test_add_zero(self):
        assert add(5, 0) == 5
        
# ─── 뺄셈 ────────────────────────────────
class TestSubtract:
    def test_subtract_basic(self):
        assert subtract(10, 4) == 6

    def test_subtract_negative_result(self):
        assert subtract(3, 7) == -4

# ─── 곱셈 ────────────────────────────────
class TestMultiply:
    def test_multiply_positive(self):
        assert multiply(2, 3) == 6
    def test_multiply_negative(self):
        assert multiply(-1, -2) == 2
    def test_multiply_negative(self):
        assert multiply(3, 0) == 0
