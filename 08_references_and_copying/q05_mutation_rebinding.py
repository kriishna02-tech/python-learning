a = [1, 2]
b = a          # Both refer to the same list (Object 1)

b += [3]       # Mutates Object 1; no new list is created

print(a)       # [1, 2, 3]
print(b)       # [1, 2, 3]
print(a is b)  # True — same object

b = b + [4]    # Creates a new list (Object 2)
               # Only b refers to the new list

print(a)       # [1, 2, 3]
print(b)       # [1, 2, 3, 4]
print(a is b)  # False — different objects

a.append(5)    # Modifies Object 1 only

print(a)       # [1, 2, 3, 5]
print(b)       # [1, 2, 3, 4]