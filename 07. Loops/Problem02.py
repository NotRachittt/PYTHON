# greet all persons in list whose name starts with S

l = ["Harry", "Soham", "Sachin", "Rahul"]

for name in l:
    if name.startswith("S"):
        print(f"Hello {name}")
