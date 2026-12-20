# Programmer class for storing info of programmers working at Microsoft

class Programmer:
    company = "Microsoft"

    def __init__(self, name, salary, pin):
        self.name = name
        self.salary = salary
        self.pin = pin

p = Programmer("Rachit", 1200000, 400001)
print(p.name, p.salary, p.pin, p.company)
