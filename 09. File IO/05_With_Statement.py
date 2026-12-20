# using with statement, we don't need to close the file manually

with open("file.txt") as f:
    print(f.read())
