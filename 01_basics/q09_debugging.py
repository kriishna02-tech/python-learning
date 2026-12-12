name = str(input("Enter name: "))
maths = float(input("Enter maths marks: "))
physics = float(input("Enter physics marks: "))
chemistry = float(input("Enter chemistry marks: "))

total = maths + physics + chemistry
average = total / 3
percentage = (total / 300)*100

print(f"Student: {name}")
print(f"Total: {total}/300")
print(f"Average: {average:.02f}")
print(f"Percentage: {percentage:.02f}%")