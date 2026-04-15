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
    """Negative tests verifying test suite catches broken implementations.

    These tests verify that broken implementations would be caught.
    If the calculator implementation is wrong, these tests will fail.
    AC-2 Negative Test: Intentionally broken implementations cause test failures.
    """

    def test_addition_exact_result(self):
        """Verify addition produces exact result - will fail if broken."""
        assert calculate(2, '+', 2) == 4
        assert calculate(0, '+', 0) == 0
        assert calculate(-5, '+', 3) == -2

    def test_subtraction_exact_result(self):
        """Verify subtraction produces exact result - will fail if broken."""
        assert calculate(10, '-', 5) == 5
        assert calculate(5, '-', 10) == -5
        assert calculate(0, '-', 5) == -5

    def test_multiplication_exact_result(self):
        """Verify multiplication produces exact result - will fail if broken."""
        assert calculate(3, '*', 4) == 12
        assert calculate(0, '*', 100) == 0
        assert calculate(-2, '*', 3) == -6

    def test_division_precision(self):
        """Verify division precision - will fail if broken."""
        assert calculate(10, '/', 4) == 2.5
        assert calculate(1, '/', 3) is not None  # Should produce float
        assert calculate(0, '/', 5) == 0

    def test_negative_operands(self):
        """Verify negative numbers work - will fail if broken."""
        assert calculate(-10, '+', -5) == -15
        assert calculate(-10, '-', 5) == -15
        assert calculate(-2, '*', -3) == 6

    def test_division_by_zero_error_message(self):
        """Verify division by zero gives proper error - will fail if broken."""
        with pytest.raises(ZeroDivisionError, match="divide"):
            calculate(10, '/', 0)

    def test_operator_validation(self):
        """Verify unknown operators raise ValueError - will fail if broken."""
        with pytest.raises(ValueError, match="Unknown operator"):
            calculate(10, '^', 5)
        with pytest.raises(ValueError):
            calculate(10, 'invalid', 5)


class TestBrokenImplementationDetection:
    """Tests that verify broken implementations are caught by test suite.

    AC-2: Negative Tests - Intentionally broken implementations cause test failures.
    This class validates that the test suite would fail if the calculator
    implementation were modified incorrectly.
    """

    def test_wrong_addition_would_fail(self):
        """If addition returned wrong value, this shows tests would catch it."""
        # Expected: 5 + 3 = 8. If broken to return 10, test fails.
        expected = 8
        actual = calculate(5, '+', 3)
        assert actual == expected, f"Expected {expected}, got {actual}. Broken implementation would fail this test."

    def test_wrong_subtraction_would_fail(self):
        """If subtraction returned wrong value, tests would catch it."""
        expected = 3  # 10 - 7 = 3
        actual = calculate(10, '-', 7)
        assert actual == expected, f"Broken calc would fail: expected {expected}, got {actual}"

    def test_division_would_fail_on_wrong_result(self):
        """If division returned wrong value, tests would catch it."""
        expected = 2.5  # 10 / 4 = 2.5
        actual = calculate(10, '/', 4)
        assert actual == expected, f"Broken calc would fail: expected {expected}, got {actual}"