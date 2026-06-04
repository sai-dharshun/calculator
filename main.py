def add(x, y):
    return x + y
def sub(x, y):
    return x - y

a = input("Enter first number: ")
b = input("Enter second number: ")
operation = input("Enter operation (+, -, *, /): ")


if operation == "+":
    result = add(float(a), float(b))
    print(f"The result of {a} + {b} is: {result}")
elif operation == "-":
    result = sub(float(a), float(b))
    print(f"The result of {a} - {b} is: {result}")