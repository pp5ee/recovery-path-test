# @author: bbsee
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


class TestEdgeCases:
    """Edge cases and error handling."""

    def test_zero_operands(self):
        assert calculate(0, '+', 0) == 0
        assert calculate(0, '-', 5) == -5
        assert calculate(0, '*', 100) == 0
        assert calculate(0, '/', 5) == 0

    def test_negative_operands(self):
        assert calculate(-5, '+', 3) == -2
        assert calculate(-10, '+', -5) == -15
        assert calculate(5, '-', 10) == -5
        assert calculate(-10, '-', 5) == -15
        assert calculate(-2, '*', 3) == -6
        assert calculate(-2, '*', -3) == 6

    def test_division_precision(self):
        assert calculate(10, '/', 4) == 2.5
        assert isinstance(calculate(1, '/', 3), float)

    def test_division_by_zero_error(self):
        with pytest.raises(ZeroDivisionError):
            calculate(10, '/', 0)

    def test_operator_validation(self):
        with pytest.raises(ValueError, match="Unknown operator"):
            calculate(10, '^', 5)
        with pytest.raises(ValueError):
            calculate(10, 'invalid', 5)


class TestLargeNumbers:
    """Tests for large number handling."""

    def test_large_numbers(self):
        assert calculate(1e15, '+', 1e15) == 2e15
        assert calculate(1e15, '*', 2) == 2e15

    def test_small_numbers(self):
        assert calculate(1e-10, '+', 1e-10) == 2e-10
        # Use approximate comparison due to floating point precision
        result = calculate(1e-10, '*', 1e-10)
        assert abs(result - 1e-20) < 1e-21

    def test_floating_point_precision(self):
        # Test that floating point arithmetic maintains reasonable precision
        result = calculate(0.1, '+', 0.2)
        assert abs(result - 0.3) < 1e-10


class TestCLIErrorHandling:
    """Tests for CLI error handling."""

    def test_missing_arguments(self, capsys, monkeypatch):
        monkeypatch.setattr(sys, 'argv', ['calculator.py', '5', '+'])
        from calculator import main
        with pytest.raises(SystemExit):
            main()

    def test_invalid_number_format(self, capsys, monkeypatch):
        monkeypatch.setattr(sys, 'argv', ['calculator.py', 'abc', '+', '5'])
        from calculator import main
        with pytest.raises(SystemExit):
            main()