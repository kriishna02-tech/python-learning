account_balance =float(input("Enter the account balance : "))
withdrawal_amount = int(input("Enter the withdrawal amount. : "))

if withdrawal_amount <=0 :
    print("	Invalid amount")
else :
    if withdrawal_amount % 100 != 0 :
        print("Amount must be a multiple of 100")
    elif withdrawal_amount > account_balance :
        print("Insufficient balance")
    elif account_balance - withdrawal_amount  <500 :
        print("Minimum balance required")
    else :
        print(f"Successful. Balance: {account_balance - withdrawal_amount}")


