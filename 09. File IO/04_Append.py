# append mode adds text at the end without erasing old data

st = "\nAdding a new line at the end."

f = open("myfile.txt", "a")
f.write(st)
f.close()
