# writing to a file (overwrites existing content)

st = "Hey, writing this text into myfile.txt using Python."

f = open("myfile.txt", "w")
f.write(st)
f.close()
