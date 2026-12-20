def main():
    try:
        a = int(input("Enter a number: "))
        print(a)
    except Exception as e:
        print(e)
    else:
        print("Inside else - runs only if try succeeds")
    finally:
        print("Inside finally - always runs")

main()
