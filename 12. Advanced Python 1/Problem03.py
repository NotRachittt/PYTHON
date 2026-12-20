# list comprehension to print multiplication table of user entered number

n = int(input("Enter a number: "))
table = [n * i for i in range(1, 11)]
print(table)
