"""A function is a block of reusable code that performs a specific task when it is called."""

print("hello")

def fun():
    print("this is a function")

fun()   

# sum of numbers 

def sum(a,b): # parameters 
    print(f"the sum of your number is {a + b} ")

sum(2,4)
sum(12,12) # arguments

"""types of Arguments"""
# 1. positional 

def add (a,b):
    return a * b

print(add(2,8))

# 2. Default

def sum(a,b=34): # default parameter
    print(f"the sum is {a + b}")

sum(12,45) 

# 3. Keyword 

def hello(name,age):
    print(f"your name is {name} and your age is {age}")

hello(name="maryam",age=21)  

# Q 1.
"""check a string is palindrom or not?"""

def palindrom(st):
    rev = "" 
    for i in range (len(st)-1,-1,-1) :
        rev = rev + st[i]

    if rev == st:
       print(f"{st} is a palindrome string") 
    else:
       print(f"{st} is not a palindrome string")

palindrom("NAMAN")
palindrom("AMNA")

# use case of return
def hello():
    return "hello how are you??"

print(hello())