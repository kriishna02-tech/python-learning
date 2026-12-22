# Integer
a = 50
b = a
b += 10

print(a)   #50
print(b)   #60

# String
x = "Python"
y = x
y += " AI"

print(x)   #Python
print(y)   #Python AI

# List
p = [10, 20]   
q = p
q.append(30)

print(p)   #[10, 20,30]   
print(q)  #[10, 20,30]
print(p is q)  #t

# Tuple
m = (1, 2)
n = m
n += (3,)

print(m)  #(1, 2)
print(n)  #(1, 2,3)
print(m is n)  #f