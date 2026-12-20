# instance attributes take preference over class attributes

class Employee:
    language = "Python"
    salary = 1200000

e = Employee()
e.language = "JavaScript"
print(e.language, e.salary)
