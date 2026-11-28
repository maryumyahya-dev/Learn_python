"""used to make decisions execute different blocks of code
   depending on whether a condition is True or False."""

# IF / ELSE 
a = 13
if a > 10: # : using five spaces to execute in block

    print("i will do task A")
else:
    print("i will do task B") 


# # Example 1.
age = int(input("Enter your age:"))

if age >= 18:
    print("you are eligible for vote")
else:
    print("you are not eligible")


# Example 2.
number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Number is even")
else:
    print("Number is odd")

# Example 3.

marks = int(input("enter your marks:"))
if marks >= 50:

    print("pass")
else:
    print("fail")


 # Example 4.  

password = "python123"

if password == "python123":
    print("Login Successful")
else:
    print("Incorrect Password")





  