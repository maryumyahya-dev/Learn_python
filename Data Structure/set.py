"""In Python, a Set is a built-in data type used to store multiple values in a single variable."""

a = {1,2,3,4,5}
b = {4,5,6,7,8}

s = a.union(b)
s = a|b
print(s)

a = {1,2,3,4,5}
b = {4,5,6,7,8}
s = a.intersection(b)
s = a & b
print(s)


a = {1,2,3,4,5}
b = {4,5,6,7,8}
s = a.difference(b)
s = a - b
print(s)


a = {1,2,3,4,5}
b = {4,5,6,7,8}
s = a.symmetric_difference(b)
s = a ^ b
print(s)