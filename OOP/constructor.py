
"""special method in a class that is automatically called when an object is created.
It is mainly used to initialize (assign initial values to) the object's attributes."""



class Factory:
   def __init__(self,name,age,clas): # dunder method
      self.name = name
      self.age = age
      self.clas = clas

   def show(self):  # to target locations 
       print(f"your object details are {self.name},{self.age},{self.clas}")

rebook = Factory("ali",23,12)
campus = Factory("nylon",13,12)  # multiple objects can have multiple detailng type 

print(rebook.age)
print(campus.age)

rebook.show()