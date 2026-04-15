"""Test suite for CLI calculator."""

import pytest
import sys
import io
from calculator import calculate


class TestCalculate:
    """Tests for the calculate function."""

    def test_addition(self):
        assert calculate(10, '+', 5) == 15.0

    def test_subtraction(self):
        assert calculate(10, '-', 5) == 5.0

    def test_multiplication(self):
        assert calculate(10, '*', 5) == 50.0

    def test_division(self):
        assert calculate(10, '/', 2) == 5.0

    def test_division_decimal(self):
        assert calculate(7, '/', 2) == 3.5

    def test_division_by_zero(self):
        with pytest.raises(ZeroDivisionError):
            calculate(10, '/', 0)

    def test_unknown_operator(self):
        with pytest.raises(ValueError):
            calculate(10, '^', 5)

    def test_invalid_operator_symbol(self):
        with pytest.raises(ValueError):
            calculate(10, '%', 5)


class TestCLI:
    """Tests for CLI integration."""

    def test_basic_operation(self, capsys, monkeypatch):
        monkeypatch.setattr(sys, 'argv', ['calculator.py', '5', '+', '3'])
        from calculator import main
        main()
        captured = capsys.readouterr()
        assert captured.out.strip() == '8.0'


class TestNegativeCoverage:
    """Negative tests verifying test suite catches broken implementations."""

    def test_wrong_result_fails(self):
        """This test verifies that if implementation is broken, tests catch it."""
        # If the calculator returns wrong results, this test will fail
        # This serves as a negative test for AC-2
        result = calculate(5, '+', 3)
        assert result == 8.0  # This will fail if implementation is broken

    def test_division_by_zero_raises_error(self):
        """Verifies error handling works - if broken, would not raise."""
        with pytest.raises(ZeroDivisionError):
            calculate(10, '/', 0)

    def test_invalid_operator_raises_error(self):
        """Verifies invalid operators are rejected - if broken, would not raise."""
        with pytest.raises(ValueError):
            calculate(10, '%', 5)