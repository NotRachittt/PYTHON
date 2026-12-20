# convert Celsius to Fahrenheit

def c_to_f(c):
    return (c * 9 / 5) + 32

c = float(input("Enter temp in Celsius: "))
print(f"{round(c_to_f(c), 2)} F")
