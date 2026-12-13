"""creating a completely independent copy of an object, including all its nested objects."""

a = [1,2,3,4,5]

b = a 
b[0] = 4
print(b)

# example 

import copy

student1 = {
    "name": "Ali",
    "subjects": ["Python", "AI", "Math"]
}

student2 = copy.deepcopy(student1)

student2["subjects"].append("Data Science")

print("Original:", student1)
print("Copied:", student2)