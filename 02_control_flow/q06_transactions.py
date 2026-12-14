successful_transactions = 0
rejected_transactions = 0
total_amount = 0

while True:
    amount = int(input("Enter amount: "))

    if amount == 0:
        break

    elif amount < 0:
        rejected_transactions += 1
        print("Invalid transaction")
        continue

    elif amount > 10000:
        rejected_transactions += 1
        print("Transaction limit exceeded")
        continue

    total_amount += amount
    successful_transactions += 1
    print("Transaction accepted")

if successful_transactions > 0:
    average = total_amount / successful_transactions
else:
    average = 0

print("\n======= SUMMARY =======")
print(f"Successful transactions: {successful_transactions}")
print(f"Rejected transactions: {rejected_transactions}")
print(f"Total amount: Rs. {total_amount:.2f}")
print(f"Average transaction: Rs. {average:.2f}")