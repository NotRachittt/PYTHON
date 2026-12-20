# try-except prevents program from crashing on errors

try:
    a = int(input("Enter a number: "))
    print(a)
except ValueError:
    print("Please enter a valid integer")
except Exception as e:
    print("Error:", e)

print("Thank you")
