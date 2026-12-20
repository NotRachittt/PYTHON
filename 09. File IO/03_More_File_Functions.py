f = open("file.txt")

# readlines() returns a list of lines
lines = f.readlines()
print(lines, type(lines))

f.close()
