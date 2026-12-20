# break -> exits the loop immediately
for i in range(100):
    if i == 15:
        break
    print(i)

# continue -> skips current iteration
for i in range(10):
    if i == 5:
        continue
    print(i)

# pass -> null statement, does nothing
for i in range(5):
    pass
