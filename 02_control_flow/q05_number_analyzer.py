n = int(input("enter the value of n : "))

temp = n
rev = 0
no_of_digit = 0
sum_of_digit = 0
product_of_digit = 1

if n == 0 :
    no_of_digit = 1
    product_of_digit = 0
else:
    while temp > 0:
        no_of_digit+=1
        rem = temp%10
        sum_of_digit += rem
        product_of_digit*=rem
        rev = rev*10 + rem 
        temp = temp//10

print(f"Digit count: {no_of_digit}")
print(f"Digit sum: {sum_of_digit}")
print(f"Digit product: {product_of_digit}")
print(f"Reversed number: {rev}")
print(f"Palindrome: {rev == n}")
