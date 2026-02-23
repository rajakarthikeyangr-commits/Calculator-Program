# Taking inputs
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /) ")

# Calculation logic
if operator == '+':
    print(f"Result = {num1 + num2}")
elif operator == '-':
    print(f"Result = {num1 - num2}")
elif operator == '*':
    print(f"Result = {num1 * num2}")
elif operator == '/':
    if num2 == 0:
        print("Error: Division by zero is not allowed.")
    else:
        print(f"Result = {num1 / num2}")
else:
    print("Invalid operator entered.")