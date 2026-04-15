# Tiny Python CLI Calculator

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

### Examples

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
├── tests/
│   └── test_calculator.py  # Test suite with positive and negative tests
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Development

The calculator supports:
- Basic arithmetic: addition, subtraction, multiplication, division
- Error handling for invalid inputs
- Decimal precision (Python float)
- Exit codes: 0 for success, 1 for errors