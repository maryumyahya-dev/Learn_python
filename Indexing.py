# String (str) is a data type used to store text or a sequence of characters in Python.

# Strings are written inside single quotes (' '), double quotes (" ") or triple quotes.

name = "Maryam"
print(name)
print(type(name))

# Example 1.

name = "Python"

print(name[0])
print(name[1])
print(name[3])

# Negative Indexing:

name = "Python"

print(name[-1])
print(name[-2])

# 2. String Slicing
"""used to extract a specific part (substring) from a string."""

name = "Python"
print(name[0:3])

# Example 2:

name = "Python"
print(name[1:5])

# Example 3: Using Step

name = "Python"
print(name[0:6:2])


name = "Python"

print(name[:3])   # First 3 characters
print(name[3:])   # From index 3 to end
print(name[::-1]) # Reverse the string
