#!/usr/bin/env python3
"""Tiny Python CLI Calculator."""

import sys
import argparse


def calculate(a: float, operator: str, b: float) -> float:
    """Perform basic arithmetic operation."""
    operations = {
        '+': lambda x, y: x + y,
        '-': lambda x, y: x - y,
        '*': lambda x, y: x * y,
        '/': lambda x, y: x / y if y != 0 else None,
    }

    if operator not in operations:
        raise ValueError(f"Unknown operator: {operator}")

    result = operations[operator](a, b)
    if result is None:
        raise ZeroDivisionError("Cannot divide by zero")

    return result


def main():
    parser = argparse.ArgumentParser(description="Tiny Python CLI Calculator")
    parser.add_argument("a", type=float, help="First operand")
    parser.add_argument("operator", type=str, help="Operator (+, -, *, /)")
    parser.add_argument("b", type=float, help="Second operand")

    args = parser.parse_args()

    try:
        result = calculate(args.a, args.operator, args.b)
        print(result)
    except (ValueError, ZeroDivisionError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()