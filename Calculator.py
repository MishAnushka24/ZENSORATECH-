# Basic Calculator

# taking input from user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# asking for operation
op = input("Enter operation (+, -, *, /): ")

# performing calculation
if op == "+":
    result = num1 + num2
    print("The result is:", result)

elif op == "-":
    result = num1 - num2
    print("The result is:", result)

elif op == "*":
    result = num1 * num2
    print("The result is:", result)

elif op == "/":
    if num2 == 0:
        print("Error: Cannot divide by zero")
    else:
        result = num1 / num2
        print("The result is:", result)

else:
    print("Invalid operation")