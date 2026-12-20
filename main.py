# Python program to create a simple calculator

# 3 steps to build calculator program:
#   1. Functions for operations
#   2. User input
#   3. Print result


# Step 1: Create functions
def add(num1, num2):
    return num1 + num2


def sub(num1, num2):
    return num1 - num2


def multiply(num1, num2):
    return num1 * num2


def divide(num1, num2):
    if num2 == 0:
        return "Error! Cannot divide by zero."
    return num1 / num2


def avg(num1, num2):
    return (num1 + num2) / 2


# Step 2: User input
print(
    "Please select an operation:\n"
    "1. Addition\n"
    "2. Subtraction\n"
    "3. Multiplication\n"
    "4. Division\n"
    "5. Average\n"
)

select = int(input("Select an operation from 1, 2, 3, 4, 5: "))

if select in (1, 2, 3, 4, 5):
    number1 = float(input("Enter first number: "))
    number2 = float(input("Enter second number: "))

    # Step 3: Print the result
    if select == 1:
        print(f"{number1} + {number2} = {add(number1, number2)}")
    elif select == 2:
        print(f"{number1} - {number2} = {sub(number1, number2)}")
    elif select == 3:
        print(f"{number1} * {number2} = {multiply(number1, number2)}")
    elif select == 4:
        if number2 == 0:
            print(divide(number1, number2))
        else:
            print(f"{number1} / {number2} = {divide(number1, number2)}")
    elif select == 5:
        print(f"({number1} + {number2}) / 2 = {avg(number1, number2)}")
else:
    print("Invalid operation! Please select again!")
