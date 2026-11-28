"""functions of type conversion int,float,string,bool"""

 # type conversion 
 # process of converting one data type into another data type.

"""two types"""
# A. Implicit Type Conversion

"""Python automatically converts one data type into another."""

a = 10
b = 5.5
c = a + b

print(c)
print(type(c))

# B. Explicit Type Conversion
"""The programmer manually converts one data type into another."""

# Example 1: Convert String into Integer
age = "20"
age = int(age)

print(age)
print(type(age))

# Example 2: Convert Integer into String
number = 100
number = str(number)

print(number)
print(type(number))
