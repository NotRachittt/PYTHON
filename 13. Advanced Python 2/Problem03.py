# filter a list of numbers divisible by 5

a = [1, 2, 34, 55, 65, 75, 45, 534, 50]

f = list(filter(lambda n: n % 5 == 0, a))
print(f)
