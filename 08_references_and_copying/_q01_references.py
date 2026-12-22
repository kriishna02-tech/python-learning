a = 10
b = a
c = b

print(a, b, c)   # 10,10,10

a = 20

print(a, b, c)   #20,10,10

b = a   

print(a, b, c)  #20,20,10

  
c = b + 5

print(a, b, c)    #20,20,25


a = c

print(a, b, c)   #25,20,25
