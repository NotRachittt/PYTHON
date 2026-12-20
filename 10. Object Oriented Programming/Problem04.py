# Train class with book, status and fare methods
from random import randint

class Train:
    def __init__(self, trainNo):
        self.trainNo = trainNo

    def book(self, fro, to):
        print(f"Ticket booked in train no: {self.trainNo} from {fro} to {to}")

    def getStatus(self):
        print(f"Train no: {self.trainNo} is running on time")

    def getFare(self, fro, to):
        print(f"Ticket fare in train no: {self.trainNo} from {fro} to {to} is Rs {randint(300, 1500)}")

t = Train(12111)
t.book("Mumbai CSMT", "Amravati")
t.getStatus()
t.getFare("Mumbai CSMT", "Amravati")
