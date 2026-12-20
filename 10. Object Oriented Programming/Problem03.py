# static method to greet user with hello

class Calculator:
    def __init__(self, n):
        self.n = n

    @staticmethod
    def hello():
        print("Hello there!")

    def square(self):
        print(f"Square is {self.n ** 2}")

a = Calculator(5)
a.hello()
a.square()
