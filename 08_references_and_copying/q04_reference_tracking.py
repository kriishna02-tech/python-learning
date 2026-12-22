a = [10, 20]
b = a
c = [10, 20]

print(a is b)   #t
print(a is c)   #f

b.append(30)
            # a ─────┐
            #     ├────► [10, 20]   Object 1
            # b ─────┘

            # c ──────────► [10, 20]   Object 2
            
            
            # a ─────┐
            #     ├────► [10, 20, 30]
            # b ─────┘

            # c ──────────► [10, 20]   
            
                     
print(a)   #[10,20] 
print(b)   #[10,20,30]
print(c)   #[10,20]

b = [40, 50]

print(a)   #[10,20]
print(b)   #[40,50]

a = c
c.append(60)    #[10,20,60]

print(a)  #[10,20]
print(b)  #[40,50]
print(c)   #[10,20,60]

print(a is c)  #f
print(a is b)  #f