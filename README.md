# Tiny Python CLI Calculator
# @author: bbsee

A simple command-line calculator built in Python that performs basic arithmetic operations.

## Prerequisites

- Python 3.7+

## Installation

1. Clone the repository:

```bash
git clone <repository-url>
cd <repository-name>
```

2. Install dependencies (optional, for running tests):

```bash
pip install -r requirements.txt
```

3. Run the calculator:

```bash
python3 calculator.py
```

## Usage

```bash
python3 calculator.py <operand1> <operator> <operand2>
```

### Supported Operators

- `+` - Addition
- `-` - Subtraction
- `*` - Multiplication
- `/` - Division

### CLI Examples

```bash
# Addition
python3 calculator.py 10 + 5
# Output: 15.0

# Subtraction
python3 calculator.py 10 - 5
# Output: 5.0

# Multiplication
python3 calculator.py 10 '*' 5
# Output: 50.0

# Division
python3 calculator.py 10 / 2
# Output: 5.0

# Decimal results
python3 calculator.py 7 / 2
# Output: 3.5
```

### Library Usage (Code Snippets)

You can also use the calculator as a Python module in your code:

```python
# Import the calculate function
from calculator import calculate

# Basic operations
result = calculate(10, '+', 5)    # Returns: 15.0
result = calculate(10, '-', 5)    # Returns: 5.0
result = calculate(10, '*', 5)    # Returns: 50.0
result = calculate(10, '/', 5)    # Returns: 2.0

# Handle errors
try:
    result = calculate(10, '/', 0)
except ZeroDivisionError as e:
    print(f"Error: {e}")  # Output: Error: Cannot divide by zero

try:
    result = calculate(10, '^', 5)
except ValueError as e:
    print(f"Error: {e}")  # Output: Error: Unknown operator: ^

# Use in scripts
def add_numbers(a, b):
    return calculate(a, '+', b)

def compute_total(items):
    total = 0
    for price in items:
        total = calculate(total, '+', price)
    return total
```

### Error Handling

Invalid inputs are rejected with clear error messages:

```bash
# Division by zero
python3 calculator.py 10 / 0
# Error: Cannot divide by zero

# Unknown operator
python3 calculator.py 10 ^ 5
# Error: Unknown operator: ^
```

## Configuration Options

The calculator requires no configuration. All parameters are passed via command-line arguments:
- First operand (required): A number
- Operator (required): One of +, -, *, /
- Second operand (required): A number

## Testing

Run the test suite:

```bash
python3 -m pytest tests/ -v
```

## Project Structure

```
.
├── calculator.py           # Main CLI calculator implementation
│   ├── calculate(a, operator, b)  # Core function for arithmetic
│   └── main()              # CLI entry point
├── tests/
│   └── test_calculator.py  # Test suite (19 tests)
│       ├── TestCalculate   # Positive tests for operations (8 tests)
│       ├── TestCLI         # CLI integration tests (1 test)
│       ├── TestEdgeCases   # Edge cases & error handling (6 tests)
│       ├── TestLargeNumbers # Large/small number tests (3 tests)
│       └── TestCLIErrorHandling # CLI error handling (2 tests)
├── requirements.txt        # Python dependencies (pytest)
├── README.md              # This file
└── .gitignore            # Git ignore patterns
```

### File Descriptions

- **calculator.py**: Main implementation with `calculate()` function and CLI interface
- **tests/test_calculator.py**: Comprehensive test suite covering positive and negative cases
- **requirements.txt**: Contains `pytest>=7.0.0` for running tests
- **README.md**: Complete documentation with usage examples and code snippets

## Development

The calculator supports:
- Basic arithmetic: addition, subtraction, multiplication, division
- Error handling for invalid inputs
- Decimal precision (Python float)
- Exit codes: 0 for success, 1 for errors