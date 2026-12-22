a = [30, 10, 20]
b = a

x = b.append(40)

print(a)  #[30, 10, 20,40]
print(b)  #[30, 10, 20,40]
print(x)  #None

y = a.pop()

print(a)  #[30, 10, 20]
print(b)  #[30, 10, 20]
print(y)  # 40

c = sorted(a)  

print(a)  #[30, 10, 20]
print(c)  #[10,20,30]
print(a is c)  #f

z = b.sort()

print(a)  #[10,20,30]
print(b)  #[10,20,30]
print(z)  #None

b.clear()

print(a)   #[]
print(b)   #[]
print(c)  #[10,20,30]