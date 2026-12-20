from functools import reduce

l = [1, 2, 3, 4, 5]

# map
sqList = list(map(lambda x: x * x, l))
print("Map:", sqList)

# filter
onlyEven = list(filter(lambda x: x % 2 == 0, l))
print("Filter:", onlyEven)

# reduce
total = reduce(lambda a, b: a + b, l)
print("Reduce:", total)
