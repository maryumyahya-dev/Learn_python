"""iterate a sequence and execute a block of code"""
# For loop

# 1. Print numbers from 1 to 10
for i in range(1,11,1):
    print(i)

# 2. Print negative numbers from -3 to -9
for i in range(-3,-10,-1):
    print(i)

# 3. Print numbers from 16 to 1
for i in range(16,0,-1):
    print(i)

# 4. Print multiples of 4 from 4 to 40
for i in range(4,41,4):
    print(i)



 # print a Table

n = int(input('enter a number:'))
for i in range(n,(n*10)+1,n):
    print(i)



# Loop for strings
a = "Maryam"
for i in range(5):
    print(a[i])


# Loop Through String Using Index
a = "Maryam Yahya"
for i in range(len(a)):
    print(a[i])


# Loop Through String Directly
a = "Maryam Yahya"
for i in a:
    print(i)


 # Continue Statement
for i in range(1,21):
    if i == 15:
        continue

    print(i)

# break statement
for i in range(1,21):
    if i == 15:
        break

    print(i)


# 4. Fourth Code – For Else with Break
for i in range(1,21):
    if i == 15:
        print("this is my lucky number")
        break
else:
    print("this is not my lucky number")

""" when else execute break statement is not executed in the loop."""
 
# FOR withuot Else with Break
for i in range(1,21):
    if i == 56:
        print("this is my lucky number")
else:
    print("this is not my lucky number")    


 # 5. Fifth Code – For Loop with User Input    
n = int(input("enter a number:"))
for i in range(1, n):
    print("hello world")


# 6. Sixth Code – For Loop with print natural numbers

n = int(input("Enter a number: "))

for i in range(1, n + 1):
    print(i)

# print numbers in reverse order
n = int(input("enter a number:"))
for i in range (n,0,-1):
        print(i)

# input from user and print a table of that number
n = int(input("enter a number:"))
for i in range(1, 11):
    print(n, "x", i, "=", n * i)


# sum of n numbers
n = int(input("enter a number:"))
sum = 0
for i in range(1,n+1):
    sum = sum+i
print(f"sum of your number is {sum}")

# Facotiral of a number 
n = int(input("enter a number:"))
factorial = 1
for i in range(1,n+1):
    factorial = factorial*i
print(f"factorial of your number is {factorial}")


# sum of all even and odd numbers 
n = int(input("enter a number:"))
even_sum = 0
odd_sum = 0
for i in range(1, n+1):
    if i % 2 == 0:
        even_sum += i
    else:
        odd_sum += i
print(f"sum of even numbers is {even_sum}")
print(f"sum of odd numbers is {odd_sum}")


# Factor of any number 
n = int(input("enter a number:"))
for i in range(1,n+1):
    if n % i == 0:
        print(i)
        

# check your number is perfect or not.
n = int(input("enter a number:"))
fact_sum = 0
for i in range(1,n):
    if n % i == 0:
       fact_sum = fact_sum+i
    
if fact_sum == n:
    print("perfect number")
else:
    print("not perfect number")    

# count of any facotr of a number 
n = int(input("enter a number:"))
fact_count= 0
for i in range(1,n):
    if n % i == 0:
        fact_count += 1

print(fact_count)


# prmie number checker 
n = int(input("enter a number:"))
fact_count= 0
for i in range(1,n):
    if n % i == 0:
        fact_count += 1

if fact_count==2:
    print("your number is prime")
else:
    print("your number is not prime") 


# reverse a string
a = "maryam yahya"
b = ""
for i in range(len(a)-1,-1,-1):
    b = b + a[i]

print(b)


# print a palindrome string 
a = "madam"
b = ""
for i in range(len(a)-1,-1,-1):
    b = b + a[i]

if a == b:
    print("this is a palindrome string")  
else:
    print("this is not a palindrome string")  



# count of digits, alphabets and special characters in a string

a = "sdfsoqn12413@#$%^&U"

char = 0
dig = 0
spchr = 0

for i in a:
    if i.isdigit():
        dig += 1
    elif i.isalpha():
        char += 1
    else:
        spchr += 1

print(f"your digits are {dig}\nyour alphabets are {char}\nyour special characters are {spchr}")