class Employee:
    company = "ITC"
    name = "Default"
    def show(self):
        print(f"The name is {self.name} and company is {self.company}")

class Coder:
    language = "Python"
    def printLanguage(self):
        print(f"Language: {self.language}")

class Programmer(Employee, Coder):
    company = "ITC Infotech"

p = Programmer()
p.show()
p.printLanguage()
