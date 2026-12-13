"""Tuple is im mutable (unchangeable), ordered and multiple items 
   stored that allows duplicate values"""

a = (1,)
print(type(a))

a = (1,2,3,True,print(),"hello")
print(a)

a = (1,2,3,4,6,6,3,5)
print(len(a)-1)

a = (1,2,3,4,6,6,3,5)
print(a[4])

# Tuple Traversing 

a = (1,2,3,4,6,6,3,5)
for i in range(len(a)):
    print(a[i])


# Two methods 

a = (1,2,3,4,6,6,3,5.5,"hi")
index = a.index(6)
print(index)

a = (1,2,3,4,6,6,3,5.5,"hi")
count = a.count(4)
print(count)

a,b,c,d = (1,2,3,4)
print(a)
print(b)