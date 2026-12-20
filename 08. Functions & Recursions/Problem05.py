# print reverse star pattern using recursion

def pattern(n):
    if n == 0:
        return
    print("*" * n)
    pattern(n - 1)

pattern(4)
