num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

try:
    result = num1 / num2
    print("Result:", result)
except ZeroDivisionError:
    print("Cannot divide by zero.")