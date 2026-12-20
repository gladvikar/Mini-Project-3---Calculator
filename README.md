# Mini-Project-3---Calculator

# Simple Calculator

A simple Python command-line calculator that takes two integer numbers from the user and performs basic arithmetic operations or calculates their average.

## Project Description

This program is built in **3 simple steps**:

1. Create functions for each operation (`add`, `sub`, `multiply`, `divide`, `avg`)
2. Take the operation choice and two numbers as input from the user
3. Print the calculated result

Supported operations:

- ➕ **Addition** (`+`)
- ➖ **Subtraction** (`-`)
- ✖️ **Multiplication** (`*`)
- ➗ **Division** (`/`)
- 📊 **Average** (`(num1 + num2) / 2`)

## Features

- Simple menu-driven command-line interface
- Separate function for each calculation
- Supports both equation-style output (e.g. `10 + 20 = 30`) and descriptive output (e.g. `sum of two numbers is 30`)
- Displays an invalid operation message for choices outside `1–5`

## How to Run

1. Make sure Python 3 is installed on your computer.
2. Clone or download this repository.
3. Open a terminal in the project folder and run:

```bash
python main.py
```

## Example Usage

```text
Please select a operation:
 1. Addition
2. Substraction
3. Multiplication
4. Division
5. Average

Select a operation from 1,2,3,4,5: 1
Enter first number: 12
Enter second number: 8
12 + 8 =  20
```

## Concepts Used

- Functions (`def`)
- User input (`input()`) and integer type conversion (`int()`)
- Conditional statements (`if / elif / else`)
- Printing output with `print()`
