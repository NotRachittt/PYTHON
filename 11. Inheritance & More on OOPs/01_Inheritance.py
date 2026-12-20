# single inheritance

class Employee:
    company = "ITC"
    def show(self):
        print(f"Company is {self.company}")

class Programmer(Employee):
    company = "ITC Infotech"
    def showLanguage(self):
        print("Language is Python")

a = Employee()
b = Programmer()
a.show()
b.show()
b.showLanguage()
