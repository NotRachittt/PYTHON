# find maximum of numbers in a list using reduce
from functools import reduce

l = [111, 2, 65, 53, 635, 65, 74, 45, 55]

def greater(a, b):
    return a if a > b else b

print(reduce(greater, l))
