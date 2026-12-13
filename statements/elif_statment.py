"""check multiple conditions in a sequence"""


# Example 1.

gender = input("Enter your chracter as M or F:")
if gender =='F':
    print("good morning Mam")
elif gender == 'M':
    print("Good monring Sir")
else:
     print("not Match")

# Example 2.
year = int(input("Enter a year:"))  

if year % 100==0 and year % 400==0:
    print("its a leap year")  

elif year % 100!=0 and year%4==0:
    print("its a leap year")
else:
    print("its a normal year")

 # Example 3.  
temp = int(input("Enter temperature in Celsius: "))

if temp < 0:
    print("Freezing Cold")

elif 0 <= temp < 10:
    print("Very Cold")

elif 10 <= temp < 20:
    print("Cold")

elif 20 <= temp < 30:
    print("Pleasant")

elif 30 <= temp <= 40:
    print("Hot")

else:
    print("Very Hot") 

# Example 4.

age = int(input("Enter your age: "))

if age < 0:
    print("Invalid Age")

elif age < 13:
    print("Child")

elif 13 <= age <= 18:
    print("Teenager")

elif 19 <= age < 60:
    print("Adult")

else:
    print("Senior Citizen")







