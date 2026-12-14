a = [1, 2, 3]
b = [1, 2, 3]
c = a
d = b

print(a == b)    #t
print(a is b)    #f
print(a is c)    #t
print(b is d)    #t
print(c is d)    #f
print(id(a) == id(c))    #t
print(id(a) == id(b))    #f

c = b

print(a is c)   # f 
print(b is c)   #t
print(a == c)   #t