#!/usr/bin/env python3
"""Tiny Python CLI Calculator."""

import sys
import argparse
import operator

# Module-level operations dict (created once, not on every call)
_OPERATIONS = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul,
    '/': operator.truediv,
}


def calculate(a: float, operator_str: str, b: float) -> float:
    """Perform basic arithmetic operation."""
    if operator_str not in _OPERATIONS:
        raise ValueError(f"Unknown operator: {operator_str}")

    return _OPERATIONS[operator_str](a, b)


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