# find out whether 'python' is present in file and on which line

with open("file.txt") as f:
    lines = f.readlines()

lineno = 1
for line in lines:
    if "python" in line.lower():
        print(f"Yes, python is present at line {lineno}")
        break
    lineno += 1
else:
    print("No, python is not present")
