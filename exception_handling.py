

a = int(input("tell your number:"))
try:
   print(10/a)

except Exception as err:
   print(f"sorry there is an err as {err}")

else:
   print("good there is no exception")
finally:
   print("i will run no matter what")

print("okie i have done the divison") 



age = int(input("tell your age:"))

try:
    if age < 10 or age >18:
      raise ValueError("your age must be between 10 and 18")
    else:
      print("welcome to club")

except Exception as err:
    print(f"sorry there is an err as {err}")

print("the club will start soon")   

