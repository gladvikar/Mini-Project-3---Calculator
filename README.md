# Mini-Project-3---Calculator

# Simple Calculator

A simple Python command-line calculator that performs basic and intermediate arithmetic operations with input validation and calculation history.

## Project Description

This program provides an interactive menu in the terminal where users can choose an operation, enter two numbers, and instantly view the result.

Supported operations:

- ➕ **Addition** (`+`)
- ➖ **Subtraction** (`-`)
- ✖️ **Multiplication** (`*`)
- ➗ **Division** (`/`)
- 🔢 **Modulus** (`%`)
- ⬆️ **Power** (`^`)

## Features

- Interactive command-line menu loop
- Clean number formatting (e.g., `8` instead of `8.0`)
- Error handling for invalid input, division/modulus by zero, and overflow
- Session calculation history viewer

## How to Run

1. Make sure Python 3 is installed on your computer.
2. Clone or download this repository.
3. Open a terminal in the project folder and run:

```bash
python main.py
```

## Example Usage

```text
=== Python Calculator ===
1. Addition (+)
2. Subtraction (-)
3. Multiplication (*)
4. Division (/)
5. Modulus (%)
6. Power (^)
7. View History
8. Exit

Select an option (1-8): 1

-- Addition --
Enter the first number: 12
Enter the second number: 8
Result: 12 + 8 = 20
```

## Concepts Used

- Functions and dictionaries
- Loops (`while`) and conditionals (`if/elif/else`)
- Exception handling (`try/except`)
- Lists (for storing history)
- User input and string formatting
