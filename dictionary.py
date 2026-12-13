"""it can be used to count the frequecny of each and every element and to store key values"""

d = {10:100,"s":"hello"}
print(type(d))

a = {10:100,20:200,30:300}
print(a[10])


a = {10:100,20:200,30:300,40:400}
a[10] = 1000
print(a)


a = {10:100,20:200,30:300,40:400}
a.update({50:40})
print(a)

d = {10:100,20:200,30:300,40:400}
d[10] = 100  # updating
d[50] = 500  # creating
del d[30]    # deleting

print(d)

# Dictionary Traversing

d = {10:100,20:200,30:300,40:400}
for i in d:
    print(d[i])


d = {10:100,20:200,30:300,40:400}
for i in d.values():
    print(i)


d1 = {10:100,20:200,30:300,40:400}
d2 = {50:500,60:600,70:700}

for i in d2:
    d1[i] = d2[i]
print(d1)    


d1 = {10:100,20:200,30:300,40:400}
sum = 0

for i in d1:
    sum = sum + d1[i]
print(sum) 



a = [1,1,1,1,2,2,2,2,24,4,4,43,3,3,3]
count = 0
for i in a:
    if i == 1:
        count +=1
print(count)



a = [1,1,1,1,2,2,2,2,4,4,4,4,3,3,3]
d = {}
for i in a:
    if i in d.keys():
        d[i] += 1
    else:
        d[i]=1    

print(d)          


d1 = {10:100,20:200,30:300,40:400}
d2 = {50:500,60:600,70:700}

for i in d2:
    if i in d1.keys():
        d1[i] += d2[i]
    else:
        d1[i] = d2[i]

print(d1)
