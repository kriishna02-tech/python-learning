a = [10, 20]
b = a

a += [30]

print(a)  #[10, 20,30]
print(b)   #[10, 20,30]
print(a is b)   #t

a = a + [40]

print(a)   #[10, 20,30,40]
print(b)  #[10, 20,30]
print(a is b)   #f

b.append(50)

print(a)   #[10, 20,30,40]
print(b)   #[10, 20,30, 50]

b = a
b += [60]

print(a)  #[10, 20,30,40,60]
print(b)  #[10, 20,30,40,60]
print(a is b)  #t