"""creating a new copy of an object, but nested objects are still shared between the original and copied object."""

a = [1,2,3,4,5]

b = a.copy() # always returns a shallow copy

b[0] = 100
print(a)



 # example 

import copy

student1 = {
    "name": "Ali",
    "subjects": ["Python", "AI", "Math"]
}

student2 = copy.copy(student1)

student2["name"] = "Ahmed"
student2["subjects"].append("Data Science")

print(student1)
print(student2)