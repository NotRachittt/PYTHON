# check if 'twinkle' is present in file.txt

with open("file.txt") as f:
    content = f.read().lower()

if "twinkle" in content:
    print("The word twinkle is present in the file")
else:
    print("The word twinkle is not present")
