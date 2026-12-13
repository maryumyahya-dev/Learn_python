# 1. Employee Profile + Data Types

# Q1: Employee Profile

name = "Ali"
age = 40
monthly_salary = 50000
employment_status = "active"

print("Employee Name:", name)
print("Employee Age:", age)
print("Monthly Salary:", monthly_salary)
print("Employment Status:", employment_status)

# Check Data Types

print(type(name))
print(type(age))
print(type(monthly_salary))
print(type(employment_status))


# 2. User Registration

name = input("Enter your full name: ")
email = input("Enter your email address: ")
country = input("Enter your country: ")
age = int(input("Enter your age: "))

print(f"My name is {name}, my email address is {email}, and my country is {country}.")
print(type(age))

# 3. Shopping Cart

price = 1500
quantity = 3

total_amount = price * quantity

discount = total_amount * 10 / 100
final_price = total_amount - discount

print("Total Amount:", total_amount)
print("Discount:", discount)
print("Final Price:", final_price)


# 4. AI Assistant Profile + f-string

AI_Assistant_Name = "Astro"
Model_Name = "Gemini 3.1"
version_number = "3.1"
Availability = "Open Source"

print(f"My AI Assistant is {AI_Assistant_Name}, powered by {Model_Name}, version {version_number}.")
print(f"Availability: {Availability}")

# 5. Student Management System

s1 = int(input("Enter marks of English: "))
s2 = int(input("Enter marks of Math: "))
s3 = int(input("Enter marks of Computer: "))

total = s1 + s2 + s3

print("Total Marks:", total)
percentage = total / 300 * 100

print("Percentage:", percentage)