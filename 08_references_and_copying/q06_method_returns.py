a = [30, 10, 20]
b = a               # Both refer to the same list

c = a.append(40)    # Modifies original list, returns None

print(a)            # [30, 10, 20, 40]
print(b)            # [30, 10, 20, 40]
print(c)            # None

d = sorted(a)       # Creates a new sorted list

print(d)            # [10, 20, 30, 40]
print(a)            # [30, 10, 20, 40]
print(a is d)       # False

e = b.pop()         # Removes and returns the last element

print(e)            # 40
print(a)            # [30, 10, 20]
print(b)            # [30, 10, 20]

b.sort()            # Sorts the shared list in-place

print(a)            # [10, 20, 30]
print(b)            # [10, 20, 30]
print(d)            # [10, 20, 30, 40]