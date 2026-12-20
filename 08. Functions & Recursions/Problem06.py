# convert inches to cms

def inch_to_cm(inch):
    return inch * 2.54

n = float(input("Enter value in inches: "))
print(f"{n} inches = {inch_to_cm(n)} cm")
