"""
Filename: conditional_calculator.py
Author: <Myers, Aiden>
Created: <09/09/2025>
Instructor: Holtslander
"""

# num = input("Type a number.\n")
# num = int(num)
# if num % 2 == 0:
#     print(f"{num} is an even number.")
# elif num % 5 == 0:
#     print(f"{num} is divisble by 5.")
# else:
#     print(f"{num} is an odd number.")
# print("Done.")

print("Hello, this is a calculator can add, subtract, multiply or divide two numbers.")

num1 = input("Please input your first number without any commas.\n")
op = input("Please type your operation.\n"
           "+: Addition\n"
           "-: Subtraction\n"
           "*: Multiplication\n"
           "/: Division\n")
num2 = input("Please input your second number without any commas.\n")

num1 = int(num1)
num2 = int(num2)

if op == "+":
    print(f"{num1} + {num2} = {num1 + num2}")
elif op == "-":
    print(f"{num1} - {num2} = {num1 - num2}")
elif op == "*":
    print(f"{num1} * {num2} = {num1 * num2}")
elif op == "/":
    print(f"{num1} / {num2} = {num1 / num2}")
else:
    print("This function is not supported")

print("Thank you for using this calculator!")