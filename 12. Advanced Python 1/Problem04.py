# divide a by b and display 'Infinite' on ZeroDivisionError

try:
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    print(a / b)
except ZeroDivisionError:
    print("Infinite")
