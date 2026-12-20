# open 3 files; if any file is missing, print message without exiting

for filename in ["1.txt", "2.txt", "3.txt"]:
    try:
        with open(filename) as f:
            print(f.read())
    except FileNotFoundError:
        print(f"{filename} not found")
