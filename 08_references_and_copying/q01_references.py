a = 100
b = a
c = b

a = 200
print(a, b, c)  #200 100 100

b = a
print(a, b, c)  # 200 200 100

c = b + 50
print(a, b, c)   # 200 200 250

a = c
b = a + 10
print(a, b, c)   # 250 260 250 

a, c = c + 5, a + 20   
print(a, b, c)   # 255 260 270