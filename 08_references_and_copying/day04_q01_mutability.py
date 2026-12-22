# Integer
a = 50
b = a
b += 10

print(a)  #50
print(b)  #60

# String
x = "Python"
y = x
y += " AI"

print(x)   #Python
print(y)   #python AI

# List
p = [10, 20]   
q = p
q += [30]

print(p)   #[10, 20,30]  
print(q)  #[10, 20,30]  
print(p is q)  #f

# List rebinding
q = q + [40]

print(p)   #[10, 20 ,30]  
print(q)    #[10, 20,30,40]  
print(p is q)   # f