digit = int(input("Enter 3 digit number : "))

fDigit = digit%10
print(f"first digit = {fDigit}")
digit = digit//10
sDigit = digit%10
print(f"second digit = {sDigit}")
digit = digit//10
tDigit = digit
print(f"third digit : {tDigit}")


print(f"Sum of digit : {fDigit + sDigit + tDigit}")
print(f"Product of digit : {fDigit * sDigit * tDigit}")
print(f"Reversed number : {fDigit*100 + sDigit*10 + tDigit}")




