import copy

a = [[0, 0]] * 3

print(a[0] is a[1])  #t

a[0][1] = 5

print(a)  #[[0,5],[0,5],[0,5]]

b = a.copy()  

b[1][0] = 10

print(a)   #[[10,5],[10,5],[10,5]]
print(b)    #[[10,5],[10,5],[10,5]]

c = copy.deepcopy(a)

c[0][0] = 99
 
print(a)  #[[10,5],[10,5],[10,5]]
print(b)  #[[10,5],[10,5],[10,5]]
print(c)  #[[99,5],[99,5],[99,5]]

print(c[0] is c[1])  #t
print(a[0] is c[0])  #f