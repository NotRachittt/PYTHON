# __init__ is a dunder method which runs automatically when an object is created

class Employee:
    def __init__(self, name, salary, language):
        self.name = name
        self.salary = salary
        self.language = language
        print("Object created")

e1 = Employee("Rachit", 1300000, "Python")
print(e1.name, e1.salary, e1.language)
