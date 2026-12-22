a = [10, 20, 30]
b = a
c = b

b[1] = 100

print(a)   #[10, 100, 30]
print(b)   #[10, 100, 30]
print(c)   #[10, 100, 30]
b = [40, 50, 60]
c[0] = 999
print(a)  #[999, 100, 30]
print(b)  #[40, 50, 60]
print(c)   #[999, 100, 30]

print(a is b)  #f
print(a is c)  #t
print(b is c)   #f

del c

print(a)  #[999, 100, 30]