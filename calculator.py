"""
------------------------------------------------
Project: Scientific Calculator Using Python

Features:
- Addition
- Subtraction
- Multiplication
- Division
- Power
- Square Root
- Trigonometric Functions
------------------------------------------------
"""

import math


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed"
    return a / b


def power(a, b):
    return a ** b


def square_root(a):
    if a < 0:
        return "Error: Negative number has no real square root"
    return math.sqrt(a)


def sine(angle):
    return math.sin(math.radians(angle))


def cosine(angle):
    return math.cos(math.radians(angle))


def tangent(angle):
    return math.tan(math.radians(angle))


def calculator():

    print("===== Scientific Calculator =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Sin")
    print("8. Cos")
    print("9. Tan")

    choice = int(input("Enter your choice: "))

    if choice in [1,2,3,4,5]:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if choice == 1:
            print("Result:", add(a,b))

        elif choice == 2:
            print("Result:", subtract(a,b))

        elif choice == 3:
            print("Result:", multiply(a,b))

        elif choice == 4:
            print("Result:", divide(a,b))

        elif choice == 5:
            print("Result:", power(a,b))

    elif choice == 6:
        a = float(input("Enter number: "))
        print("Result:", square_root(a))

    elif choice == 7:
        angle = float(input("Enter angle: "))
        print("Result:", sine(angle))

    elif choice == 8:
        angle = float(input("Enter angle: "))
        print("Result:", cosine(angle))

    elif choice == 9:
        angle = float(input("Enter angle: "))
        print("Result:", tangent(angle))

    else:
        print("Invalid choice")


if __name__ == "__main__":
    calculator()