n = int(input("Enter number: "))

factorial = 1
i = 1

if n < 0:
    print("Invalid input")
else:
    while i <= n:
        factorial *= i
        i += 1

    print(f"Factorial: {factorial}")