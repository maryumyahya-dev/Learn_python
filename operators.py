"""symbols that perform operation on variables and values."""
# python follow BODMAS rule

# Arithmetic 

a = 5
b = 32
print(a + b)
print(a - b)
print(a * b)
print(a / b)


# 1. Modulus Operator %
a = 10
b = 3
print(a % b) # return the remainder 


# 2. Exponentiation Operator **
a = 2
b = 3
print (a ** b) # Power calculate


#3. Floor Division Operator //
a = 10
b = 3
print( a // b) # decimal part remove



# Assignment Operator
"""Assign values to variable."""

# Example 1:
a = 10
print(a)

# Example 2:
name = "Maryam"
print(name)

# reassign values to variables
a = 20 
a = 40 
print(a)

a = 60 
a = a + 20
print(a)

# compound Assignment Operator
a = 20 
a += 40
print(a)

#Example 2: 
b = 4
b *= 3
print(b)

# 2. Division Assignment (/=)
a = 10
a /= 2
print(a)

# 3. Floor Division Assignment (//=)
a = 10
a //= 3
print(a)
"""update variable exisiting value"""


# comparison operator
"""Result provide in boolean"""
a = 12
b = 12
print(a == b)

a = 12
b = 12
print(a != b)


# compare also string or integer values
print(45 >= 32)

# Example 1.

marks = 85
passing_marks = 50

print(marks == passing_marks)
print(marks != passing_marks)
print(marks > passing_marks)


# compare according to their ASCII values
print (ord("B"))
print(ord("A"))
print ("A" > "B")


# LOGICAL OPERATOR
"""combine multiple operators and return boolean result"""
 # AND = return true if both true 
 # OR =  return true if anyone is correct
 # Not = reverse bool values

# Example 1: 

age = 20
marks = 80
print(age >= 18 and marks >= 50)


# Example 2: 

marks = 45
print(marks >= 50 or marks == 45)


# Example 3: 

is_student = True
print(not is_student)



print( 126 > 130 )
print((456==456) !=(235==236))
print(True and bool(0))

print(bool(0))

