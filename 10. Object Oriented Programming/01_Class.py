# class is a blueprint for creating objects

class Employee:
    language = "Python"   # class attribute
    salary = 1200000

rachit = Employee()
rachit.name = "Rachit"    # instance attribute
print(rachit.name, rachit.language, rachit.salary)
