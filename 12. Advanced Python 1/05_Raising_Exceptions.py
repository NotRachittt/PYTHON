a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if b == 0:
    raise ZeroDivisionError("Program cannot divide by zero")
else:
    print(f"a / b = {a / b}")
