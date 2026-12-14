n = int(input("Enter the value of n: "))

total_sum = 0
odd_sum = 0
even_sum = 0
even_count = 0
odd_count = 0

if n <= 0:
    print("Please enter a positive integer.")
else:
    for i in range(1, n + 1):
        total_sum += i

        if i % 2 == 0:
            even_sum += i
            even_count += 1
        else:
            odd_sum += i
            odd_count += 1

    print(f"Total sum: {total_sum}")
    print(f"Even sum: {even_sum}")
    print(f"Odd sum: {odd_sum}")
    print(f"Even count: {even_count}")
    print(f"Odd count: {odd_count}")
    print(f"Average: {total_sum / n:.2f}")