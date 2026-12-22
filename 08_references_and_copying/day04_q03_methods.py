a = [10, 20, 30]
b = a

x = b.append(40)

print(a)
print(b)
print(x)

y = a.pop()

print(a)
print(b)
print(y)

b.extend([50, 60])

print(a)

b.remove(20)

print(a)
print(a is b)

a.clear()

print(a)
print(b)