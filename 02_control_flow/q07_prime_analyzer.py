n = int(input("Enter a positive integer: "))

count = 0
total = 0

print("Prime numbers:", end=" ")

for i in range(2, n + 1):
    is_prime = True

    for j in range(2, i):
        if i % j == 0:
            is_prime = False
            break

    if is_prime:
        print(i, end=" ")
        count += 1
        total += i

print("\nTotal prime numbers:", count)
print("Sum of prime numbers:", total)