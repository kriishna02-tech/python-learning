import copy

a = [[1, 2], [3, 4]]

b = a.copy()
c = copy.deepcopy(a)

print(a is b)  #f
print(a[0] is b[0])  #t
print(a[0] is c[0])  #f

b[0].append(5)

print(a) #[[1, 2 , 5], [3, 4]]
print(b)  #[[1, 2 , 5], [3, 4]]
print(c)   #[[1, 2 ], [3, 4]]

c[1].append(6)

print(a)   #[[1, 2 , 5], [3, 4]]
print(b)  #[[1, 2 , 5], [3, 4]]
print(c)   #[[1, 2 ], [3, 4,6]]


a[0][0] = 100

print(a)  #[[100, 2 , 5], [3, 4]]
print(b)  #[[100, 2 , 5], [3, 4]]
print(c)  #[[1, 2 ], [3, 4,6]]