a = 100
b = 100

print(a == b)                    # 1  #t
print(a is b)                    # 2   #f

x = int("1000")
y = int("1000")

print(x == y)                    # 3   #t  
print(x is y)                    # 4   #f  

p = True
q = 1

print(p == q)                    # 5  #t
print(p is q)                    # 6  #f

m = None
n = None

print(m == n)                    # 7   #t
print(m is n)                    # 8   #t

print(type(p) == type(q))        # 9    #t
print(id(m) == id(n))            # 10   #t